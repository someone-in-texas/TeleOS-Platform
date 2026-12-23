"""Run only the reviewed fixture harness, independent of resource staging."""
import subprocess

from contract import bundle, manifests
from contract.safety import regular_file
from .baseline import blob
from .core import ROOT
from .workspace import reference


def check(use_reference=False):
    fixture = ROOT / "contract/fixtures"
    document = bundle.profile("fork")
    plan = bundle.plan(document, bundle.roots([]))
    data = {"TeleOS-Shop.xml": regular_file(bundle.selected(fixture, "TeleOS-Shop.xml"))}
    for item in document["resources"]:
        for name in item["files"]:
            data[item["source"] + "/" + name] = plan.files[item["destination"] + "/" + name]
    manifests.validate("shop", data)
    command = ["node", "tests/compat.cjs"]
    source = b""
    if use_reference:
        source = blob(reference("mac"), "Resources/Bridge.js")
        command.append("--reference")
    subprocess.run(command, input=source, check=True, cwd=ROOT, timeout=12)
