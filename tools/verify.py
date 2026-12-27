"""Reproducible offline checks with a separate, read-only integration mode."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from types import SimpleNamespace
from urllib.parse import unquote, urlsplit

from contract import bundle
from . import baseline, bundles, compat, parity, release, workspace
from .core import ROOT, Problem, digest, exact_root, git, git_bytes, inside, read_json, require, scratch, unique


def local_checks():
    require(exact_root(ROOT), "verify requires a Platform checkout")
    for local in ("workspace.local.json", ".local", "out"):
        probe = local if local.endswith(".json") else local + "/check"
        require(not git(ROOT, "ls-files", "--", local) and workspace.ignored(ROOT, ROOT / probe),
                "local data must be ignored and untracked")
    require(not any(row.startswith(("160000 ", "120000 ")) for row in
                    git(ROOT, "ls-files", "--stage").splitlines()), "review nested repositories or links")
    tracked = set(git(ROOT, "ls-files").splitlines())
    count = 0
    for name in sorted(tracked):
        if not name.endswith(".md"):
            continue
        source = ROOT / name
        for _, url in baseline.LINK.findall(source.read_text(encoding="utf-8")):
            link = urlsplit(url)
            if link.scheme:
                require(link.scheme == "https" and link.hostname, "review link in " + name)
                continue
            path = (source.parent / unquote(link.path)).resolve() if link.path else source
            require(inside(path, ROOT) and path.exists(), "missing relative link in " + name)
            rel = path.relative_to(ROOT).as_posix()
            require(rel in tracked or (path.is_dir() and any(f.startswith(rel + "/") for f in tracked)),
                    "relative link references untracked content in " + name)
            if link.fragment:
                require(link.fragment in baseline.headings(path.read_text(encoding="utf-8")),
                        "missing linked heading in " + name)
            count += 1
    print("Verified local exclusions, tracked file types and", count, "relative links.")


def check_universal():
    repos, drafts = workspace.load()
    require("universal" in repos, "configure Universal for integration")
    root, origin = repos["universal"]
    require("universal" not in workspace.problems(ROOT, repos, drafts) and root.is_dir()
            and exact_root(root) and workspace.origin_matches(root, origin),
            "expected an independent Universal checkout with matching origin")
    commit = git(root, "rev-parse", "--verify", "HEAD^{commit}")
    try:
        lock = json.loads(git_bytes(root, "cat-file", "blob", commit + ":contract.lock.json"),
                          object_pairs_hook=unique)
    except (ValueError, RecursionError) as error:
        raise Problem("malformed Universal contract lock") from error
    require(isinstance(lock, dict) and lock.get("format") == 1
            and isinstance(lock.get("revision"), str) and re.fullmatch("[a-f0-9]{40}", lock["revision"])
            and lock.get("upstream") == "https://github.com/" +
            workspace.DEFAULTS["platform"], "unexpected contract origin")
    tree = git(ROOT, "rev-parse", "HEAD:contract")
    require(git(ROOT, "rev-parse", lock["revision"] + ":contract") == tree
            and git(root, "rev-parse", commit + ":vendor/contract") == tree,
            "Universal contract differs from committed Platform contract")
    expected = {path: digest(git_bytes(ROOT, "cat-file", "blob", "HEAD:" + path))
                for path in git(ROOT, "ls-tree", "-r", "--name-only", "HEAD", "--", "contract").splitlines()}
    require(lock.get("files") == expected, "contract lock differs from committed files")
    bundles.verify_home(root, commit, prefix="reference/mac/home/")
    bundles.verify_game_bundle(root, commit)
    print("Verified Universal", commit, "contract from", lock["revision"])


def integration():
    baseline.audit(SimpleNamespace(against=None, gallery=True))
    check_universal()
    with tempfile.TemporaryDirectory(dir=scratch()) as tmp:
        folder = Path(tmp)
        source = folder / "source"
        bundles.export(workspace.reference("mac"), source)
        inputs = {"mac": source}
        document = bundle.profile("official")
        first = bundle.plan(document, inputs)
        second = bundle.plan(document, inputs)
        bundle.stage(first, folder / "one")
        bundle.stage(second, folder / "two")
        require(first.content == second.content and first.files == second.files,
                "official bundle is not reproducible")
        print("Official bundle staged twice,", len(first.files), "files, SHA-256", digest(first.content))


def run(configured=False):
    local_checks()
    baseline.check_snapshot()
    bundles.home_files(read_json(bundles.HOME))
    require(parity.dashboard().encode() == parity.DASHBOARD.read_bytes(), "stale parity dashboard")
    rows = parity.validate_result(read_json(ROOT / "parity/example-result.json"))
    print("Validated example observations", rows)
    release.report()
    sys.stdout.flush()
    subprocess.run([sys.executable, "-B", "-E", "-s", "-m", "unittest", "discover", "-s", "tests"],
                   cwd=ROOT, timeout=180, check=True)
    if configured:
        integration()
    if shutil.which("node"):
        compat.check(configured)
        subprocess.run(["node", "--test", "contract/saves/v1/conformance.cjs"],
                       cwd=ROOT, timeout=300, check=True)
    else:
        print("Skipped synthetic JS. Use Node.js 22.12+ to run the diagnostic.")
    print("Configured integration passed." if configured else "Offline Platform checks passed.")
