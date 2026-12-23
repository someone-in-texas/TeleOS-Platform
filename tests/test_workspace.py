from contextlib import redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from tools import workspace as w
from tools.core import Problem, ROOT, git_environment, scratch


def init(path, origin, branch="main"):
    path.mkdir(parents=True, exist_ok=True)
    def git(*args):
        return subprocess.run(["git", "-C", str(path), *args], check=True, env=git_environment(isolated=True),
                              stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    git("init", "-b", branch)
    git("remote", "add", "origin", "git@github.com:" + origin + ".git")
    return git


class WorkspaceTests(unittest.TestCase):
    def setUp(self):
        base = scratch()
        temp = tempfile.TemporaryDirectory(dir=base)
        self.addCleanup(temp.cleanup)
        self.temp = Path(temp.name).resolve()
        self.platform = self.temp / "a project"
        self.config = self.platform / "workspace.local.json"
        self.git = init(self.platform, w.DEFAULTS["platform"])
        (self.platform / ".gitignore").write_text("/.local/\n/workspace.local.json\n")
        # These fixture roots live in ignored Platform temp space by design.
        parent = w.parent_repo
        outside = patch.object(w, "parent_repo", lambda path: None if path.parent == self.temp else parent(path))
        outside.start()
        self.addCleanup(outside.stop)

    def write(self, **repos):
        self.config.write_text(json.dumps({"format": 1, "repositories": repos}))

    def check(self, expected=True, share=False):
        out = StringIO()
        with redirect_stdout(out):
            self.assertEqual(w.doctor(self.platform, share=share), expected, out.getvalue())
        return out.getvalue()

    def test_standalone_and_optional_missing(self):
        self.assertIn("mac omitted", self.check())
        self.write(website={"path": "../missing"})
        self.assertIn("missing directory", self.check())
        self.write(mac={"path": "../missing"})
        self.assertIn("missing directory", self.check(False))

    def test_literals_fork_dirty_and_push_mismatch(self):
        name = "path with spaces $(false)"
        path = self.temp / name
        git = init(path, "fork/host", "internal-name")
        self.write(universal={"path": "../" + name, "origin": "fork/host"})
        self.assertIn("unborn / clean", self.check())
        (path / "sensitive").write_text("never print")
        self.assertIn("internal-name / unborn / dirty", self.check())
        shared = self.check(share=True)
        for value in (name, "sensitive", "internal-name", "fork/host"):
            self.assertNotIn(value, shared)
        git("remote", "set-url", "--push", "origin", "https://github.com/example/other")
        self.assertIn("wrong origin", self.check(False))
        git("remote", "set-url", "--push", "origin", "https://github.com/fork/host")
        git("add", "sensitive")
        before = (path / ".git/index").read_bytes()
        self.assertIn("dirty", self.check())
        self.assertEqual(before, (path / ".git/index").read_bytes())

    def test_absolute_and_home_paths(self):
        path = self.temp / "home dir"
        init(path, w.DEFAULTS["universal"])
        for literal in (str(path), "~/home dir"):
            with patch.dict(os.environ, HOME=str(self.temp), USERPROFILE=str(self.temp)):
                self.write(universal={"path": literal})
                self.assertIn("unborn / clean", self.check())

    def test_wrong_and_nested_roots(self):
        outer = self.temp / "outer"
        init(outer, w.DEFAULTS["universal"])
        (outer / "src").mkdir()
        self.write(universal={"path": str(outer / "src")})
        self.assertIn("enclosing", self.check(False))
        init(outer / "src", w.DEFAULTS["universal"])
        self.assertIn("enclosing", self.check(False))
        self.write(universal={"path": "../outer"}, gallery={"path": "../outer"})
        self.assertIn("duplicate", self.check(False))
        (self.temp / "plain").mkdir()
        self.write(universal={"path": "../plain"})
        self.assertIn("independent Git root", self.check(False))

    def test_linked_paths_and_duplicates(self):
        real = self.temp / "real"
        init(real, w.DEFAULTS["universal"])
        try:
            (self.temp / "alias").symlink_to(real, target_is_directory=True)
        except OSError:
            self.skipTest("directory links unavailable")
        self.write(universal={"path": "../alias"})
        self.assertIn("aliased", self.check(False))
        self.write(universal={"path": "../alias"}, mac={"path": "../real"})
        self.assertIn("duplicate", self.check(False))
        (self.platform / ".local").symlink_to(real, target_is_directory=True)
        with self.assertRaises(Problem):
            w.prepare(self.platform)
        with self.assertRaises(Problem):
            scratch(self.platform)
        self.assertFalse((real / "work").exists())
        self.assertFalse((real / "tmp").exists())

    def test_missing_pin_and_wrong_origin(self):
        path = self.temp / "other"
        init(path, w.DEFAULTS["mac"])
        self.write(gallery={"path": "../other"})
        self.assertIn("wrong origin", self.check(False))
        self.write(mac={"path": "../other"})
        self.assertIn("missing pinned revision", self.check(False))
        with self.assertRaises(Problem):
            w.reference("mac", self.platform)

    def test_invalid_config(self):
        for data in ('{}', '[]', '{"format":true}', '{"format":1,"format":1}',
                     '{"format":1,"repositories":{"unknown":{}}}',
                     '{"format":1,"repositories":{"mac":{"path":"", "origin":42}}}',
                     '{"format":1,"repositories":{"universal":{"path":".","origin":null}}}',
                     '{"format":1,"workingCopies":{"elsewhere":"."}}'):
            self.config.write_text(data)
            with self.assertRaises(Problem):
                w.load(self.platform)

    def test_website_mistakes_cannot_invalidate_a_console_checkout(self):
        path = self.temp / "other"
        init(path, w.DEFAULTS["mac"])
        original = w.git
        def pinned(root, *args, **kwargs):
            if root == path and args == ("rev-parse", "--verify", w.PIN["mac"]["revision"] + "^{commit}"):
                return w.PIN["mac"]["revision"]
            return original(root, *args, **kwargs)
        sites = [None, {"path": "../other"}, {"path": []}, {"path": ".", "origin": None}]
        loop = self.temp / "cycle"
        try:
            loop.symlink_to(loop, target_is_directory=True)
            sites.append({"path": "../cycle"})
        except OSError:
            pass
        with patch.object(w, "git", pinned):
            for spec in sites:
                self.write(mac={"path": "../other"}, website=spec)
                self.assertIn("(advisory)", self.check())
                self.assertEqual(w.reference("mac", self.platform), path)
            self.config.write_text(json.dumps({"format": 1, "repositories": {"mac": {"path": "../other"}},
                                               "workingCopies": {"web": None}}))
            self.assertIn("(advisory)", self.check())
            self.assertEqual(w.reference("mac", self.platform), path)

    def test_scratch_is_ignored_and_drafts_are_preserved(self):
        with redirect_stdout(StringIO()):
            w.prepare(self.platform)
            work = self.platform / ".local/work"
            init(work / "gallery", w.DEFAULTS["gallery"])
            draft = work / "gallery/unpublished"
            draft.write_text("untouched")
            w.prepare(self.platform, True)
            self.assertEqual(draft.read_text(), "untouched")
            self.assertTrue(w.ignored(self.platform, work))
            note = work / "platform/note"
            note.write_text("private")
            self.git("add", "-f", ".local/work/platform/note")
            with self.assertRaises(Problem):
                w.prepare(self.platform)

    def test_new_work_requires_ignored_location(self):
        (self.platform / ".gitignore").write_text("")
        with self.assertRaises(Problem):
            w.prepare(self.platform)
        self.assertFalse((self.platform / ".local/work").exists())

    def test_git_fixture_writes_and_optional_clone_ignore_hook_environment(self):
        injected = {k: "outside" for k in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE",
                                          "GIT_OBJECT_DIRECTORY", "GIT_CONFIG_COUNT", "GIT_TEMPLATE_DIR")}
        with patch.dict(os.environ, injected), patch.object(subprocess, "run") as run:
            init(self.temp / "fixture", "example/project")("add", "file")
            with patch.object(w, "exact_root", return_value=True), patch.object(w, "ignored", return_value=True), \
                    patch.object(w, "origin_matches", return_value=True), redirect_stdout(StringIO()):
                w.prepare(self.platform, gallery=True)
            self.assertEqual(len(run.call_args_list), 4)
            for call in run.call_args_list:
                self.assertFalse(injected.keys() & call.kwargs["env"].keys())
                self.assertEqual(call.kwargs["env"]["GIT_CONFIG_GLOBAL"], os.devnull)
