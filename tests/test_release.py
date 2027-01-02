"""Promotion tests use invented results in disposable directories only."""
from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from contract.safety import Invalid
from tools import parity, release
from tools.core import Problem, ROOT, read_json, scratch


def open_items(output):
    prefix = "  Open · "
    return [line[len(prefix):] for line in output.getvalue().splitlines() if line.startswith(prefix)]


class CoordinationTests(unittest.TestCase):
    def setUp(self):
        self.record = read_json(release.DEFAULT)
        self.host = self.record["implementations"]["universal"]

    def test_desktop_publications_and_strict_mode(self):
        gaps, coverage = release.assess(self.record)
        self.assertIn("windows-arm64 needs reviewed native results", gaps)
        self.assertIn("linux-arm64 needs reviewed native results", gaps)
        self.assertEqual(set(self.record["published"]), {"mac", "universal"})
        self.assertEqual(self.record["published"]["universal"]["channel"], "source-preview")
        self.assertEqual(set(coverage), set(parity.TARGETS))
        output = StringIO()
        with redirect_stdout(output):
            release.report()
        for name, published in self.record["published"].items():
            line = f"{name} published {published['tag']} build {published['build']} {published['revision']}"
            self.assertIn(line, output.getvalue())
        self.assertEqual(open_items(output), gaps)

    def test_development_before_the_first_public_tag(self):
        self.record["published"].pop("universal")
        self.host.update(state="development")
        with TemporaryDirectory(dir=scratch()) as folder:
            path = Path(folder) / "development.json"
            path.write_text(json.dumps(self.record), encoding="utf-8")
            output = StringIO()
            with redirect_stdout(output):
                release.report(path)
            self.assertIn("universal has no recorded release", output.getvalue())
            self.assertIn("universal is in development", open_items(output))
        self.host.update(state="published")
        with self.assertRaisesRegex(Problem, "matching published record"):
            release.assess(self.record)

    def test_coordinated_report_lists_each_blocker_once(self):
        from tools import readiness

        gaps, _ = release.assess(self.record)
        issues = readiness.evaluate(self.record, "coordinated")["issues"]
        output = StringIO()
        with redirect_stdout(output), self.assertRaisesRegex(Problem, "requirements are unmet"):
            release.report(coordinated=True)
        listed = open_items(output)
        self.assertEqual(set(listed), set(gaps) | set(issues))
        self.assertEqual(len(listed), len(set(listed)))
        self.assertIn("Technical readiness blocked", output.getvalue())

    def test_schema_and_semantic_errors(self):
        for edit in (
            lambda r: r.update(format=True),
            lambda r: r.update(baseline="1" * 40),
            lambda r: r.update(feed="download"),
            lambda r: r["product"]["contracts"].update(bridge=2),
            lambda r: r["product"]["contracts"].pop("shop"),
            lambda r: r["product"]["capabilities"].append("home"),
            lambda r: r["published"]["mac"].update(tag="v9.0.0"),
            lambda r: r["published"]["mac"].update(published="2026-13-32T00:00:00Z"),
            lambda r: r["published"]["universal"].update(revision="f" * 40),
            lambda r: r["published"]["universal"].update(channel="beta"),
            lambda r: r["implementations"]["universal"].update(build=0),
            lambda r: r["implementations"]["universal"].update(revision="0" * 40),
            lambda r: r["implementations"]["universal"]["targets"].pop("windows-arm64"),
            lambda r: r["implementations"]["universal"]["targets"]["linux-arm64"].update(support="development"),
            lambda r: r["implementations"]["universal"]["targets"]["macos-x64"].update(support="primary"),
            lambda r: r["implementations"]["universal"]["targets"]["windows-x64"].update(evidence="native"),
        ):
            record = deepcopy(self.record)
            edit(record)
            with self.assertRaises((Problem, Invalid)):
                release.assess(record)

    def test_optional_companion_contract_is_separate_from_shop_format(self):
        shared = self.record["product"]["contracts"]
        self.assertEqual(shared["shop"], 1)
        self.assertEqual(shared["sourceMoves"], 1)
        self.host["contracts"].pop("sourceMoves")
        self.assertIn("universal common contracts differ", release.assess(self.record)[0])
        self.host["contracts"]["sourceMoves"] = 2
        with self.assertRaises(Invalid):
            release.assess(self.record)
        # Old records remain valid. The companion never changes format 1.
        self.host["contracts"].pop("sourceMoves")
        self.record["implementations"]["mac"]["contracts"].pop("sourceMoves")
        shared.pop("sourceMoves")
        self.assertNotIn("universal common contracts differ", release.assess(self.record)[0])

    def test_published_host_requires_its_exact_public_revision(self):
        # The working candidate can already be a later build.
        entry = self.record["published"]["mac"]
        host = self.record["implementations"]["mac"]
        host.update({key: entry[key] for key in release.IDENTITY}, state="published")
        release.assess(self.record)
        entry.update(revision="a" * 40)
        with self.assertRaisesRegex(Problem, "matching published record|published Mac tag or revision changed"):
            release.assess(self.record)

    def test_independent_platform_rebuild(self):
        self.host.update(version="2.1.0", build=6, state="candidate")
        self.record["published"]["universal"] = {
            "version": "2.1.0", "revision": "b" * 40, "build": 5,
            "tag": "v2.1.0-build.5", "published": "2026-12-23T00:00:00Z"}
        self.assertTrue(release.assess(self.record)[0])
        for version, build in (("2.1.0", 5), ("2.0.0", 7)):
            self.host.update(version=version, build=build)
            with self.assertRaises(Problem):
                release.assess(self.record)

    def test_review_and_complete_native_evidence_at_each_exact_revision(self):
        # Reproduce the pre-3.0 native gate with its matching frozen Mac reference.
        self.record = read_json(ROOT / "tests/fixtures/coordination-v21.json")
        self.host = self.record["implementations"]["universal"]
        with TemporaryDirectory(dir=scratch()) as folder:
            directory = Path(folder)
            inventory = read_json(parity.INVENTORY)
            rows = [r for g in inventory["groups"] for r in g["items"]]
            for row in rows:
                row.pop("results", None)
                row["status"] = dict.fromkeys(parity.TARGETS, "untested")
            self.host.update(state="candidate", **self.record["product"])
            for name, host in self.record["implementations"].items():
                for target, status in host["targets"].items():
                    if status["support"] == "development":
                        continue
                    status["evidence"] = "native"
                    sample = read_json(ROOT / "parity/example-result.json")
                    family = target.split("-")[0]
                    sample.update(target=target, revision=host["revision"], execution="native",
                                  os={"linux": "Linux 6", "windows": "Windows 11"}.get(family, "macOS 14"),
                                  arch="x64" if target.endswith("x64") else "arm64", observations=[])
                    for row in rows:
                        row["status"][target] = "automated"
                        row.setdefault("results", {})[target] = target + ".json"
                        sample["observations"].append({"id": row["id"], "status": "automated",
                            "method": "synthetic unit test", "observed": "fixture only"})
                    (directory / (target + ".json")).write_text(json.dumps(sample))
            filename = directory / "inventory.json"
            filename.write_text(json.dumps(inventory))
            with patch.object(parity, "RESULTS", directory), patch.object(parity, "INVENTORY", filename):
                self.assertEqual(release.assess(self.record)[0], ["compatibility review pending"])
                self.record["review"] = "approved"
                self.assertEqual(release.assess(self.record)[0], [])
                candidate = directory / "record.json"
                candidate.write_text(json.dumps(self.record))
                with redirect_stdout(StringIO()):
                    release.report(candidate, coordinated=True)
                self.host["version"] = "2.1.1"
                self.assertIn("universal product version differs", release.assess(self.record)[0])
                self.host["version"] = self.record["product"]["version"]
                for target in ("linux-arm64", "windows-arm64"):
                    path = directory / (target + ".json")
                    before = path.read_text()
                    report = json.loads(before)
                    report["observations"][0]["status"] = "partial"
                    rows[0]["status"][target] = "partial"
                    filename.write_text(json.dumps(inventory))
                    path.write_text(json.dumps(report))
                    with self.assertRaisesRegex(Problem, "lacks complete native evidence"):
                        release.assess(self.record)
                    rows[0]["status"][target] = "automated"
                    filename.write_text(json.dumps(inventory))
                    path.write_text(before)
                    guest = json.loads(before)
                    for execution in ("virtualized", "emulated"):
                        guest["execution"] = execution
                        for row, observation in zip(rows, guest["observations"]):
                            row["status"][target] = observation["status"] = execution
                        filename.write_text(json.dumps(inventory))
                        path.write_text(json.dumps(guest))
                        with self.assertRaisesRegex(Problem, "lacks complete native evidence"):
                            release.assess(self.record)
                    for row in rows:
                        row["status"][target] = "automated"
                    filename.write_text(json.dumps(inventory))
                    for edit in ({"revision": "c" * 40}, {"execution": "emulated"}, {"execution": "virtualized"}):
                        path.write_text(json.dumps({**json.loads(before), **edit}))
                        with self.assertRaises(Problem):
                            release.assess(self.record)
                    path.write_text(before)
