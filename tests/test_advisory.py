"""Offline tests. Never inspect a contributor's site or make real network requests."""
from contextlib import redirect_stdout
from datetime import datetime, timezone
from io import StringIO
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import teleos
from tools import advisory as site, release
from tools.core import ROOT, read_json, scratch


class SiteTests(unittest.TestCase):
    def setUp(self):
        self.released = read_json(release.DEFAULT)["published"]

    def test_missing_stale_newer_and_malformed_fields(self):
        for value, action in [("", "review"), ("1.9.9", "stale"), ("2.10.1", "newer"),
                              ("2.1.0", "current"), ("bad", "review")]:
            docs = {"src/catalog.mjs": "export const version = '" + value + "'"}
            checks = site.analyze(docs, self.released)
            self.assertIn(action, checks[0][-1])
            self.assertEqual(checks[0][1], "2.1.0")
            self.assertIn("future launch only", checks[-1][-1])
            self.assertIn("missing", checks[1][2])
        self.released["universal"] = {"version": "2.1.0"}
        self.assertIn("released Universal", site.analyze({}, self.released)[-1][-1])

    def test_local_text_is_inert_and_redacted(self):
        template = site.PROMPT.replace(site.MAC, "${repo}")
        catalog = (f"export const repo = '{site.MAC}'\nexport const version = '2.1.0'\n"
                   f"export const installPrompt = `{template}`\nthrow Error('never print this text')")
        docs = {"src/catalog.mjs": catalog,
                "README.md": "The guides target TeleOS 2.1.0, build 20.",
                "content/open-source.md": f"[history]({site.MAC}/releases) [latest]({site.MAC}/releases/tag/v2.1.0)"}
        checks = site.analyze(docs, self.released)
        self.assertTrue(all(row[-1] == "current" for row in checks[:4]))
        self.assertNotIn("never print", str(checks))
        self.assertIn(("Direct release link", "v2.1.0", "v2.1.0", "current"), checks)
        docs["src/catalog.mjs"] = catalog.replace("this Mac", "any machine")
        self.assertIn("compare to", site.analyze(docs, self.released)[3][-1])

    def test_live_missing_agent_and_older_link(self):
        docs = {path: "These guides cover TeleOS 2.1.0.\n" + site.PROMPT for path in site.LIVE}
        docs[site.LIVE[-1]] += f"[history]({site.MAC}/releases/tag/v2.0.0)"
        checks = {row[0]: row for row in site.analyze(docs, self.released, True)}
        self.assertIn("missing", checks["Agent installation references"][2])
        self.assertIn("v2.0.0", checks["Direct release link"])
        self.assertIn("current", checks["Installation prompt in /install/index.md"])

    def test_match_the_complete_published_tag(self):
        for expected, linked, matches in (("v2.1.0", "v2.1.0-rc.2", False),
                                          ("v2.1.0", "v2.1.0-build.21", False),
                                          ("v2.1.0-build.21", "v2.1.0-build.21", True)):
            self.released["mac"]["tag"] = expected
            docs = {"content/open-source.md": f"[link]({site.MAC}/releases/tag/{linked})"}
            checks = {row[0]: row for row in site.analyze(docs, self.released)}
            self.assertEqual(checks["Direct release link"][-1] == "current", matches)

    def test_network_is_opt_in_limited_and_never_follows_redirects(self):
        with patch.object(site, "HTTPSConnection") as conn:
            result = conn.return_value.getresponse.return_value
            result.status = 302
            with self.assertRaises(ValueError):
                site.fetch(site.LIVE[0])
            conn.assert_called_once_with("teleos.games", timeout=2)
            result.status = 200
            result.read.return_value = b"x" * (site.LIMIT + 1)
            with self.assertRaises(ValueError):
                site.fetch(site.LIVE[1])
            with self.assertRaises(ValueError):
                site.fetch("https://other.example")
            self.assertEqual(conn.return_value.close.call_count, 2)
        with patch.object(site, "fetch", side_effect=TimeoutError), redirect_stdout(StringIO()):
            self.assertEqual(site.online(), {})

    def test_bounded_worker_failures_and_soft_launch_are_advisory(self):
        out = StringIO()
        with patch.object(site.subprocess, "run", side_effect=[
                subprocess.TimeoutExpired("git", 8), OSError("private local details")]) as run, redirect_stdout(out):
            site.report(live=True)
            self.assertEqual([call.kwargs["timeout"] for call in run.call_args_list], [8, 12])
        self.assertIn("timed out", out.getvalue())
        self.assertNotIn("private local details", out.getvalue())
        for due, status in (("2026-12-23T19:30:00Z", "planned"),
                            ("2026-12-23T18:30:00Z", "overdue"), ("later", "Invalid")):
            out = StringIO()
            with redirect_stdout(out):
                site.follow_up(due, datetime(2026, 12, 23, 19, tzinfo=timezone.utc))
            self.assertIn(status, out.getvalue())
        result = subprocess.CompletedProcess([], 0, b"stale docs", b"")
        with patch.object(site.subprocess, "run", return_value=result) as run, redirect_stdout(out):
            site.report(followup="2099-01-01T00:00:00Z")
            self.assertIn("stale docs", out.getvalue())
            self.assertEqual(run.call_count, 1)
            self.assertNotIn("live", run.call_args.args[0])

    def test_missing_and_broken_config_exit_successfully(self):
        with tempfile.TemporaryDirectory(dir=scratch()) as temp:
            config = Path(temp) / "invalid.json"
            for value in ("bad", json.dumps({"format": 1}), json.dumps({"format": 1, "repositories": {
                    "website": {"path": None}}})):
                config.write_text(value)
                result = subprocess.run([sys.executable, "-B", "teleos.py", "site", "--config", config],
                                        cwd=ROOT, capture_output=True, timeout=15)
                self.assertEqual(result.returncode, 0)
                self.assertIn(b"Advisory complete", result.stdout)
                self.assertNotIn(b"Traceback", result.stdout + result.stderr)

    def test_console_commands_never_call_the_site_checker(self):
        with patch.object(site, "report", side_effect=RuntimeError("site offline")) as checker:
            for args in (["release"], ["parity"], ["bundle", "validate", "--profile", "fork"]):
                with patch.object(sys, "argv", ["teleos.py", *args]), redirect_stdout(StringIO()):
                    self.assertIsNone(teleos.main())
                checker.assert_not_called()
            with patch.object(sys, "argv", ["teleos.py", "site"]), redirect_stdout(StringIO()):
                self.assertEqual(teleos.main(), 0)
                checker.assert_called_once()
