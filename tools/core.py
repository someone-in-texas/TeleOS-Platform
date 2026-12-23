"""Small, literal readers shared by the command-line tools."""
import hashlib
import json
import os
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]


class Problem(ValueError):
    """An actionable error suitable for a local operator."""


def require(condition, message):
    if not condition:
        raise Problem(message)


def unique(pairs):
    values = {}
    for key, value in pairs:
        require(key not in values, "duplicate JSON key")
        values[key] = value
    return values


def read_json(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique)
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        raise Problem("unreadable or malformed JSON") from error


def digest(data):
    return hashlib.sha256(data).hexdigest()


def git_environment(*, isolated=False):
    """Discard inherited repository and index selection, including in a hook."""
    env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
    env.update(GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0", GIT_NO_LAZY_FETCH="1",
               GIT_NO_REPLACE_OBJECTS="1")
    if isolated:
        env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
    return env


def git_bytes(root, *args, optional=False):
    result = subprocess.run(
        ["git", "--no-optional-locks", "-c", "core.fsmonitor=false",
         "-C", str(root), *args], env=git_environment(), stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=30)
    if result.returncode:
        if optional:
            return None
        raise Problem("Git could not read " + args[0])
    return result.stdout


def git(root, *args, **kwargs):
    result = git_bytes(root, *args, **kwargs)
    return result.decode("utf-8", errors="replace").strip() if result is not None else None


def scratch(root=ROOT):
    """Create test scratch only after rejecting existing linked ancestors."""
    base = root / ".local/tmp"
    for folder in (base.parent, base):
        require(not folder.is_symlink() and folder.resolve() == folder, "scratch path must be local")
        folder.mkdir(exist_ok=True)
        require(folder.is_dir() and not os.path.lexists(folder / ".git"), "unexpected scratch repository")
    return base


def exact_root(root):
    top = git(root, "rev-parse", "--show-toplevel", optional=True)
    return bool(top) and Path(top).samefile(root)


def inside(path, parent):
    return parent == path or parent in path.parents


PIN = read_json(ROOT / "reference/pin.json")
