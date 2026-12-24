from copy import deepcopy
from contextlib import redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import re
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from contract.safety import Invalid
from tools import baseline, parity
from tools.core import PIN, ROOT, Problem, read_json, scratch


class InventoryTests(unittest.TestCase):
    def test_implementation_slices_cover_the_inventory(self):
        text = (ROOT / "docs/next/01-universal-parity.md").read_text(encoding="utf-8")
        slices = text.split("## Build and verify in slices")[1].split("## Required evidence")[0]
        ids = set()
        for group, start, last in re.findall(r"\b([A-Z]+)-([0-9]{2})(?:–([0-9]{2}))?\b", slices):
            ids.update(f"{group}-{number:02}" for number in range(int(start), int(last or start) + 1))
        self.assertEqual(ids, {row["id"] for row in parity.items()})

    def test_dashboard_replacement_preserves_previous_on_failure_and_rejects_links(self):
        with tempfile.TemporaryDirectory(dir=scratch()) as temp:
            root = Path(temp)
            original = root / "previous.md"
            parity.write_dashboard(original, b"first")
            with patch.object(Path, "replace", side_effect=OSError), self.assertRaises(OSError):
                parity.write_dashboard(original, b"next")
            self.assertEqual(list(root.iterdir()), [original])
            target = root / "destination.md"
            os.link(original, target)
            with self.assertRaises(Invalid):
                parity.write_dashboard(target, b"changed")
            target.unlink()
            try:
                target.symlink_to(original)
                (root / "alias").symlink_to(root, target_is_directory=True)
            except OSError:
                self.skipTest("links unavailable")
            for link in (target, root / "alias/previous.md"):
                with self.assertRaises(Invalid):
                    parity.write_dashboard(link, b"changed")
            self.assertEqual(original.read_bytes(), b"first")

    def test_sources_dashboard_and_pin(self):
        baseline.check_snapshot()
        data = read_json(parity.INVENTORY)
        rows = list(parity.items(data))
        self.assertEqual(parity.dashboard(data).encode(), parity.DASHBOARD.read_bytes())
        self.assertEqual({row["class"] for row in rows}, parity.CLASSES)
        self.assertTrue({"HOME-01", "WEB-01", "BUILD-06", "AGENT-01", "SHOP-17",
                         "PAD-18", "PHOTO-05", "UPD-12"} <= {row["id"] for row in rows})
        self.assertEqual(data["revision"], PIN["mac"]["revision"])

    def test_bad_status_duplicate_id_pin_and_empty_criterion(self):
        data = read_json(parity.INVENTORY)
        for change in (
            lambda obj, rows: rows.append(rows[0]),
            lambda obj, rows: rows[0]["status"].update(mac="automated"),
            lambda obj, rows: rows[0].update(acceptance=""),
            lambda obj, rows: obj.update(revision="0" * 40),
            lambda obj, rows: rows[0].update(evidence=["../secret"]),
            lambda obj, rows: rows[0]["status"].pop("linux-arm64"),
        ):
            copy = deepcopy(data)
            change(copy, copy["groups"][0]["items"])
            with self.assertRaises(Problem):
                list(parity.items(copy))

    def test_results_require_real_native_evidence(self):
        example = read_json(ROOT / "parity/example-result.json")
        self.assertEqual(parity.validate_result(example), 1)
        for kind in ("static", "browser", "virtualized", "emulated", "cross-build"):
            result = deepcopy(example)
            result["execution"] = kind
            result["observations"][0]["status"] = "automated"
            with self.assertRaises(Problem):
                parity.validate_result(result)
        for target in parity.TARGETS:
            result = deepcopy(example)
            family = target.split("-")[0]
            result.update(target=target, execution="native",
                          os={"linux": "Linux 6.12 Debian", "windows": "Windows 11"}.get(family, example["os"]),
                          arch="x64" if target.endswith("x64") else "arm64")
            result["observations"][0]["status"] = "manual"
            self.assertEqual(parity.validate_result(result), 1)
            result["observations"].append(result["observations"][0])
            with self.assertRaises(Problem):
                parity.validate_result(result)

    def test_wrong_native_machine_reference_and_malformed_reports(self):
        example = read_json(ROOT / "parity/example-result.json")
        example["execution"] = "native"
        for edit in ({"target": "linux-arm64"}, {"target": "windows-x64", "os": "Windows 11"},
                     {"revision": "f" * 40}, {"revision": 5}, {"date": "20260214"}, {"format": True},
                     {"target": "macos-arm64", "revision": "0" * 40},
                     {"os": "macOS"}, {"observations": [False]}, {"observations": ["unreadable"]}):
            with self.subTest(edit=edit), self.assertRaises(Problem):
                parity.validate_result({**example, **edit})
        for edit in ({"id": "NO-99"}, {"id": []}, {"status": []}, {"method": 1}):
            report = deepcopy(example)
            report["observations"][0].update(edit)
            with self.subTest(edit=edit), self.assertRaises(Problem):
                parity.validate_result(report)

    def test_guest_observations_require_the_matching_mode_and_earn_no_credit(self):
        for mode, letter in [("virtualized", "V"), ("emulated", "E")]:
            with self.subTest(mode=mode):
                self.check_guest(mode, letter)

    def check_guest(self, execution, letter):
        data = read_json(parity.INVENTORY)
        data["groups"] = data["groups"][:1]
        group = data["groups"][0]
        group["items"] = group["items"][:1]
        row = group["items"][0]
        row["status"] = dict.fromkeys(parity.TARGETS, "untested")
        row.pop("results", None)
        target = "linux-arm64"
        row["status"][target] = execution
        with self.assertRaises(Problem):
            list(parity.items(data))
        row["results"] = {target: "guest.json"}
        sample = read_json(ROOT / "parity/example-result.json")
        sample.update(target=target, os="Linux 6.12", execution=execution, revision="d" * 40)
        sample["observations"] = [{"id": row["id"], "status": execution,
                                   "method": "ARM guest", "observed": "Synthetic data"}]
        for mode in ("native", "virtualized", "emulated", "static", "cross-build", "browser"):
            if mode == execution:
                continue
            with self.assertRaises(Problem):
                parity.validate_result({**sample, "execution": mode}, {row["id"]})
        for edit in ({"os": "macOS 15"}, {"os": "Linux"}, {"arch": "x64"}):
            with self.assertRaises(Problem):
                parity.validate_result({**sample, **edit}, {row["id"]})
        with tempfile.TemporaryDirectory(dir=scratch()) as folder, patch.object(parity, "RESULTS", Path(folder)):
            path = Path(folder) / "guest.json"
            path.write_text(json.dumps(sample))
            evidence = {}
            self.assertEqual(list(parity.items(data, evidence=evidence)), [row])
            self.assertEqual(evidence, {})
            self.assertIn(f"[{letter}](results/guest.json)", parity.dashboard(data))
            for status in ("partial", "automated", "manual", "virtualized", "emulated"):
                if status == execution:
                    continue
                row["status"][target] = status
                with self.assertRaises(Problem):
                    list(parity.items(data))
            row["status"][target] = execution
            path.write_text(json.dumps({**sample, "target": "windows-arm64", "os": "Windows 11"}))
            with self.assertRaises(Problem):
                list(parity.items(data))

    def test_partial_observations_require_a_native_report_and_earn_no_credit(self):
        data = read_json(parity.INVENTORY)
        data["groups"] = data["groups"][:1]
        row = data["groups"][0]["items"][0]
        data["groups"][0]["items"] = [row]
        row["status"] = dict.fromkeys(parity.TARGETS, "untested")
        row.pop("results", None)
        row["status"]["linux-arm64"] = "partial"
        with self.assertRaises(Problem):
            list(parity.items(data))
        row["results"] = {"linux-arm64": "example.json"}
        sample = read_json(ROOT / "parity/example-result.json")
        sample.update(target="linux-arm64", os="Linux 6.8", revision="d" * 40)
        observation = {"id": row["id"], "status": "partial", "method": "synthetic input",
                       "observed": "one size only"}
        sample["observations"] = [observation]
        for mode in ["static", "cross-build", "virtualized", "emulated", "browser"]:
            with self.assertRaises(Problem):
                parity.validate_result({**sample, "execution": mode}, {row["id"]})
        sample["execution"] = "native"
        with tempfile.TemporaryDirectory(dir=scratch()) as folder:
            root = Path(folder)
            inventory, dashboard = root / "input.json", root / "dashboard.md"
            inventory.write_text(json.dumps(data))
            report = root / "example.json"
            report.write_text(json.dumps(sample))
            with patch.object(parity, "RESULTS", root), patch.object(parity, "INVENTORY", inventory), \
                    patch.object(parity, "DASHBOARD", dashboard):
                credit = {}
                self.assertEqual(len(list(parity.items(evidence=credit))), 1)
                self.assertEqual(credit, {})
                output = StringIO()
                with redirect_stdout(output):
                    parity.report(SimpleNamespace(write=True, id=row["id"]))
                self.assertIn("[P](results/example.json)", dashboard.read_text(encoding="utf-8"))
                for expected in ("synthetic input", "one size only", "d" * 40):
                    self.assertIn(expected, output.getvalue())
                observation["status"] = "automated"
                report.write_text(json.dumps(sample))
                with self.assertRaises(Problem):
                    list(parity.items())

    def test_internal_link_and_heading_checks(self):
        with patch.object(baseline, "blob", return_value=b"## Known\n"):
            self.assertEqual(baseline.render("a", "[ok](#known)", {"a": "blob"}, None), "[ok](#known)")
            for link in ("[bad](missing.md)", "[bad](#absent)", "[bad](file:///tmp)"):
                with self.assertRaises(Problem):
                    baseline.render("a", link, {"a": "blob"}, None)
