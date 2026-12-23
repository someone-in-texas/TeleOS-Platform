"""Run only the reviewed fixture harness, independent of resource staging."""
import subprocess

from contract import manifests
from .baseline import blob
from .core import ROOT
from .workspace import reference


def check(use_reference=False):
    fixture = ROOT / "contract/fixtures"
    data = {p.relative_to(fixture).as_posix(): p.read_bytes() for p in fixture.rglob("*") if p.is_file()}
    manifests.validate("shop", data)
    command = ["node", "tests/compat.cjs"]
    source = b""
    if use_reference:
        source = blob(reference("mac"), "Resources/Bridge.js")
        command.append("--reference")
    subprocess.run(command, input=source, check=True, cwd=ROOT, timeout=12)
