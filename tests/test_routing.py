from unittest import TestCase
from contract.readiness.v1 import routing as ci


class RoutingTests(TestCase):
    def plan(self, project="TeleOS-Universal", event="push", level="high", public=False, ref=None,
             subject="Code", fork=False, mode="quick", target="all", **changes):
        repo = dict(full_name=ci.OWNER + "/" + project, id=ci.REPOS[project], owner={"id": 225304264},
                    fork=False, private=not public, visibility="public" if public else "private", default_branch="main")
        repo.update(changes)
        event_data = dict(repository=repo, head_commit={"message": subject}, deleted=False,
                          pull_request={"head": {"repo": {"id": 1 if fork else repo["id"]}}},
                          inputs={"mode": mode, "target": target})
        return ci.route(project, event, event_data, ref or "refs/heads/main", level)

    def test_different_visibility_and_untrusted_sources(self):
        for public in (False, True):
            for level in ("high", "routine"):
                result = self.plan(level=level, public=public)
                self.assertEqual(result["mode"], "quick")
                self.assertEqual(result["targets"], list(ci.PRIMARY) if public else ci.QUICK)
            for level in ("docs", "review"):
                self.assertEqual(self.plan(level=level, public=public)["targets"], [])
            self.assertEqual(self.plan(event="pull_request", public=public, level="routine")["mode"], "duplicate")
            pr = self.plan(public=public, event="pull_request", fork=True, subject="Code [CI full]")
            self.assertEqual(pr["mode"], "full" if public else "quick")
            self.assertEqual(pr["exchange"], public)
        self.assertEqual(self.plan(public=True, event="pull_request")["mode"], "full")
        for edit in (dict(visibility=None), dict(visibility="internal"), dict(private=False),
                     dict(full_name="fork/demo"), dict(id=1), dict(owner={"id": 1}),
                     dict(event="pull_request_target"), dict(event="schedule"),
                     dict(public=True, ref="refs/heads/secondary", event="schedule")):
            with self.assertRaises(ValueError):
                self.plan(**edit)
        self.assertTrue(self.plan(public=True, event="schedule")["exchange"])

    def test_manual_and_limited_bootstrap(self):
        for target in ci.PRIMARY:
            for mode in ("quick", "full"):
                result = self.plan(event="workflow_dispatch", mode=mode, target=target)
                self.assertEqual(result["targets"], [target])
                self.assertFalse(result["exchange"])
                self.assertEqual(result, self.plan(ref=ci.BOOTSTRAP, subject=f"Review [CI {mode} {target}]"))
        self.assertEqual(self.plan(subject="Job [CI full]")["mode"], "quick")
        self.assertEqual(self.plan(public=True, ref=ci.BOOTSTRAP, subject="Job [CI full]")["mode"], "quick")
        self.assertTrue(self.plan(ref=ci.BOOTSTRAP, subject="Job [CI full]")["exchange"])
        self.assertEqual(self.plan(project="TeleOS-Platform", ref=ci.BOOTSTRAP,
                                   subject="Verify [CI pilot]")["mode"], "pilot")
        for bad in ("test", "full\nnext", "linux-x64 && exit 0", "", None):
            for field in ("mode", "target"):
                with self.assertRaises(ValueError):
                    self.plan(event="workflow_dispatch", **{field: bad})
        with self.assertRaises(ValueError):
            self.plan(ref=ci.BOOTSTRAP, subject="Job [CI pilot]")

    def test_summary_never_masks_a_cancelled_or_skipped_job(self):
        self.assertTrue(ci.passed("full", True, "success", "success"))
        self.assertTrue(ci.passed("full", False, "success", "skipped"))
        self.assertTrue(ci.passed("docs", False, "skipped", "skipped"))
        for state in ("failure", "cancelled", "skipped", ""):
            self.assertFalse(ci.passed("full", True, "success", state))
            self.assertFalse(ci.passed("quick", False, state, "skipped"))
            self.assertFalse(ci.passed("full", True, state, "success"))
        self.assertFalse(ci.passed("docs", False, "success", "skipped"))
