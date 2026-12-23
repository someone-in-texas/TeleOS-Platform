from copy import deepcopy
import unittest
from unittest.mock import patch

from tools import baseline, parity
from tools.core import PIN, ROOT, Problem, read_json


class InventoryTests(unittest.TestCase):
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
        for kind in ("static", "browser", "emulated", "cross-build"):
            result = deepcopy(example)
            result["execution"] = kind
            result["observations"][0]["status"] = "automated"
            with self.assertRaises(Problem):
                parity.validate_result(result)
        for target in parity.TARGETS:
            result = deepcopy(example)
            result.update(target=target, execution="native",
                          arch="x64" if target.endswith("x64") else "arm64")
            result["observations"][0]["status"] = "manual"
            self.assertEqual(parity.validate_result(result), 1)
            result["observations"].append(result["observations"][0])
            with self.assertRaises(Problem):
                parity.validate_result(result)

    def test_internal_link_and_heading_checks(self):
        with patch.object(baseline, "blob", return_value=b"## Known\n"):
            self.assertEqual(baseline.render("a", "[ok](#known)", {"a": "blob"}, None), "[ok](#known)")
            for link in ("[bad](missing.md)", "[bad](#absent)", "[bad](file:///tmp)"):
                with self.assertRaises(Problem):
                    baseline.render("a", link, {"a": "blob"}, None)
