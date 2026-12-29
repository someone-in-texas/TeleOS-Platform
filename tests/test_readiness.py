"""Synthetic release decisions. No fixture is release evidence."""
from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from contract.readiness.v1 import evidence as ev
from contract.safety import Invalid, read_json
from tools import parity, readiness as r, release
from tools.core import ROOT, Problem, digest, scratch


class Decisions(unittest.TestCase):
    def setUp(self):
        self.policy, self.sha = r.policy_data()
        self.review = dict(format=1, candidates={"mac": "a" * 40, "universal": "b" * 40}, policy=self.sha,
                           decisions=dict.fromkeys(r.REVIEWS, "approved"), exceptions=[], reports=[],
                           resolutions=[], carry=[])
        self.review["decisions"]["authorization"] = "pending"
        self.record = read_json(release.DEFAULT)
        self.record["review"] = "approved"
        product = self.record["product"]
        product["contracts"]["saves"] = 1
        product["capabilities"] = sorted(r.CAPABILITIES)
        for name, host in self.record["implementations"].items():
            host.update(deepcopy(product), revision=self.review["candidates"][name],
                        state="candidate", build=host["build"] + 1)
        directory = TemporaryDirectory(dir=scratch())
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.path = self.root / "review.json"
        (self.root / "evidence").mkdir()

    def sample(self, target="linux-arm64", keys=None, physical=False):
        mac = target == "mac"
        arch = "arm64" if mac else target.split("-")[1]
        family = "macos" if mac else target.split("-")[0]
        proc = lambda version: {"arch": arch, "version": version}
        procs = dict(node=proc("24.1.0"), python=proc("3.12.1"), electron=proc("45.8.2"),
                     helper=proc("1.0"), app=None)
        if mac:
            procs = dict.fromkeys(procs)
            procs["app"] = proc(self.record["product"]["version"])
        rows = ev.scope(self.policy, target)
        if keys is None:
            keys = [k for k, row in rows.items() if physical or row["tier"] != 3]
        return dict(format=2, type="teleos.evidence", policy=self.sha, fixtures=self.policy["fixtures"],
                    baseline=self.policy["reference"], target=target, date="2026-01-01",
                    revision=r.candidate(self.review, target), machine=arch, processes=procs,
                    execution="native" if physical else "virtualized",
                    source="local", image="local", run=0, os=dict(family=family, version="10.0"),
                    backend="x11" if family == "linux" else family, limitations=[] if physical else ["virtual"],
                    observations=[dict(id=k, method=rows[k]["evidence"][0], outcome="passed",
                                       reason="ok", risk="none") for k in keys])

    def save(self, doc, accept=True):
        raw = json.dumps(doc).encode()
        name = digest(raw)
        (self.root / "evidence" / (name + ".json")).write_bytes(raw)
        selected = [o["id"] for o in doc["observations"] if accept and o["outcome"] == "passed"]
        self.review["reports"].append(dict(digest=name, accepted=selected))
        return name

    def write(self):
        self.path.write_text(json.dumps(self.review))

    def decide(self, mode="preview"):
        self.write()
        return r.evaluate(self.record, mode, self.path)

    def complete(self, physical=False):
        for target in ("mac", *ev.PRIMARY):
            self.save(self.sample(target, physical=physical))

    def test_labels_audit_authorization_and_legacy_isolation(self):
        self.complete()
        self.assertEqual(self.decide()["issues"], [])
        self.assertEqual(self.decide("stable")["issues"], [])
        self.assertTrue(self.decide("coordinated")["issues"])
        with redirect_stdout(StringIO()):
            r.report(self.record, "preview", self.path)
            self.review["decisions"]["audit"] = "pending"
            self.assertEqual(self.decide()["issues"], [])
            with self.assertRaises(Problem):
                r.report(self.record, "preview", self.path)
        self.review["decisions"]["preview-label"] = "pending"
        self.assertIn("preview-label pending", self.decide()["issues"])
        self.assertEqual(self.decide("stable")["issues"], [])

    def test_dashboard_names_the_affected_image_and_preserves_earlier_failures(self):
        doc = self.sample(keys=["BUILD-01", "S01", "S12"])
        doc.update(source="actions", image="ubuntu-24.04-arm", run=10, backend="xvfb",
                   limitations=["virtual", "xvfb"])
        doc["observations"][0].update(outcome="failed", reason="assertion")
        doc["observations"][1].update(outcome="blocked", reason="incomplete")
        digest = self.save(doc)
        self.assertEqual(ev.validate(doc, self.policy, self.sha), 3)
        line = parity.evidence_row(digest, doc, set(), False)
        self.assertIn("virtualized · ubuntu-24.04-arm", line)
        self.assertIn(digest + ".json) · earlier", line)
        self.assertIn("0 / 3 | BUILD-01 failed, S01 blocked", line)
        self.assertIn("current | 1 / 3", parity.evidence_row(digest, doc, {"S12"}, True))

    def test_native_scope_and_promises(self):
        self.complete(physical=True)
        self.assertEqual(self.decide("coordinated")["issues"], [])
        self.assertTrue(release.assess(self.record)[0])  # still needs strict historical proof
        self.record["implementations"]["mac"]["revision"] = "d" * 40
        self.assertTrue(self.decide("stable")["issues"])
        self.assertFalse(self.decide()["issues"])
        self.record["product"]["contracts"].pop("saves")
        self.assertIn("saves contract", " ".join(self.decide("stable")["issues"]))

    def test_zero_wrong_candidate_stale_inputs_and_missing_target(self):
        self.assertTrue(self.decide()["issues"])
        for key, length in (("revision", 40), ("baseline", 40), ("fixtures", 64), ("policy", 64)):
            doc = self.sample()
            doc[key] = "e" * length
            self.save(doc)
            self.assertEqual(set(self.decide()["targets"]["linux-arm64"][1].values()), {"stale"})
            if key != "revision":
                with self.assertRaises(Invalid):
                    ev.validate(doc, self.policy, self.sha)
        self.complete()
        self.assertFalse(self.decide()["issues"])
        self.review["reports"].pop()
        self.assertIn("linux-arm64", " ".join(self.decide()["issues"]))
        self.review["policy"] = "1" * 64
        with self.assertRaises(Problem):
            self.decide()

    def test_blocked_subcheck_does_not_inherit_success(self):
        self.complete()
        doc = self.sample(keys=["S01", "P01", "SETUP-01", "S12"])
        for obs, outcome in zip(doc["observations"], ("blocked", "skipped", "untested")):
            obs.update(outcome=outcome, reason="incomplete")
        self.save(doc)
        states = self.decide()["targets"]["linux-arm64"][1]
        self.assertEqual([states[o["id"]] for o in doc["observations"]],
                         ["blocked", "skipped", "untested", "passed"])
        self.assertIn("linux-arm64 S01 blocked", self.decide()["issues"])
        self.assertEqual(len(states), sum(x["tier"] == 1 for x in ev.scope(self.policy, doc["target"]).values()))

    def test_failure_is_sticky_even_on_hardware_or_a_retry(self):
        self.complete()
        doc = self.sample(keys=["PAD-18.device"], physical=True)
        doc["observations"][0].update(outcome="failed", reason="assertion", risk="consent")
        failed = self.save(doc)
        passed = self.save(self.sample(keys=["PAD-18.device"], physical=True))
        self.assertIn("linux-arm64 PAD-18.device consent", self.decide()["issues"])
        self.assertEqual(self.decide()["targets"]["linux-arm64"][3]["PAD-18.device"], "failed")
        self.review["resolutions"].append(dict(target="linux-arm64", id="PAD-18.device",
              failure=failed, replacement=passed, reason="Corrected cancellation and repeated the physical check"))
        self.assertFalse(self.decide()["issues"])
        self.review["reports"].reverse()
        with self.assertRaises(Problem):
            self.decide()

    def test_resolution_is_scoped_to_the_evidence_allowed_by_each_gate(self):
        self.complete(physical=True)
        bad = self.sample(keys=["S01"])
        bad["observations"][0].update(outcome="failed", reason="assertion", risk="recovery")
        failure = self.save(bad)
        replacement = self.save(self.sample(keys=["S01"]))
        self.review["resolutions"].append(dict(target="linux-arm64", id="S01", failure=failure,
            replacement=replacement, reason="Verified recovery on the fixed virtual desktop"))
        self.assertFalse(self.decide()["issues"])
        issue = "linux-arm64 S01 recovery"
        self.assertIn(issue, self.decide("coordinated")["issues"])
        self.review["candidates"]["universal"] = "c" * 40
        self.assertIn(issue, self.decide()["issues"])
        self.review["reports"][-1]["accepted"] = []
        with self.assertRaises(Problem):
            self.decide()

    def test_hosted_desktop_retry_cannot_close_a_different_image_failure(self):
        self.complete()
        bad = self.sample(keys=["BUILD-01"])
        bad.update(source="actions", image="ubuntu-24.04-arm", run=1, backend="xvfb",
                   limitations=["virtual", "xvfb"])
        good = dict(deepcopy(bad), image="ubuntu-22.04-arm", run=2)
        bad["observations"][0].update(outcome="failed", reason="assertion")
        failure, replacement = self.save(bad), self.save(good)
        self.review["resolutions"].append(dict(target="linux-arm64", id="BUILD-01", failure=failure,
            replacement=replacement, reason="The replacement ran on an older desktop image"))
        self.assertIn("linux-arm64 BUILD-01 failed", self.decide()["issues"])

    def test_older_observation_cannot_overwrite_a_later_block(self):
        blocked = self.sample(keys=["S01"])
        blocked["date"] = "2026-01-02"
        blocked["observations"][0].update(outcome="blocked", reason="incomplete")
        self.save(blocked)
        self.save(self.sample(keys=["S01"]))
        with self.assertRaises(Problem):
            self.decide()

    def test_exact_threshold_and_exclusions(self):
        for n, d, expected in ((0, 0, False), (94, 99, False), (19, 20, True), (26, 27, True),
                               (25, 27, False), (100, 100, True)):
            self.assertEqual(r.threshold(n, d), expected)
        self.complete()
        doc = self.sample(keys=["WEB-09.shader"])
        doc["observations"][0].update(outcome="blocked", reason="unsupported")
        doc["limitations"].append("no-webgl")
        self.save(doc)
        self.assertFalse(self.decide()["issues"])
        self.assertTrue(self.decide("stable")["issues"])
        item = dict(target="linux-arm64", id="WEB-09.shader", approved=False, kind="excluded",
                    reason="Disabled acceleration on this platform, reviewed Canvas fallback", fallback="WEB-09")
        self.review["exceptions"].append(item)
        with self.assertRaises(Problem):
            self.decide()
        item["approved"] = True
        result = self.decide("stable")
        self.assertEqual(result["issues"], [])
        self.assertEqual(result["targets"]["linux-arm64"][2][item["id"]], "excluded")
        doc = self.sample(keys=["WEB-09.video"])
        doc["observations"][0].update(outcome="skipped", reason="unavailable")
        self.save(doc)
        self.review["exceptions"].append(dict(item, id="WEB-09.video"))
        self.assertEqual(self.decide("stable")["issues"], ["linux-arm64 Tier 2 below 95%"])
        item["id"] = "P01"
        with self.assertRaises(Problem):
            self.decide()

    def test_linux_images_remain_distinct_and_match_cpu(self):
        for target, suffix in (("linux-arm64", "-arm"), ("linux-x64", "")):
            doc = self.sample(target, ["SETUP-01"])
            doc.update(source="actions", run=14, backend="xvfb", limitations=["virtual", "xvfb"])
            for release in ("22.04", "24.04"):
                doc["image"] = "ubuntu-" + release + suffix
                self.assertEqual(ev.validate(doc, self.policy, self.sha), 1)
                for bad in [dict(backend="x11"), dict(limitations=["virtual"]), dict(image="ubuntu-latest"),
                            dict(image="ubuntu-" + release + ("" if suffix else "-arm"))]:
                    with self.assertRaises(Invalid):
                        ev.validate(dict(doc, **bad), self.policy, self.sha)

    def test_malformed_observations_and_scope(self):
        for change in (
            lambda d: d.update(format=True),
            lambda d: d.update(target="windows-arm64"),
            lambda d: d.update(execution="cross-build"),
            lambda d: d.update(execution="emulated"),
            lambda d: d.update(machine="x64"),
            lambda d: d.update(execution="native", source="actions", image="ubuntu-24.04-arm", run=1),
            lambda d: d["processes"]["electron"].update(arch="x64"),
            lambda d: d.update(backend="unknown"),
            lambda d: d.update(observations=[]),
            lambda d: d["observations"].append(d["observations"][0]),
            lambda d: d["observations"][0].update(id="SETUP-03", method="install"),
            lambda d: d["observations"][0].update(id="PAD-18.device", method="device"),
            lambda d: d["observations"][0].update(method="community"),
            lambda d: d["observations"][0].update(risk="recovery"),
            lambda d: d["observations"][0].update(reason="unavailable"),
            lambda d: d["observations"][0].update(detail="text"),
        ):
            doc = self.sample(keys=["SETUP-01"])
            change(doc)
            with self.assertRaises(Invalid):
                ev.validate(doc, self.policy, self.sha)

    def test_invalidation_dedup_and_carry_forward(self):
        doc = self.sample(keys=["PAD-18.device"], physical=True)
        doc["revision"] = "c" * 40
        name = self.save(doc)
        self.review["carry"] = [{"from": name, "target": "linux-arm64", "id": "PAD-18.device",
                                  "reason": "Reviewed unchanged detection and motor code"}]
        self.assertEqual(self.decide()["targets"]["linux-arm64"][3]["PAD-18.device"], "stale")
        self.review["reports"].append(self.review["reports"][0])
        with self.assertRaises(Problem):
            self.decide()
        self.review["reports"].pop()
        (self.root / "evidence" / (name + ".json")).write_text("{}")
        with self.assertRaises(Problem):
            self.decide()

    def test_incomplete_classification_or_unknown_dependency(self):
        rows = list(parity.items())
        for change in (lambda p: p["checks"].pop("S01"), lambda p: p["checks"].pop("HOME-01"),
                       lambda p: p["checks"]["HOST-01"].update(tier=True),
                       lambda p: p["checks"]["P02"].update(method=""),
                       lambda p: p["checks"]["PAD-18"].update(tier=2),
                       lambda p: p["checks"]["P04"].update(evidence=[]),
                       lambda p: p.update(fixtures="0" * 64), lambda p: p.update(inventory="0" * 64)):
            policy = deepcopy(self.policy)
            change(policy)
            with self.assertRaises((Problem, Invalid)):
                r.validate_policy(policy, rows)

    def test_not_reviewed_and_content_identity(self):
        doc = self.sample(keys=["P01"])
        name = self.save(doc, accept=False)
        self.assertEqual(self.decide()["targets"]["linux-arm64"][1]["P01"], "untested")
        path = self.root / "evidence" / (name + ".json")
        with redirect_stdout(StringIO()):
            r.results(path, doc["revision"], doc["target"])
            for rev, target in (("c" * 40, doc["target"]), (doc["revision"], "mac")):
                with self.assertRaises(Problem):
                    r.results(path, rev, target)
        with self.assertRaises(Invalid):
            ev.decode(b'{"a": 1, "a": 1}')

    def test_volunteer_privacy_and_limits(self):
        raw = (ev.HERE / "compatibility.example.json").read_bytes()
        doc = ev.decode(raw)
        self.assertEqual(ev.community(doc, len(raw)), {})
        doc["environment"] = "physical"
        self.assertEqual(ev.community(doc, len(raw)), {"MENU-08.tone": "failed"})
        for edit in (dict(path="private"), dict(controller="a serial"), dict(backend="windows"),
                     dict(build=True), dict(version="dev"), dict(observed={}), dict(automatic=[]),
                     dict(observed=dict(doc["observed"], reconnect="confirmed")), dict(limitations=[])):
            with self.assertRaises(Invalid):
                ev.community({**doc, **edit}, len(raw))
        with self.assertRaises(Invalid):
            ev.community(doc, 4097)
        with self.assertRaises(Invalid):
            ev.validate(doc, self.policy, self.sha)

    def test_disjoint_modes(self):
        result = subprocess.run([sys.executable, "teleos.py", "release", "--stable", "--preview"],
                                cwd=ROOT, capture_output=True, timeout=20)
        self.assertEqual(result.returncode, 2)
