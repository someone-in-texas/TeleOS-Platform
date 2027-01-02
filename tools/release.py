"""Offline coordination record. No updater, website or publication operations."""
from datetime import datetime
from pathlib import Path
from contract import schema
from . import parity
from .core import PIN, ROOT, read_json, require

DEFAULT = ROOT / "release/coordination.json"
SCHEMA = ROOT / "release/model.schema.json"
MAC = PIN["mac"]
CONTRACTS = {"cartridge", "controller", "shop", "bridge"}
HOSTS = {"mac": ["mac"], "universal": parity.TARGETS[1:]}
IDENTITY = ("version", "revision", "build")


def support(target):
    if target == "mac":
        return "official"
    return "development" if target.startswith("macos-") else "primary"


def number(version):
    return tuple(map(int, version.split(".")))


def published(record):
    for name, entry in record["published"].items():
        version, tag = entry["version"], entry["tag"].removeprefix("v")
        require(version != "0.0.0" and tag in (version, version + "-build." + str(entry["build"])),
                "published tag must identify a real version and match its build")
        try:
            datetime.strptime(entry["published"], "%Y-%m-%dT%H:%M:%SZ")
        except ValueError:
            require(False, "invalid publication time")
        if name == "mac":
            pin = MAC["release"]
            if entry["tag"] == pin["tag"] or entry["revision"] == pin["revision"]:
                require(all(entry[k] == v for k, v in pin.items()), "published Mac tag or revision changed")
                if MAC["revision"] == pin["revision"]:
                    require(all(entry[k] == MAC[k] for k in IDENTITY), "published Mac build differs from pin")
            else:
                require(number(version) >= number(pin["tag"].removeprefix("v")),
                        "older Mac release than the recorded public release")
                if MAC["revision"] == pin["revision"]:
                    require(entry["build"] > MAC["build"], "Mac rebuild must advance its build")


def assess(record):
    """Return outstanding promotion work. Invalid records always fail validation."""
    schema.validate(read_json(SCHEMA), record)
    require(record["baseline"] == MAC["revision"], "coordination baseline differs from the reviewed pin")
    product = record["product"]
    require(CONTRACTS <= product["contracts"].keys(), "incomplete common contract")
    published(record)
    evidence = {}
    rows = list(parity.items(evidence=evidence))
    gaps, coverage = [], {}
    if record["review"] != "approved":
        gaps.append("compatibility review " + record["review"])
    if product["version"] == "0.0.0":
        gaps.append("select a public product version")
    for name, targets in HOSTS.items():
        host = record["implementations"][name]
        require(set(host["targets"]) == set(targets), name + " target set differs from the inventory")
        previous = record["published"].get(name)
        same = previous and all(previous[k] == host[k] for k in IDENTITY)
        if host["state"] == "published":
            require(same, name + " lacks a matching published record")
        elif previous:
            require(host["build"] > previous["build"] and number(host["version"]) >= number(previous["version"]),
                    name + " revision must advance its build without a version rollback")
        if name == "mac" and any(host[k] != MAC[k] for k in IDENTITY):
            gaps.append("review and pin the candidate Mac reference")
        if host["state"] == "development":
            gaps.append(name + " is in development")
        if host["version"] != product["version"]:
            gaps.append(name + " product version differs")
        if set(host["capabilities"]) != set(product["capabilities"]):
            gaps.append(name + " common capabilities differ")
        if any(host["contracts"].get(k) != v for k, v in product["contracts"].items()):
            gaps.append(name + " common contracts differ")
        for target in targets:
            status = host["targets"][target]
            require(status["support"] == support(target), "support tier mismatch on " + target)
            count = sum(evidence.get((target, row["id"])) == host["revision"] for row in rows)
            coverage[target] = (count, len(rows))
            if status["evidence"] == "native":
                require(count == len(rows), target + " lacks complete native evidence at the stated revision")
            elif support(target) != "development":
                gaps.append(target + " needs reviewed native results")
    return gaps, coverage


def report(path=DEFAULT, coordinated=False, *, mode=None, review=None):
    from . import readiness
    record = read_json(path)
    gaps, coverage = assess(record)
    product = record["product"]
    review = review or readiness.REVIEW
    if mode in ("preview", "stable"):
        return readiness.report(record, mode, review)
    print("Compatibility target", product["version"], "at", record["baseline"])
    print("Contracts", ", ".join(k + " " + str(v) for k, v in product["contracts"].items()))
    print("Capabilities", ", ".join(product["capabilities"]))
    for name, host in record["implementations"].items():
        released = record["published"].get(name)
        if released:
            print(name, "published", released["tag"], "build", released["build"], released["revision"],
                  released.get("channel", "stable"))
        else:
            print(name, "has no recorded release")
        if host["state"] != "published":
            print(name, host["state"], host["version"], "build", host["build"], host["revision"])
        for target, status in host["targets"].items():
            print(" ", target, status["support"], status["evidence"], "%d/%d native" % coverage[target])
    if coordinated and (number(product["version"]) >= (3, 0, 0) or gaps and Path(path) == DEFAULT):
        return readiness.report(record, "coordinated", review, gaps)
    for gap in gaps:
        print("  Open ·", gap)
    if not coordinated:
        candidate = readiness.evaluate(record, "stable", review)
        for target, tiers in candidate["targets"].items():
            print(target, "reviewed candidate", " · ".join(
                "T%d %s" % (tier, readiness.summary(data)) for tier, data in tiers.items()))
    require(not coordinated or not gaps, "Coordinated release requirements are unmet.")
    print("Valid coordination record." if gaps else "Compatibility requirements met. Publication is separate.")
