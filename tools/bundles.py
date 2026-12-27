"""Bind the official symbolic root to a committed-only public export."""
from pathlib import Path
import re
import tempfile

from contract import bundle
from contract.safety import check_content, safe
from .baseline import MAC, blob
from .core import ROOT, digest, git, read_json, require, scratch
from .workspace import reference

# This reviewed script copies whole game and profile trees, then lists the
# production shop separately from a CHECKS-only shop. Never run it here.
BUILD_SHA256 = "922c6e03ff2e9a7920622899d4df13a6b041a666f07c68b4e3c4847396134787"
HOME = ROOT / "contract/home.json"
GALLERY = ["TeleOS-Shop.xml", "NOTICE"] + ["assets/" + name for name in (
    "rings.webp", "starlane.mp3", "teleos.png", "soccer-breaker.webp", "lantern-isles.webp",
    "comet-run.webp", "splitstone.webp", "sustain.webp", "sustain-piano.webp", "sustain-station.webp",
    "sustain-motel.webp", "sustain-lake.webp")]


def home_files(pin):
    """The host presentation is independent of cartridges and their library identities."""
    require(isinstance(pin, dict) and set(pin) == {"format", "default", "revision", "source", "files"}
            and type(pin["format"]) is int and pin["format"] == 1 and pin["default"] == "mac"
            and pin["source"] == MAC["url"] and pin["revision"] == MAC["revision"],
            "review the default Home selection against the Mac pin")
    names = {"LICENSE", "NOTICE", "Resources/Mark.png", "Resources/Twilight.png"}
    names.update("Resources/Audio/" + name + ".m4a"
                 for name in ("NightWindow", "back", "capture", "home", "launch", "move", "select"))
    files = pin["files"]
    require(isinstance(files, dict) and set(files) == names
            and all(isinstance(value, str) and re.fullmatch("[0-9a-f]{64}", value) for value in files.values()),
            "review Home artwork, audio and notices")
    return files


def verify_export(repo, revision, prefix, files, label):
    """Compare only committed regular files, including any unexpected additions."""
    expected = {prefix + name: value for name, value in files.items()}
    paths = [prefix] if prefix else sorted(expected)
    lines = git(repo, "ls-tree", "-r", revision, "--", *paths).splitlines()
    require(len(lines) == len(expected), f"incomplete or extended {label} export")
    for line in lines:
        mode, path = line.split("\t", 1)
        require(mode.startswith("100644 blob ") and path in expected, f"unexpected {label} file")
        data = blob(repo, path, revision)
        require(digest(data) == expected[path], f"{label} digest differs for " + path)
        check_content(data)
    print("Verified", len(expected), label, "files against the pinned Mac selection.")


def verify_home(repo, revision, *, prefix=""):
    verify_export(repo, revision, prefix, home_files(read_json(HOME)), "Home")


def verify_game_bundle(repo, revision):
    """Compare the frozen inputs before Universal applies its versioned save adapter."""
    profile = bundle.profile("official")
    files = {item["source"] + "/" + name: value for item in profile["resources"]
             for name, value in item["files"].items()}
    files.update({item["source"]: item["sha256"] for item in profile["notices"]})
    verify_export(repo, revision, "reference/mac/bundle/", files, "game bundle")


def production(repo):
    require(digest(blob(repo, "scripts/build.sh")) == BUILD_SHA256, "re-audit the Mac build selection")
    lines = git(repo, "ls-tree", "-r", MAC["revision"], "--", "Cartridges", "Controllers",
                "Shops/Game Gallery").splitlines()
    paths = set()
    for line in lines:
        mode, path = line.split("\t", 1)
        require(mode.startswith("100644 blob "), "expected regular production blobs")
        if path.startswith(("Cartridges/", "Controllers/")) or path.removeprefix("Shops/Game Gallery/") in GALLERY:
            paths.add(safe(path))
    reviewed = {item["source"] + "/" + path for item in read_json(bundle.OFFICIAL)["resources"]
                for path in item["files"]}
    require(len(paths) == 68 and paths == reviewed, "production source and profile selection differ")
    return paths


def export(repo, folder):
    paths = production(repo)
    verify_home(repo, MAC["revision"])
    for path in sorted(paths | {"LICENSE", "NOTICE"}):
        target = folder / path
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as stream:
            stream.write(blob(repo, path))
    print("Matched all", len(paths), "production files against the reviewed public build selection.")


def run(args):
    document = bundle.profile(args.profile)
    inputs = bundle.roots(args.root)
    require("mac" not in inputs, "mac is reserved for the pinned Git export")
    if not any(r["root"] == "mac" for r in document["resources"] + document["notices"]):
        return bundle.run(args, document, inputs, ROOT)
    repo = reference("mac")
    with tempfile.TemporaryDirectory(dir=scratch()) as temp:
        inputs["mac"] = Path(temp)
        export(repo, inputs["mac"])
        return bundle.run(args, document, inputs, ROOT)
