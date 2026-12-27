from pathlib import Path
import os
import subprocess
import tempfile
import unittest

from contract.readiness.v1 import retest
from tools.core import git_environment, scratch


class ChangeCoverage(unittest.TestCase):
    def test_unknown_or_shared_dependencies_broaden_scope(self):
        for path in ("new/file", "contract/saves/v1/SaveCodec.js", "package-lock.json",
                     "tools/system.py", "native/windows/driver.cpp", "docs/SAVE-SPEC.md",
                     "release/coordination.json", "tests/fixtures/a", "src/host/isolation.cjs",
                     "src/updates/feed.cjs", "src/runtime/bridge.cjs", ".github/workflows/test.yml"):
            plan = retest.affected({path: [], "README.md": ["Prose"]})
            self.assertEqual(plan["level"], "high", path)
            self.assertIn("SETUP-03", plan["checks"]["windows-arm64"])
            self.assertNotIn("SETUP-03", plan["checks"]["linux-x64"])
            self.assertIn("S12.loop", plan["checks"]["mac"])
        for missing in (None, {}):
            self.assertEqual(retest.affected(missing)["level"], "high")

    def test_release_always_includes_core(self):
        change = {"docs/guide.md": ["More information."]}
        self.assertFalse(any(retest.affected(change)["checks"].values()))
        for target, ids in retest.affected(change, release=True)["checks"].items():
            self.assertIn("S01", ids, target)
            self.assertIn("PAD-18", ids, target)
            self.assertNotIn("PAD-18.device", ids)
        plan = retest.affected({"src/console/settings.cjs": None})
        self.assertEqual(plan["level"], "routine")
        self.assertIn("P02.device", plan["checks"]["linux-arm64"])
        self.assertEqual(retest.affected({"release/review.json": None})["level"], "review")
        for cmd in ("npm ci --ignore-scripts", "sudo reboot", "    ./build", "git clone here"):
            self.assertEqual(retest.classify("README.md", [cmd])[0], "high")

    def test_actual_diff_checks_fence_contents_and_deleted_paths(self):
        old = Path.cwd()
        with tempfile.TemporaryDirectory(dir=scratch()) as tmp:
            os.chdir(tmp)
            try:
                def git(*args):
                    return subprocess.check_output(["git", "-c", "user.name=Fixture", "-c",
                        "user.email=fixture@example.invalid", *args], env=git_environment(isolated=True),
                        stderr=subprocess.PIPE).decode().strip()
                git("init", "-b", "main")
                def save(body):
                    Path("Guide.md").write_text(body)
                    git("add", "Guide.md")
                    git("commit", "-m", "Fixture")
                    return git("rev-parse", "HEAD")
                initial = save("Hello\n~~~\nblue\n~~~\n")
                docs = save("Welcome\n~~~\nblue\n~~~\n")
                code = save("Welcome\n~~~\ngreen\n~~~\n")
                self.assertEqual(retest.affected(retest.diff(initial, docs))["level"], "docs")
                self.assertEqual(retest.affected(retest.diff(docs, code))["level"], "high")
                self.assertIsNone(retest.diff("0" * 40, docs))
                self.assertIsNone(retest.diff("--help", docs))
                git("rm", "Guide.md")
                git("commit", "-m", "Remove")
                self.assertIsNone(retest.diff(code, git("rev-parse", "HEAD")))
            finally:
                os.chdir(old)
