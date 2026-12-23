"""Workspace validation and explicitly isolated, optional scratch folders."""
import json
import os
from pathlib import Path
import plistlib
import re
import subprocess
from xml.etree import ElementTree

from .core import (PIN, ROOT, Problem, exact_root, git, git_bytes, git_environment, inside,
                   read_json, require)

DEFAULTS = {k: "someone-in-texas/TeleOS-" + repo for k, repo in {
    "platform": "Platform", "mac": "for-Mac", "universal": "Universal",
    "website": "Website", "gallery": "Game-Gallery"}.items()}
OPERATIONS = {"mac": "source audit and official staging", "gallery": "upstream catalog comparison",
              "universal": "local host integration", "website": "optional site advice",
              "private": "optional local tracking only"}
WORK = ("platform", "universal", "web", "gallery")
IDENTITY = r"[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_.-]+"


def literal(value, base):
    require(isinstance(value, str) and value and not re.search(r"[\x00-\x1f]", value),
            "expected a nonempty literal path")
    require(not value.startswith("~") or value == "~" or value.startswith(("~/", "~\\")),
            "use ~/ for home expansion")
    return Path(os.path.abspath(base / Path(value).expanduser()))


def load(root=ROOT, config=None, *, include_site=False):
    file = Path(config) if config is not None else root / "workspace.local.json"
    data = {"format": 1}
    if config is not None or os.path.lexists(file):
        require(file.is_file() and not file.is_symlink(), "expected a regular workspace file")
        data = read_json(file)
    require(isinstance(data, dict) and set(data) <= {"format", "repositories", "workingCopies"}
            and type(data.get("format")) is int and data["format"] == 1,
            "expected workspace format 1 and known top-level keys")
    repos, drafts = data.get("repositories", {}), data.get("workingCopies", {})
    require(isinstance(repos, dict) and set(repos) <= set(OPERATIONS) | {"platform"},
            "unknown repository role")
    require(isinstance(drafts, dict) and set(drafts) <= set(WORK), "unknown working copy role")
    configured = {"platform": (root, DEFAULTS["platform"])}
    for role, spec in repos.items():
        if role == "website" and not include_site:
            continue
        require(isinstance(spec, dict) and "path" in spec and set(spec) <= {"path", "origin"},
                "each repository needs a path and optional owner/repository origin")
        origin = spec.get("origin", DEFAULTS.get(role))
        require(("origin" not in spec and role == "private") or
                (isinstance(origin, str) and re.fullmatch(IDENTITY, origin)
                                    and not origin.endswith(("/.", "/..", ".git"))),
                "origin must be an owner/repository pair without credentials")
        path = literal(spec["path"], root)
        require(role != "platform" or path == root, "Platform must be this checkout")
        configured[role] = path, origin
    return configured, {k: literal(v, root) for k, v in drafts.items() if include_site or k != "web"}


def identity(url):
    match = re.fullmatch(r"(?:https://github\.com/|git@github\.com:|ssh://git@github\.com/)("
                         + IDENTITY + r")/?", url, re.I)
    return match[1].removesuffix(".git").lower() if match else None


def origin_matches(path, expected):
    for flag in ([], ["--push"]):
        url = git(path, "remote", "get-url", *flag, "--all", "origin", optional=True)
        if not url or identity(url) != expected.lower():
            return False
    return True


def ignored(root, path):
    rel = str(path.relative_to(root))
    return (not git(root, "ls-files", "--", rel)
            and git(root, "check-ignore", "--", rel, optional=True) is not None)


def parent_repo(path):
    if path.parent == path:
        return None
    parent = git(path.parent, "rev-parse", "--show-toplevel", optional=True)
    return Path(parent).resolve() if parent else None


def problems(root, repos, drafts):
    paths = {role: spec[0] for role, spec in repos.items()}
    paths.update({"work/" + k: v for k, v in drafts.items()})
    found = {}
    for role, path in paths.items():
        reasons = []
        resolved = path.resolve()
        if resolved != path:
            reasons.append("aliased or symlinked path")
        allowed = ((role in ("mac", "gallery") and inside(path, root / ".local/refs"))
                   or (role.startswith("work/") and inside(path, root / ".local/work")))
        for other, value in paths.items():
            if role == other:
                continue
            if resolved == value.resolve() or (path.exists() and value.exists() and path.samefile(value)):
                reasons.append("duplicate of " + other)
            elif inside(resolved, value.resolve()) and not (other == "platform" and allowed):
                reasons.append("nested in " + other)
        if path.is_dir():
            parent = parent_repo(path)
            if parent and not (allowed and parent == root):
                reasons.append("unexpected enclosing Git repository")
            if allowed and path != root and exact_root(root) and not ignored(root, path):
                reasons.append("local storage must be ignored and untracked")
        if reasons:
            found[role] = reasons
    return found


def version(path, role):
    try:
        if role == "mac":
            info = plistlib.loads(git_bytes(path, "show", "HEAD:Resources/Info.plist"))
            return "v{} build {}".format(info["CFBundleShortVersionString"], info["CFBundleVersion"])
        if role == "universal":
            return "development " + json.loads(git_bytes(path, "show", "HEAD:package.json"))["version"]
        if role == "website":
            text = git(path, "show", "HEAD:src/catalog.mjs")
            return "guides " + re.search(r'''\bversion\s*=\s*['"](\d+\.\d+\.\d+)''', text)[1]
        if role == "gallery":
            text = git_bytes(path, "show", "HEAD:TeleOS-Shop.xml")
            if b"<!" not in text and len(text) < 1024 * 1024:
                return "catalog " + ElementTree.fromstring(text).findtext("version")
    except (KeyError, TypeError, ValueError, AttributeError, ElementTree.ParseError, plistlib.InvalidFileException):
        return "version unavailable"
    return ""


def inspect(path, role, origin, share):
    if not path.is_dir():
        return "missing directory", False
    if not exact_root(path):
        return "expected an independent Git root", False
    head = git(path, "rev-parse", "--verify", "HEAD", optional=True)
    branch = git(path, "symbolic-ref", "--short", "-q", "HEAD", optional=True) or "detached"
    dirty = git_bytes(path, "status", "--porcelain=v1", "--ignore-submodules=all")
    official = role in DEFAULTS and origin and origin.lower() == DEFAULTS[role].lower()
    details = ["dirty" if dirty else "clean"]
    if not share:
        details[:0] = [branch, head or "unborn"]
    if role == "platform" and not git(path, "remote"):
        details.append("standalone, no remote")
    elif not origin:
        details.append("origin unverified")
    elif not origin_matches(path, origin):
        return " / ".join(details + ["wrong origin (fetch or push)"]), False
    else:
        details.append("official origin" if official else "configured origin")
    if role in ("mac", "gallery"):
        revision = PIN[role]["revision"]
        if not git(path, "rev-parse", "--verify", revision + "^{commit}", optional=True):
            return " / ".join(details + ["missing pinned revision"]), False
        details.append("at pin" if head == revision else "pin available, HEAD differs")
    if head and not share:
        details.append(version(path, role))
    return " / ".join(filter(None, details)), True


def doctor(root=ROOT, config=None, share=False):
    repos, drafts = load(root, config)
    invalid = problems(root, repos, drafts)
    ok = True
    print("Public Mac target", PIN["mac"]["version"], "build", PIN["mac"]["build"], PIN["mac"]["revision"])
    for role in ("platform", *OPERATIONS):
        if role == "website":
            try:
                inspect_site(root, config, share)
            except (OSError, RuntimeError, ValueError, subprocess.SubprocessError):
                print("website unavailable or malformed (advisory)")
            continue
        if role not in repos:
            print(role, "omitted —", OPERATIONS[role])
            continue
        if share and role == "private":
            print("private omitted from shared report")
            continue
        path, origin = repos[role]
        if role in invalid:
            report, success = ", ".join(invalid[role]), False
        else:
            report, success = inspect(path, role, origin, share)
        advisory = role == "private"
        print(role, report + (" (advisory)" if advisory else ""))
        ok &= success or advisory
    for role, path in drafts.items():
        name = "work/" + role
        if name in invalid:
            print(name, ", ".join(invalid[name]))
            ok = False
        elif not path.is_dir():
            print(name, "optional scratch space absent")
        elif (path / ".git").exists():
            report, success = inspect(path, name, DEFAULTS.get("website" if role == "web" else role), share)
            print(name, report, "(draft only)")
        else:
            print(name, "local scratch directory")
    return ok


def inspect_site(root, config, share):
    """Diagnose the optional site without letting it invalidate console roots."""
    repos, drafts = load(root, config, include_site=True)
    invalid = problems(root, repos, drafts)
    if "website" in invalid:
        print("website", ", ".join(invalid["website"]), "(advisory)")
    elif "website" in repos:
        path, origin = repos["website"]
        print("website", inspect(path, "website", origin, share)[0], "(advisory)")
    else:
        print("website omitted —", OPERATIONS["website"])
    if "web" in drafts:
        path = drafts["web"]
        if "work/web" in invalid:
            detail = ", ".join(invalid["work/web"])
        elif (path / ".git").exists():
            detail = inspect(path, "work/web", DEFAULTS["website"], share)[0]
        else:
            detail = "local scratch directory" if path.is_dir() else "optional scratch space absent"
        print("work/web", detail, "(advisory)")


def reference(role, root=ROOT, config=None):
    """A personal checkout, a draft or an unexpected origin cannot be used here."""
    repos, drafts = load(root, config)
    require(role in ("mac", "gallery") and role in repos, "configure a public reference first")
    path, expected = repos[role]
    require(role not in problems(root, repos, drafts) and path.is_dir() and exact_root(path),
            "reference must be a separate, unaliased Git root")
    require(expected and expected.lower() == DEFAULTS[role].lower() and origin_matches(path, expected),
            "official reference requires the matching public origin")
    require(git(path, "rev-parse", "--verify", PIN[role]["revision"] + "^{commit}") == PIN[role]["revision"],
            "public revision missing")
    return path


def prepare(root=ROOT, gallery=False):
    """Only create the four fixed ignored paths. External work areas stay read-only."""
    require(exact_root(root), "run work only in a Platform Git root")
    base = root / ".local/work"
    paths = [base / k for k in WORK]
    for path in paths:
        require(path.resolve() == path and ignored(root, path), "work paths must be real, ignored and untracked")
        require(not os.path.lexists(path) or path.is_dir(), "existing non-directory in work area")
    for parent in [root / ".local", base]:
        require(not os.path.lexists(parent / ".git"), "unexpected nested repository in work area")
    dest = paths[-1]
    if gallery and dest.exists():
        require((dest / ".git").is_dir() and not (dest / ".git").is_symlink()
                and exact_root(dest) and origin_matches(dest, DEFAULTS["gallery"]),
                "preserved existing gallery draft, expected the official Git root")
    for path in paths:
        if path == dest:
            if gallery and not path.exists():
                subprocess.run(["git", "clone", "--no-recurse-submodules", "--",
                                PIN["gallery"]["url"] + ".git", str(path)], check=True,
                               env=git_environment(isolated=True), cwd=base, stdin=subprocess.DEVNULL,
                               timeout=180)
                require(exact_root(path) and origin_matches(path, DEFAULTS["gallery"]),
                        "verify the new Gallery origin")
            continue
        path.mkdir(parents=True, exist_ok=True)
    print("Ignored local work folders ready. Back them up separately. Gallery clone is opt-in.")
