"""Bind the official symbolic root to a committed-only public export."""
from pathlib import Path
import tempfile

from contract import bundle
from contract.safety import safe
from .baseline import MAC, blob
from .core import ROOT, digest, git, read_json, require
from .workspace import reference

# This reviewed script copies whole game and profile trees, then lists the
# production shop separately from a CHECKS-only shop. Never run it here.
BUILD_SHA256 = "922c6e03ff2e9a7920622899d4df13a6b041a666f07c68b4e3c4847396134787"
GALLERY = ["TeleOS-Shop.xml", "NOTICE"] + ["assets/" + name for name in (
    "rings.webp", "starlane.mp3", "teleos.png", "soccer-breaker.webp", "lantern-isles.webp",
    "comet-run.webp", "splitstone.webp", "sustain.webp", "sustain-piano.webp", "sustain-station.webp",
    "sustain-motel.webp", "sustain-lake.webp")]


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
    base = ROOT / ".local/tmp"
    require(base.resolve() == base, "temporary directory must be local")
    base.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=base) as temp:
        inputs["mac"] = Path(temp)
        export(repo, inputs["mac"])
        return bundle.run(args, document, inputs, ROOT)
