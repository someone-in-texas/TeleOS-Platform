"""Exercise offline Boot decisions without a real image, credentials or network access."""
from argparse import ArgumentParser
from base64 import b64encode
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from tools import boot_review as review
from tools.core import Problem, digest, git_environment, scratch

BASE = dict(format=1, preview=1, version="3.0.3", build=7, universal="a"*40, universalBuild=101,
            libraryBaseline=dict(universal="b"*40, universalBuild=100))
NEXT = dict(BASE, universal="c"*40, universalBuild=104)
UI = "src/console/ui/home.js"
KEEP = "Keep the current image and console"
PATCH = "Test a console update on the current ISO"
ISO = "Build and test a new ISO"
HOLD = "Hold for review"


class DecisionTests(unittest.TestCase):
    def plan(self, files=None, *, base=BASE, new=NEXT, variant="keyboard", authority="plain",
             boot=None, impact=(), size=60, inventory="c"*64):
        return review.plan(variant, authority, inventory, boot or {}, files or {}, base, new, impact, lambda _: size)

    def test_unaffected_inputs_and_per_variant_evidence(self):
        for paths in ({}, {"docs/player.md": True}, {"README.md": True}, {"tests/aaa.py": False}):
            self.assertEqual(self.plan(paths)["tests"], KEEP)
        harness = self.plan(boot={"tools/evidence.py": True})
        self.assertEqual(harness["tests"], KEEP)
        self.assertIn("Repeat checks", harness["evidence"])
        pads = {"native/pads/helper.c": True}
        self.assertEqual(self.plan(pads)["tests"], KEEP)
        self.assertEqual(self.plan(pads, variant="devices")["tests"], ISO)
        result = self.plan(inventory=None)
        self.assertEqual(result["tests"], KEEP)
        self.assertIn(HOLD, result["players"])

    def test_the_offline_catalog_and_starter_are_image_inputs(self):
        for variant in review.VARIANTS:
            audit = self.plan({"tools/readiness_install.py": True}, variant=variant)
            self.assertEqual(audit["tests"], KEEP)
            self.assertIn("Repeat checks", audit["evidence"])
            for path in ("reference/CometRun.tar", "reference/comet-starter.json",
                         "reference/gallery-v1/TeleOS-Shop.xml", "reference/gallery-history-v1.json",
                         "tools/comet.py", "tools/gallery.py", "tools/cartridges.py"):
                with self.subTest(variant=variant, path=path):
                    result = self.plan({UI: True, path: True}, variant=variant, authority="declared channel")
                    self.assertEqual(result["tests"], ISO)
                    self.assertFalse(result["review"])

    def test_checkout_launchers_and_boot_helper_inputs_have_separate_routes(self):
        for variant in review.VARIANTS:
            launchers = {"tools/run.cjs": True, "tools/standard-channels.cjs": False}
            result = self.plan(launchers, variant=variant)
            self.assertEqual(result["tests"], KEEP)
            self.assertEqual(result["changes"]["checkout launcher outside Boot"], 2)
            self.assertFalse(result["review"])
            self.assertEqual(self.plan({**launchers, UI: True}, variant=variant)["tests"], PATCH)
            for path in ("tools/native_helper.py", "tools/standard_channels.py", "native/channels.c",
                         "src/host/channel-reader.cjs", "src/host/native-helper.cjs"):
                with self.subTest(variant=variant, path=path):
                    build = self.plan({**launchers, path: True}, variant=variant, impact=["permission"])
                    self.assertEqual(build["tests"], ISO)
                    self.assertEqual(build["review"], ["permission"])
                    self.assertIn(HOLD, build["players"])
            other = self.plan({"tools/another-launcher.cjs": True}, variant=variant)
            self.assertEqual(other["review"], ["unclassified Universal input"])

    def test_test_route_is_independent_of_delivery(self):
        for authority in ("plain", "declared local key", "declared channel"):
            result = self.plan({UI: True}, authority=authority)
            self.assertEqual(result["tests"], PATCH)
            self.assertIn("Review" if authority == "declared channel" else "No online delivery", result["players"])
        self.assertEqual(self.plan({"src/console/menu.cjs": True, "src/console/ui/index.html": True})["tests"], PATCH)
        self.assertEqual(self.plan({UI: True}, new=dict(NEXT, universalBuild=101))["tests"], HOLD)
        self.assertEqual(self.plan({UI: True}, new=dict(NEXT, version="3.0.2"))["tests"], HOLD)

    def test_mixed_changes_choose_wider_evidence_and_preserve_holds(self):
        for reason in review.IMAGE:
            self.assertEqual(self.plan({UI: True}, impact=[reason])["tests"], ISO)
        for reason in review.HOLD:
            result = self.plan({UI: True}, impact=[reason])
            self.assertEqual(result["tests"], HOLD)
            self.assertIn(reason, result["review"])
        result = self.plan({UI: True}, boot={"image/session/volume.py": True}, impact=["rollback-failed"])
        self.assertEqual(result["tests"], ISO)
        self.assertIn(HOLD, result["players"])
        self.assertEqual(self.plan({"other/data": True})["tests"], HOLD)
        self.assertEqual(self.plan(boot={"builder/archives.lock": True})["tests"], ISO)
        self.assertEqual(self.plan(new=dict(NEXT, libraryBaseline=dict(universal="d"*40, universalBuild=104)))["tests"], ISO)

    def test_build_guest_permissions_and_external_recorder_are_separate_inputs(self):
        # The Boot 3.0.3 builder supplied corrected guest archive modes
        # without changing the console or incrementing the ISO build.
        for variant in review.VARIANTS:
            mode_fix = self.plan(base=BASE, new=BASE, variant=variant,
                                 boot={"tools/machine.py": True, "tests/test_machine.py": True})
            self.assertEqual(mode_fix["tests"], ISO)
            self.assertIn("Boot build inputs", mode_fix["imageReasons"])
            recorder = self.plan(base=BASE, new=BASE, variant=variant, boot={"tools/evidence.py": True})
            self.assertEqual(recorder["tests"], KEEP)
            packed = self.plan({"src/checks/saves.cjs": True}, variant=variant)
            self.assertEqual(packed["tests"], ISO)

    def test_size_includes_manifest_names_and_signature(self):
        # Three equal files whose base64 data alone fits, but the signed envelope does not.
        files = {f"src/console/ui/panel-{i}.js": True for i in range(3)}
        result = self.plan(files, size=2**21 - 64)
        self.assertEqual(result["tests"], ISO)
        self.assertGreater(result["estimatedSignedBytes"], 8 * 2**20)
        smaller = self.plan(files, size=2**21 - 2048)
        self.assertEqual(smaller["tests"], PATCH)
        self.assertLess(smaller["estimatedSignedBytes"], 8 * 2**20)

    def test_file_boundaries_match_the_permitted_surface(self):
        for path in ("src/console/storage.cjs", "src/console/ui/key.ts", "src/console/Panel/act.js",
                     "src/host/helper.cjs", "src/runtime/text.cjs", "native/channels.c", "targets.json"):
            self.assertEqual(self.plan({path: True})["tests"], ISO, path)
        self.assertEqual(self.plan({UI: False})["tests"], ISO)
        self.assertEqual(self.plan({UI: True}, size=2**21)["tests"], PATCH)
        for size in (0, 2**21+1):
            self.assertEqual(self.plan({UI: True}, size=size)["tests"], ISO)
        paths = {"src/console/" + str(i) + ".js": True for i in range(256)}
        self.assertEqual(self.plan(paths)["tests"], PATCH)
        self.assertEqual(self.plan(paths, size=32768)["tests"], ISO)
        self.assertEqual(self.plan({**paths, UI: True})["tests"], ISO)


class SourceTests(unittest.TestCase):
    @staticmethod
    def git(folder, *args):
        return subprocess.check_output(["git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                                        "-c", "commit.gpgSign=false", *args], cwd=folder, stderr=subprocess.PIPE,
                                       env=git_environment(isolated=True)).decode().strip()

    def save(self, folder, files):
        for name, value in files.items():
            path = folder / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(value if isinstance(value, str) else json.dumps(value, indent=2)+"\n", encoding="utf-8")
        self.git(folder, "add", "-A")
        self.git(folder, "commit", "-qm", "Fixture")
        return self.git(folder, "rev-parse", "HEAD")

    def setUp(self):
        tmp = tempfile.TemporaryDirectory(dir=scratch())
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.boot, self.app = self.folder / "Boot", self.folder / "Universal"
        for project in (self.boot, self.app):
            project.mkdir()
            self.git(project, "init", "-q", "-b", "main", "--template=")
            self.git(project, "remote", "add", "origin", "https://github.com/someone-in-texas/TeleOS-"+project.name+".git")
        protected = {path if path.endswith((".json", ".cjs")) else path+"/data": "fixed" for path in review.PROTECTED}
        self.package = dict(version="3.0.3", teleosBuild=100)
        baseline = self.save(self.app, {**protected, UI: "before", "package.json": self.package,
                                       "package-lock.json": self.lockfile("3.0.3")})
        self.original = self.save(self.app, {"package.json": dict(self.package, teleosBuild=101)})
        self.lock = dict(BASE, universal=self.original, libraryBaseline=dict(universal=baseline, universalBuild=100))
        self.base = self.save(self.boot, {"sources.lock.json": self.lock, "image/session/console_release.py": "reader"})
        self.candidate = self.save(self.app, {"package.json": dict(self.package, teleosBuild=104), UI: "after"})
        parser = ArgumentParser()
        review.options(parser)
        self.args = parser.parse_args(["--boot", str(self.boot), "--universal", str(self.app),
                                       "--base", self.base, "--console", self.candidate])
        matching_reader = patch.object(review, "READER", digest(b"reader"))
        matching_reader.start()
        self.addCleanup(matching_reader.stop)

    @staticmethod
    def lockfile(version):
        return dict(version=version, packages={"": dict(version=version)})

    def test_drop_in_plus_skipped_build_reads_only_commits(self):
        (self.app / UI).write_text("uncommitted")
        (self.app / "private").write_text("do not report")
        with patch.dict("os.environ", GIT_DIR=str(self.boot / ".git"), GIT_INDEX_FILE=str(self.folder / "other")):
            output = review.compare(self.args)
        self.assertEqual([v["tests"] for v in output["variants"]], [PATCH, PATCH])
        self.assertEqual(output["base"]["consoleBuild"], 101)
        self.assertEqual(output["base"]["libraryBuild"], 100)
        self.assertEqual(output["proposal"]["consoleBuild"], 104)
        self.assertNotIn(str(self.folder), json.dumps(output))
        self.assertNotIn("private", json.dumps(output))
        self.assertEqual((self.app / UI).read_text(), "uncommitted")
        self.assertFalse((self.folder / "other").exists())
        self.assertEqual(self.git(self.app, "rev-parse", "HEAD"), self.candidate)

    def test_exact_manifest_changes_and_inputs_at_same_version(self):
        def route(files):
            self.args.console = self.save(self.app, files)
            return review.compare(self.args)["variants"][0]["tests"]
        self.assertEqual(route({"package.json": dict(version="3.0.4", teleosBuild=105),
                                "package-lock.json": self.lockfile("3.0.4")}), PATCH)
        self.assertEqual(route({"package-lock.json": dict(self.lockfile("3.0.4"), other="dependency")}), ISO)
        self.assertEqual(route({"package.json": dict(self.package, teleosBuild=106),
                                "package-lock.json": self.lockfile("3.0.3"), "src/console/extra.js": "new"}), ISO)

    def test_changed_reader_and_missing_commits_hold(self):
        self.args.console = None
        self.args.head = self.save(self.boot, {"builder/iso": "rebuild"})
        self.assertEqual(review.compare(self.args)["variants"][0]["tests"], ISO)
        self.args.head = self.save(self.boot, {"sources.lock.json": dict(self.lock, universalBuild=109)})
        with self.assertRaises(Problem):
            review.report(self.args)
        for bad in ("0"*40, "--help", "main", "a"*40):
            self.args.head = bad
            with self.assertRaises(Problem):
                review.report(self.args)
        self.args.head = self.base
        with patch.object(review, "READER", digest(b"other")):
            self.assertEqual(review.compare(self.args)["variants"][0]["tests"], HOLD)
        self.git(self.app, "remote", "set-url", "--push", "origin", "https://github.com/example/fork")
        with self.assertRaises(Problem):
            review.report(self.args)

    def test_same_candidate_needs_different_tests_on_two_supported_bases(self):
        panel = "src/console/ui/guide.js"
        middle = self.save(self.app, {panel: "before", "package.json": dict(self.package, teleosBuild=105)})
        middle_iso = self.save(self.boot, {"sources.lock.json": dict(self.lock, universal=middle, universalBuild=105)})
        self.args.console = self.save(self.app, {panel: "after", "package.json": dict(self.package, teleosBuild=109)})
        early = review.compare(self.args)
        self.args.base = middle_iso
        later = review.compare(self.args)
        self.assertEqual(early["proposal"]["console"], later["proposal"]["console"])
        for first, second in zip(early["variants"], later["variants"]):
            self.assertEqual(first["tests"], ISO)
            self.assertIn("console file list or mode", first["imageReasons"])
            self.assertEqual(second["tests"], PATCH)
            self.assertIn(HOLD, second["players"])

    def test_real_git_rename_permission_and_link_changes(self):
        before = self.candidate
        self.git(self.app, "update-index", "--chmod=+x", UI)
        self.git(self.app, "commit", "-qm", "Executable")
        after = self.git(self.app, "rev-parse", "HEAD")
        self.assertEqual(review.changes(self.app, before, after), {UI: False})
        moved = "src/console/ui/new.js"
        (self.app / UI).rename(self.app / moved)
        self.args.console = self.save(self.app, {})
        paths = review.changes(self.app, before, self.args.console)
        self.assertEqual(paths, {UI: False, moved: False})
        self.assertEqual(review.compare(self.args)["variants"][0]["tests"], ISO)
        # Use the Git index so the test also works on hosts without symlink privileges.
        target = self.git(self.app, "rev-parse", "HEAD:" + moved)
        self.git(self.app, "update-index", "--add", "--cacheinfo", "120000," + target + ",docs/link")
        self.git(self.app, "commit", "-qm", "Linked input")
        self.args.console = self.git(self.app, "rev-parse", "HEAD")
        with self.assertRaisesRegex(Problem, "linked input"):
            review.report(self.args)

    def test_console_candidate_is_different_from_a_verified_integration(self):
        new = self.save(self.app, {"src/console/storage.cjs": "different"})
        self.args.console = new
        result = review.compare(self.args)
        self.assertTrue(result["protectedInputsChanged"])
        self.assertEqual(result["variants"][0]["tests"], ISO)
        self.args.console = None
        self.args.head = self.save(self.boot, {"sources.lock.json": dict(self.lock, universal=new, universalBuild=104)})
        with self.assertRaisesRegex(Problem, "claimed library baseline"):
            review.report(self.args)
        changed = dict(self.lock, build=8, universal=new, universalBuild=104,
                       libraryBaseline=dict(universal=new, universalBuild=104))
        self.args.head = self.save(self.boot, {"sources.lock.json": changed})
        for row in review.compare(self.args)["variants"]:
            self.assertEqual(row["tests"], ISO)
            self.assertIn("library baseline changed", row["imageReasons"])
            self.assertIn("untouched original", row["evidence"])

    def test_one_checked_record_cannot_infer_other_images(self):
        self.args.image = self.folder / "record.json"
        self.args.iso_sha256 = "d"*64
        image = dict(format=2, product="TeleOS Boot", architecture="amd64", firmware="x86-64 UEFI",
                     variant="keyboard", version="3.0.3", developerPreview=1, build=7, bootRevision=self.base,
                     upstream={k: self.lock[k] for k in ("universal", "universalBuild", "version")},
                     libraryBaseline=self.lock["libraryBaseline"], preview=dict(inventorySha256="a"*64,
                     channelHelper="b"*64, archiveSha256="c"*64, helper="none", smoke="passed"))
        key = b64encode(bytes.fromhex("302a300506032b6570032100")+b"A"*32).decode()
        for authority, url in (("plain", None), ("declared local key", None), ("declared channel", "https://example.invalid/test")):
            if authority != "plain":
                image["consoleUpdates"] = dict(format=1, publicKey=key, url=url)
            self.args.image.write_text(json.dumps(image))
            output = review.compare(self.args)
            self.assertEqual(len(output["variants"]), 1)
            self.assertEqual(output["variants"][0]["authority"], authority)
            self.assertNotIn(key, json.dumps(output))
            self.assertNotIn("example.invalid", json.dumps(output))
        for edit in (dict(bootRevision="e"*40), dict(variant="virtual"), dict(variant="devices"), dict(build=6),
                     dict(consoleUpdates=dict(format=1, publicKey="", url=None)), dict(format=1), dict(developerPreview=True)):
            self.args.image.write_text(json.dumps({**image, **edit}))
            with self.assertRaises(Problem):
                review.report(self.args)
