"""The default must stay independently reviewable from game and controller manifests."""
import unittest
from unittest.mock import patch

from tools import bundles
from tools.core import Problem, digest, read_json


class HomeTests(unittest.TestCase):
    def test_default_matches_mac_pin_and_requires_notices(self):
        pin = read_json(bundles.HOME)
        files = bundles.home_files(pin)
        self.assertEqual(len(files), 11)
        notices = read_json(bundles.bundle.OFFICIAL)["notices"]
        for item in notices:
            self.assertEqual(files[item["source"]], item["sha256"])
        for field, value in (("default", "plain"), ("format", True), ("revision", "a" * 40),
                             ("source", "other"), ("files", {**files, "other": "0" * 64}),
                             ("files", {**files, "Resources/Mark.png": None})):
            with self.subTest(field=field), self.assertRaises(Problem):
                bundles.home_files({**pin, field: value})
        for name in files:
            with self.subTest(missing=name), self.assertRaises(Problem):
                bundles.home_files({**pin, "files": {k: v for k, v in files.items() if k != name}})

    def test_committed_media_are_exact_and_separate(self):
        pin = read_json(bundles.HOME)
        original = {name: name.encode() for name in pin["files"]}
        pin["files"] = {name: digest(raw) for name, raw in original.items()}
        prefix = "reference/mac/home/"
        lines = "\n".join("100644 blob fake\t" + prefix + name for name in original)
        with patch.object(bundles, "read_json", return_value=pin), patch.object(bundles, "git") as git, \
                patch.object(bundles, "blob", side_effect=lambda _, path, rev: original[path[len(prefix):]]):
            git.return_value = lines
            bundles.verify_home("universal", "build", prefix=prefix)
            git.assert_called_with("universal", "ls-tree", "-r", "build", "--", prefix)
            for changed in (lines.replace("100644", "120000", 1), lines + "\n100644 blob fake\tother",
                            lines.replace("Mark.png", "mark.png")):
                git.return_value = changed
                with self.assertRaises(Problem):
                    bundles.verify_home("universal", "build", prefix=prefix)
            git.return_value = lines
            original["Resources/Twilight.png"] = b"changed"
            with self.assertRaisesRegex(Problem, "Twilight"):
                bundles.verify_home("universal", "build", prefix=prefix)

    def test_standalone_game_selection_is_exact_and_versioned_separately(self):
        with patch.object(bundles, "verify_export") as compare:
            bundles.verify_game_bundle("universal", "build")
        (repo, revision, prefix, files, label), _ = compare.call_args
        self.assertEqual((repo, revision, prefix), ("universal", "build", "reference/mac/bundle/"))
        self.assertEqual(len(files), 70)
        self.assertEqual(sum(name.startswith("Cartridges/CometRun/") for name in files), 52)
        self.assertEqual(sum(name.startswith("Controllers/") for name in files), 2)
        self.assertEqual(sum(name.startswith("Shops/Game Gallery/") for name in files), 14)
        for path in ("LICENSE", "NOTICE", "Shops/Game Gallery/NOTICE"):
            self.assertIn(path, files)
        self.assertEqual(files["NOTICE"], read_json(bundles.HOME)["files"]["NOTICE"])
        with patch.object(bundles, "git", return_value=""):
            with self.assertRaisesRegex(Problem, label):
                bundles.verify_game_bundle("universal", "build")
