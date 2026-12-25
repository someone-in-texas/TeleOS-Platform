from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
import json
import os
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

from contract import bundle
from contract.safety import Invalid, read_json, regular_file, sha
from tools.core import ROOT, scratch


class BundleTests(unittest.TestCase):
    def setUp(self):
        base = scratch()
        temp = tempfile.TemporaryDirectory(dir=base, prefix="bundle test ")
        self.addCleanup(temp.cleanup)
        self.work = Path(temp.name).resolve()
        self.inputs = {"fixtures": self.work / "source with spaces"}
        self.source = self.inputs["fixtures"]
        shutil.copytree(bundle.BASE / "fixtures", self.source)
        self.profile = bundle.profile("fork")

    def stage(self, target="good"):
        selection = bundle.plan(self.profile, self.inputs)
        bundle.stage(selection, self.work / target)
        return selection

    def test_stable_bytes_exact_file_list_and_substitutions(self):
        first = self.stage()
        self.profile["resources"].reverse()
        self.profile["notices"].reverse()
        second = self.stage("another")
        self.assertEqual(first.content, second.content)
        self.assertNotIn(str(self.work).encode(), first.content)
        self.assertEqual(len(first.files), 8)
        self.assertEqual(first.manifest, read_json(self.work / "good/manifest.json"))
        for name, digest in first.manifest["files"].items():
            self.assertEqual(sha((self.work / "another" / name).read_bytes()), digest)
        minimal = bundle.plan(bundle.profile("minimal"), self.inputs)
        self.assertEqual(set(minimal.files), {"Legal/LICENSE", "Legal/NOTICE", "Controllers/Keys/Controller.xml"})
        out = StringIO()
        with redirect_stdout(out):
            bundle.show_changes(first.manifest, minimal.manifest)
        self.assertIn("- Cartridges/Signal Bench", out.getvalue())
        self.assertIn("+ Controllers/Keys", out.getvalue())
        self.assertNotIn("Legal/", out.getvalue())

    def test_adding_resources_replacing_roots_and_omitting_all(self):
        self.profile["resources"] += bundle.profile("minimal")["resources"]
        self.assertEqual(len(self.stage().files), 9)
        document = {"format": 1, "id": "empty", "resources": [], "notices": []}
        self.assertEqual(bundle.plan(document, {}).files, {})
        for item in self.profile["resources"] + self.profile["notices"]:
            item["root"] = "local"
        file = self.work / "example.local.json"
        file.write_text(json.dumps(self.profile))
        local = bundle.roots(["local=" + str(self.source)])
        self.assertEqual(len(bundle.plan(bundle.profile(str(file)), local).files), 9)

    def test_controller_matches_share_one_limit_across_the_bundle(self):
        item = bundle.profile("minimal")["resources"][0]
        self.profile["resources"].append(item)
        file = self.source / "Keys/Controller.xml"
        original = file.read_text(encoding="utf-8")

        def with_matches(count):
            matches = "".join(f'<match vendor="Keys {i}"/>' for i in range(count))
            data = original.replace('<match vendor="Example Keys"/>', matches).encode()
            file.write_bytes(data)
            item["files"]["Controller.xml"] = sha(data)
            return data

        # Test Pad contributes one vendor match to both selections.
        allowed = with_matches(255)
        self.assertEqual(self.stage().files["Controllers/Keys/Controller.xml"], allowed)
        with_matches(256)
        with self.assertRaisesRegex(Invalid, "too many controller matches"):
            self.stage("oversized")
        self.assertFalse((self.work / "oversized").exists())

    def test_output_must_be_fresh_and_disjoint(self):
        good = self.stage()
        with self.assertRaises(Invalid):
            self.stage()
        with self.assertRaises(Invalid):
            bundle.stage(good, self.source / "Bench/site/extra")
        self.assertEqual((self.work / "good/manifest.json").read_bytes(), good.content)
        self.assertFalse((self.source / "Bench/site/extra").exists())

    def test_write_failure_preserves_previous_and_cleans_only_owned_temp(self):
        good = self.stage()
        before = (self.source / "Pad/Controller.xml").read_bytes()
        original = Path.open
        def interrupt(path, *args, **kwargs):
            if path.name == "bench.js" and "xb" in args:
                raise OSError("synthetic short disk")
            return original(path, *args, **kwargs)
        with patch.object(Path, "open", interrupt), self.assertRaises(OSError):
            bundle.stage(good, self.work / "next")
        self.assertEqual((self.source / "Pad/Controller.xml").read_bytes(), before)
        self.assertEqual((self.work / "good/manifest.json").read_bytes(), good.content)
        self.assertFalse((self.work / "next").exists())
        self.assertFalse(list(self.work.glob(".staging-*")))

    def test_read_size_follows_the_file_and_still_detects_changes(self):
        file = self.work / "tiny.txt"
        for data in (b"", b"x", b"small file"):
            file.write_bytes(data)
            with patch("contract.safety.os.read", wraps=os.read) as read:
                self.assertEqual(regular_file(file), data)
            self.assertEqual([call.args[1] for call in read.call_args_list], [len(data), 1])
        self.assertEqual(regular_file(file, len(data)), data)
        with self.assertRaises(Invalid):
            regular_file(file, len(data) - 1)
        for reads in ([data[:-1], b""], [data, b"!"]):
            with patch("contract.safety.os.read", side_effect=reads), self.assertRaisesRegex(
                    Invalid, "changed during read"):
                regular_file(file)

    def test_regular_file_handles_short_reads_and_closes_on_failure(self):
        file = self.work / "short.bin"
        data = b"\0\r\n\x1a\xff"
        file.write_bytes(data)
        read = os.read
        with patch("contract.safety.os.read", lambda fd, size: read(fd, min(size, 2))):
            self.assertEqual(regular_file(file), data)
        with patch("contract.safety.os.read", side_effect=OSError("read failed")), \
                patch("contract.safety.os.close", wraps=os.close) as close:
            with self.assertRaisesRegex(OSError, "read failed"):
                regular_file(file)
            close.assert_called_once()
        file.unlink()

    def test_regular_file_rechecks_the_open_link_count_before_reading(self):
        file = self.work / "links.txt"
        file.write_text("one", encoding="utf-8")
        info = file.stat()
        changed = os.stat_result((info.st_mode, info.st_ino, info.st_dev, 2, info.st_uid,
                                  info.st_gid, info.st_size, info.st_atime, info.st_mtime, info.st_ctime))
        with patch("contract.safety.os.fstat", return_value=changed), \
                patch("contract.safety.os.read", wraps=os.read) as read:
            with self.assertRaisesRegex(Invalid, "changed before read"):
                regular_file(file)
            read.assert_not_called()
            self.assertEqual(regular_file(file, unique_link=False), b"one")

    def test_changed_deleted_extra_and_empty_unapproved_directory(self):
        first = self.stage()
        file = self.source / "Pad/Controller.xml"
        data = file.read_bytes()
        for mutate in (lambda: file.write_bytes(data + b" "), file.unlink,
                       lambda: (self.source / "Bench/extra.html").write_text(""),
                       lambda: (self.source / "Pad/.git").mkdir()):
            mutate()
            with self.assertRaises((Invalid, OSError)):
                self.stage("new")
            self.assertFalse((self.work / "new").exists())
            self.assertEqual((self.work / "good/manifest.json").read_bytes(), first.content)
            file.write_bytes(data)
            (self.source / "Bench/extra.html").unlink(missing_ok=True)

    def test_schema_and_pin_errors(self):
        for change in (
            lambda p: p.update(format=True), lambda p: p.update(unknown="ignored?"),
            lambda p: p.update(id="official"), lambda p: p["notices"].clear(),
            lambda p: p["notices"][0].update(sha256="a" * 64),
            lambda p: p["resources"].append(p["resources"][0]),
            lambda p: p["resources"][0].update(id="example.keys"),
            lambda p: p["resources"][0].update(id="teleos.comet-run"),
            lambda p: p["resources"][0].update(version="1.0.1"),
            lambda p: p["resources"][1].update(destination="Cartridges/Pad"),
            lambda p: p["resources"][1].update(destination="Controllers/Elsewhere/Pad"),
            lambda p: p["resources"][1].update(root="unknown"),
            lambda p: p["resources"][0]["files"].update({"new.txt": "123"}),
        ):
            document = deepcopy(self.profile)
            change(document)
            with self.assertRaises(Invalid):
                bundle.plan(document, self.inputs)
        invalid = self.work / "invalid.json"
        invalid.write_text('{"id":"one","id":"two"}')
        with self.assertRaises(Invalid):
            bundle.profile(str(invalid))

    def test_case_aliases_reserved_names_and_traversal(self):
        for path in ("../outside", "/etc", "a//b", "C:/name", "a/./b", "a\\b", "file:stream",
                     "NUL.txt", "LPT1", "a/hidden.", ".GIT/config", "MyPhotos/file.png",
                     "Credentials/store", "shared/node_modules/code", "game/Cache/a",
                     "game/client-secret.json", "game/.env", "bad\nkey", "capture/.. ", "out"):
            for key in ("source", "destination"):
                doc = deepcopy(self.profile)
                doc["resources"][0][key] = path
                with self.subTest(path=path, key=key), self.assertRaises(Invalid):
                    bundle.plan(doc, self.inputs)
        for paths in (["A", "a"], ["x/É", "x/e\u0301"], ["A/x", "a/y"], ["x", "X/y"]):
            with self.assertRaises(Invalid):
                bundle.collision_check(paths)

    def test_links_and_hardlinks(self):
        original = self.source / "Bench/site/index.html"
        outside = self.work / "outside.html"
        original.rename(outside)
        try:
            original.symlink_to(outside)
        except OSError:
            self.skipTest("links unavailable")
        with self.assertRaises(Invalid):
            self.stage()
        original.unlink()
        os.link(outside, original)
        with self.assertRaises(Invalid):
            self.stage()
        alias = self.work / "alias"
        alias.symlink_to(self.source, target_is_directory=True)
        with self.assertRaises(Invalid):
            bundle.roots(["custom=" + str(alias)])

    def test_repinning_private_files_or_broken_xml_does_not_approve_them(self):
        target = self.source / "Bench/site"
        for name, data in (("config.json", b'{"api_key":"dummy-value"}'),
                           ("unsafe.txt", b"/home/example/project"),
                           ("test.sh", b"exit 1"), ("progress.save.json", b"{}")):
            path = target / name
            path.write_bytes(data)
            doc = deepcopy(self.profile)
            doc["resources"][0]["files"]["site/" + name] = sha(data)
            with self.assertRaises(Invalid):
                bundle.plan(doc, self.inputs)
            path.unlink()
        xml = self.source / "Bench/cartridge.xml"
        xml.write_bytes(xml.read_bytes().replace(b"offline", b"external"))
        self.profile["resources"][0]["files"]["cartridge.xml"] = sha(xml.read_bytes())
        with self.assertRaises(Invalid):
            self.stage()

    def test_game_code_is_copied_as_inert_bytes(self):
        code = self.source / "Bench/site/bench.js"
        code.write_bytes(b"throw Error('no execution during staging')")
        self.profile["resources"][0]["files"]["site/bench.js"] = sha(code.read_bytes())
        self.assertEqual(self.stage().files["Cartridges/Signal Bench/site/bench.js"], code.read_bytes())

    def test_pinned_web_dist_inside_package_is_allowed(self):
        game = self.source / "Bench"
        (game / "site").rename(game / "dist")
        xml = game / "cartridge.xml"
        xml.write_bytes(xml.read_bytes().replace(b'root="site"', b'root="dist"'))
        item = self.profile["resources"][0]
        item["files"] = {k.replace("site/", "dist/"): v for k, v in item["files"].items()}
        item["files"]["cartridge.xml"] = sha(xml.read_bytes())
        self.assertIn("Cartridges/Signal Bench/dist/index.html", self.stage().files)
        with self.assertRaises(Invalid):
            bundle.roots(["custom=" + str(game / "dist")])

    def test_explicit_root_inside_other_checkout_is_never_a_source(self):
        (self.source / ".git").mkdir()
        with self.assertRaises(Invalid):
            bundle.roots(["custom=" + str(self.source / "Bench")])

    def test_wide_roots_cannot_reach_nested_checkouts_or_drafts(self):
        for folder in (self.work / "checkout", self.work / ".local/work", self.work / ".local/refs",
                       self.work / ".local/planning"):
            folder.mkdir(parents=True)
            if folder.name == "checkout":
                (folder / ".git").write_text("gitdir: /unavailable")
            shutil.copytree(self.source / "Bench", folder / "Bench")
            (folder / "NOTICE").write_bytes((self.source / "NOTICE").read_bytes())
            for path in ("Bench", "NOTICE"):
                with self.subTest(folder=folder.name, path=path), self.assertRaises(Invalid):
                    bundle.selected(folder.parent, folder.name + "/" + path)

    def test_official_defaults_are_explicit(self):
        profile = bundle.profile("official")
        self.assertEqual({r["id"] for r in profile["resources"]},
                         {"teleos.comet-run", "teleos.switch-pro", "teleos.horipad", "org.teleos.game-gallery"})
        self.assertEqual(sum(len(r["files"]) for r in profile["resources"]), 68)
        self.assertEqual(len(profile["resources"][-1]["files"]), 14)
        self.assertNotIn("Orbit Arcade", json.dumps(profile))
