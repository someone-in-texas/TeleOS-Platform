"""Portable CI. Run every validation offline and never treat pending approvals as a CI failure."""
import json
import os
from pathlib import Path
import subprocess
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from contract.readiness.v1.evidence import sha
from contract.safety import export_directory
from tools import baseline, parity, readiness, verify
from tools.core import ROOT, git, require


def run(*command):
    result = subprocess.run([sys.executable, "-E", "-B", "-s", *command], cwd=ROOT,
                            capture_output=True, timeout=480)
    if result.returncode:
        print("Check failed.", command[0], command[1], flush=True)
        raise SystemExit(result.returncode)


def main():
    suite = os.environ["SUITE"]
    gate = os.environ.get("GATE", "report")
    require(suite in ("quick", "full", "pilot", "review"), "unknown suite")
    require(gate in ("report", "preview", "stable", "coordinated"), "unknown gate")
    commit = git(ROOT, "rev-parse", "HEAD")
    require(sha(commit) and commit == os.environ.get("GITHUB_SHA", commit), "unexpected checkout")
    require(not git(ROOT, "status", "--porcelain"), "use a clean disposable checkout")
    policy, fingerprint = readiness.policy_data()
    if suite == "full":
        run("teleos.py", "verify")
    else:
        verify.local_checks()
        baseline.check_snapshot()
        run("teleos.py", "parity")
        run("-m", "unittest", "tests.test_readiness", "tests.test_release", "tests.test_parity",
            "tests.test_routing", "tests.test_retest", "tests.test_saves", "tests.test_advisory")
        if suite != "review":
            run("teleos.py", "compat")
    run("teleos.py", "release")
    if gate != "report":
        # Only this explicitly requested step propagates a pending gate.
        result = subprocess.run([sys.executable, "-B", "teleos.py", "release", "--" + gate],
                                cwd=ROOT, timeout=60)
        if result.returncode:
            return result.returncode
    result = dict(format=1, type="teleos.platform-verification", revision=commit, policy=fingerprint,
                  inventory=len(list(parity.items())), checks=len(policy["checks"]), suite=suite, gate=gate)
    require(not git(ROOT, "status", "--porcelain") and git(ROOT, "rev-parse", "HEAD") == commit,
            "tracked input changed")
    out = ROOT / "out"
    out.mkdir(mode=0o700, exist_ok=True)
    export_directory(out)
    folder = out / "readiness"
    folder.mkdir(mode=0o700)
    with (folder / "verification.json").open("x", encoding="utf-8") as stream:
        json.dump(result, stream, sort_keys=True)
        stream.write("\n")
    print("Verified", result["inventory"], "inventory entries and", result["checks"], "classified checks.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        sys.exit("Incomplete Platform verification. Run the same suite in a clean local clone.")
