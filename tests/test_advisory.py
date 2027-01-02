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
        # The version comparisons below exercise a published 2.1 baseline.
        self.released = read_json(ROOT / "tests/fixtures/coordination-v21.json")["published"]

    def test_published_mac_with_a_development_preview(self):
        published = read_json(release.DEFAULT)["published"]
        mac = published["mac"]
        docs = {"content/install.md": f"TeleOS Universal **development preview** {site.UNIVERSAL}",
                "content/open-source.md": f"[Current Mac]({site.MAC}/releases/tag/{mac['tag']})"}
        def observations():
            return {row[0]: row for row in site.analyze(docs, {"mac": mac}, public_sources=["universal"])}
        self.assertEqual(observations()["Direct release link"][-1], "current")
        self.assertEqual(observations()["Universal preview label"][-1], "current")
        docs["content/install.md"] = f"TeleOS Universal {site.UNIVERSAL}\nUnrelated development preview"
        self.assertNotEqual(observations()["Universal preview label"][-1], "current")

    def test_source_visibility_is_explicit_and_independent_of_releases(self):
        for edition, url, title in (("mac", site.MAC, "TeleOS for Mac"),
                                    ("universal", site.UNIVERSAL, "TeleOS Universal")):
            docs = {"content/install.md": f"{title} source preview for x64 and ARM64. [source]({url})"}
            prefix = "Mac" if edition == "mac" else "Universal"
            checks = {row[0]: row for row in site.analyze(docs, {})}
            self.assertEqual(checks[prefix + " visibility"][1:3], ("private", "linked"))
            checks = {row[0]: row for row in site.analyze(docs, {}, public_sources=[edition])}
            self.assertEqual(checks[prefix + " visibility"][1], "public source preview")
            self.assertEqual(checks[prefix + " preview label"][-1], "current")
            self.assertEqual(checks[prefix + " release claims"][-1], "current")
            self.assertNotIn("Direct release link", str(checks))
            docs["content/open-source.md"] = f"{url}/releases/latest"
            checks = {row[0]: row for row in site.analyze(docs, {}, public_sources=[edition])}
            self.assertIn("remove installer", checks[prefix + " release claims"][-1])
            self.assertEqual(site.states({edition: {}}, [edition])[edition], "published stable")
        self.assertEqual(site.states({}, ["platform"])["platform"], "public source")
        with self.assertRaises(ValueError):
            site.states({}, ["typo"])

    def test_two_public_sources_have_one_exact_prompt_and_no_implied_tag(self):
        guide = "/blob/main/docs/agent-install-instructions.md"
        catalog = (f"export const repo = '{site.MAC}'\nexport const universal = '{site.UNIVERSAL}'\n"
                   f"export const installPrompt = '{site.SHARED}'\nexport const guideVersion = '3.0'")
        docs = {"src/catalog.mjs": catalog,
                "content/install.md": f"TeleOS Universal source preview · Windows and Linux · x64 and ARM64 {site.UNIVERSAL}",
                "content/open-source.md": f"Choose one console. [Shared contracts]({site.PLATFORM})"}
        for path in ("content/agents.md", "src/discovery.mjs", "scripts/build.mjs"):
            docs[path] = "Windows and Linux " + site.UNIVERSAL + guide + "\n" + site.MAC + guide
        def result():
            return {row[0]: row for row in site.analyze(docs, self.released, False, ["universal", "platform"])}
        checks = result()
        for key in ["Catalog installation prompt", "Universal CPUs", "Universal installation references",
                    "Windows", "Linux", "Platform role"]:
            self.assertEqual(checks[key][-1], "current", key)
        self.assertNotIn("Universal Direct release link", checks)
        self.assertIn("guide series only", checks["Guide series"][-1])
        docs["src/catalog.mjs"] = catalog.replace("saves.", "saves. Edited")
        docs["content/agents.md"] += "-copy"
        docs["scripts/build.mjs"] = site.UNIVERSAL + guide + "-backup"
        self.assertNotEqual(result()["Catalog installation prompt"][-1], "current")
        self.assertNotEqual(result()["Universal installation references"][-1], "current")

    def test_stable_versions_and_complete_tags_are_edition_specific(self):
        self.released["universal"] = {"version": "3.0.1", "tag": "v3.0.1-build.80"}
        docs = {path: site.SHARED + "\n" + site.AGENT + "\n" + site.UNIVERSAL + "/blob/main/docs/agent-install-instructions.md"
                for path in site.LIVE}
        docs[site.LIVE[-1]] += (f"\nTeleOS Universal 3.0.1. [history]({site.UNIVERSAL}/releases)"
                                f" [release]({site.UNIVERSAL}/releases/tag/v3.0.1-build.80)")
        checks = {row[0]: row for row in site.analyze(docs, self.released, True)}
        self.assertEqual(checks["Universal Direct release link"][-1], "current")
        self.assertEqual(checks["Universal version"][-1], "current")
        self.assertEqual(checks["Universal visibility"][1], "published stable")
        self.assertNotEqual(checks["Direct release link"][-1], "current")
        self.assertNotIn("Universal preview label", checks)
        docs[site.LIVE[-1]] = docs[site.LIVE[-1]].replace("build.80", "build.801").replace("3.0.1.", "3.0.1-rc.1")
        newer = {row[0]: row for row in site.analyze(docs, self.released, True)}
        self.assertNotEqual(newer["Universal Direct release link"][-1], "current")
        self.assertNotEqual(newer["Universal version"][-1], "current")

    def test_published_preview_keeps_its_label_and_checks_the_exact_build(self):
        self.released["universal"] = {"version": "3.0.4", "build": 102, "tag": "v3.0.4",
                                      "channel": "source-preview"}
        url = site.UNIVERSAL
        line = f"[TeleOS Universal 3.0.4, build 102 · development preview]({url}/releases/tag/v3.0.4)"
        def check(text):
            docs = {"content/open-source.md": text + f" [History]({url}/releases)"}
            return {row[0]: row for row in site.analyze(docs, self.released)}
        good = check(line)
        self.assertEqual(good["Universal visibility"][1], "published source preview")
        for key in ("preview label", "preview build", "version", "Direct release link", "Release history"):
            self.assertEqual(good["Universal " + key][-1], "current")
        self.assertEqual(good["Windows"][1], "preview guidance")
        for stale in (line.replace("102", "103"), line.replace("v3.0.4", "v3.0.40"),
                      line.replace("development preview", "stable") + "\nUnrelated development preview"):
            self.assertNotEqual(check(stale)["Universal preview build"][-1], "current")
        self.assertNotEqual(check(line.replace("development preview", "stable"))["Universal preview label"][-1],
                            "current")

    def test_offline_source_preview_keeps_missing_links_advisory(self):
        with patch.object(site, "online", side_effect=AssertionError), patch.object(site, "committed", return_value={}), \
                redirect_stdout(StringIO()) as out:
            site.inspect("local", None, "universal")
        self.assertIn("mac · published stable", out.getvalue())
        self.assertIn("universal · published source preview", out.getvalue())
        self.assertIn("platform · private", out.getvalue())
        self.assertIn("No observations", out.getvalue())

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

    def test_draft_guides_do_not_lend_their_version_to_an_older_mac_build(self):
        docs = {"src/catalog.mjs": "export const macBuild = 20\nexport const guideVersion = '3.0'"}

        def checks(reference):
            docs["README.md"] = ("The guides target TeleOS 3.0. The screenshot tour and published Mac reference "
                                 "remain at " + reference)
            return {row[0]: row for row in site.analyze(docs, self.released)}

        current = checks("2.1.0, build 20.")
        for label in ("README Mac reference", "README Mac build", "Catalog Mac build"):
            self.assertEqual(current[label][-1], "current")
        for label in ("README guides", "Guide series"):
            self.assertIn("guide series only", current[label][-1])
        self.assertIn("stale", checks("2.0.0, build 20.")["README Mac reference"][-1])
        for text in ("2.0.0, build 20.", "2.1.0-rc.1, build 20.", "2.1.0, build 200.",
                     "2.1.0, build 20.1", "2.1.0, build 20beta", "2.1.0. Example build 20."):
            self.assertNotEqual(checks(text)["README Mac build"][-1], "current", text)
        docs["src/catalog.mjs"] = "export const macBuild = 20 + 1"
        self.assertNotEqual(checks("2.1.0, build 20.")["Catalog Mac build"][-1], "current")

    def test_shared_guide_index_and_exact_build_link(self):
        routes = ("agents.md", "install/index.md", "docs/compatibility/index.md", "open-source/index.md")
        index = "\n".join(f"[page](https://teleos.games/{route})" for route in routes)
        for url in (site.MAC, site.UNIVERSAL):
            index += f"\n[guide]({url}/blob/main/docs/agent-install-instructions.md)"
        current = f"[TeleOS for Mac 2.1.0, build 20]({site.MAC}/releases/tag/v2.1.0)"
        docs = {"/llms.txt": index, "/open-source/index.md": current}

        def result(label):
            rows = site.analyze(docs, self.released, live=True, public_sources=["universal"])
            return {row[0]: row[-1] for row in rows}[label]

        self.assertEqual(result("Published guide index"), "current")
        self.assertEqual(result("Published Mac build"), "current")
        for bad in (*routes, site.MAC, site.UNIVERSAL):
            docs["/llms.txt"] = index.replace(bad, bad + "-extra")
            self.assertNotEqual(result("Published guide index"), "current", bad)
        docs["/llms.txt"] = "These guides cover TeleOS 2.0.0.\n" + index
        self.assertIn("stale", result("Published guide index"))
        for change in ("build 20", "v2.1.0", "2.1.0,"):
            docs["/open-source/index.md"] = current.replace(change, change + "1")
            self.assertNotEqual(result("Published Mac build"), "current", change)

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
