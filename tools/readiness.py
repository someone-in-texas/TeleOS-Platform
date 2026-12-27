"""Offline, independently reviewed release evidence. Never opens a network connection."""
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re

from contract.readiness.v1 import evidence as ev
from contract.safety import read_json, regular_file
from . import parity
from .core import PIN, ROOT, digest, require

REVIEW = ROOT / "release/review.json"
REVIEWS = ("comparisons", "clean-setup", "limitations", "preview-label", "distribution",
           "maintainer", "audit", "authorization")
STATES = ("passed", "failed", "blocked", "skipped", "stale", "untested", "excluded")
REQUIRED = {"P%02d" % i for i in range(1, 5)} | {"S%02d" % i for i in range(1, 19)} | {
    "WEB-09.device", "WEB-09.video", "WEB-09.shader", "PAD-18.device", "S12.exchange", "S12.loop",
    "CHECK-01", "SETUP-01", "SETUP-02", "SETUP-03", "SETUP-04"}
CAPABILITIES = {"home", "settings", "display", "four-seats", "web-games", "developer-logs",
                "play-stats", "screenshots", "discover", "updates", "installation", "saves", "save-data"}


def inventory_digest(rows):
    criteria = {r["id"]: [r["class"], r["acceptance"], r["method"]] for r in rows}
    return digest(json.dumps(criteria, sort_keys=True, separators=(",", ":")).encode())


def fixture_digest():
    tree = ROOT / "contract/saves/v1/fixtures"
    data = hashlib.sha256()
    for path in sorted(tree.rglob("*")):
        if path.is_file():
            data.update(path.relative_to(ROOT).as_posix().encode() + b"\0")
            data.update(hashlib.sha256(regular_file(path, unique_link=False)).digest())
    return data.hexdigest()


def validate_policy(policy, rows):
    ev.fields(policy, "format reference inventory fixtures checks")
    require(type(policy["format"]) is int and policy["format"] == 1
            and policy["reference"] == PIN["mac"]["revision"], "wrong readiness version or Mac reference")
    require(policy["inventory"] == inventory_digest(rows), "review changed inventory scope")
    require(policy["fixtures"] == fixture_digest(), "review changed save fixtures")
    checks = policy["checks"]
    require(isinstance(checks, dict) and REQUIRED | {r["id"] for r in rows} <= checks.keys(),
            "missing release classification")
    for key, row in checks.items():
        ev.fields(row, "tier targets method evidence reason")
        require(re.fullmatch(r"(?:[A-Z]+-[0-9]{2,3}|[PS][0-9]{2})(?:\.[a-z]+)?", key)
                and key.split(".")[0] in checks, "unattached check")
        require(type(row["tier"]) is int and row["tier"] in (1, 2, 3)
                and row["targets"] in ("mac", "windows", "universal", "all")
                and parity.text(row["method"]) and parity.text(row["reason"]) and row["evidence"],
                "incomplete classification for " + key)
        ev.choices(row["evidence"], ev.METHODS)
        devices = set(row["evidence"]) & {"device", "community"}
        require((row["tier"] == 3 and devices == set(row["evidence"])) or
                (row["tier"] != 3 and not devices), "separate hardware from software")
        require("community" not in devices or key in ev.VOLUNTEER.values(), "unscoped volunteer claim")
    for target in ("mac", *ev.PRIMARY):
        tiers = {x["tier"] for x in ev.scope(policy, target).values()}
        require(tiers == {1, 2, 3}, "empty suite on " + target)
    require(all(checks[key]["tier"] == 1 for key in REQUIRED if "." not in key)
            and all(checks[key]["tier"] == 1 for key in ("PAD-18", "WEB-09", "S12.exchange", "S12.loop")),
            "missing critical promises")


def policy_data():
    policy, fingerprint = ev.load_policy()
    validate_policy(policy, list(parity.items()))
    return policy, fingerprint


def results(path, expected=None, target=None):
    raw = regular_file(Path(path), 256 * 1024, unique_link=False)
    doc = ev.decode(raw, 256 * 1024)
    if doc.get("type") == "teleos.compatibility":
        require(expected is None and target is None, "a volunteer export cannot attest a commit")
        claims = ev.community(doc, len(raw))
        print("Valid volunteer report. No automatic credit.", doc["os"], doc["cpu"], doc["environment"])
        for group in ("automatic", "observed"):
            print(group, " ".join(k + "=" + v for k, v in doc[group].items()))
        print("Claims for individual review", ", ".join(sorted(claims)) or "none")
        return
    if expected is not None:
        require(ev.sha(expected) and doc.get("revision") == expected, "unexpected tested revision")
    if target is not None:
        require(doc.get("target") == target, "wrong target")
    if doc.get("format") == 1:
        print(parity.validate_result(doc), "valid observations (legacy)")
        return
    require(len(raw) <= 128 * 1024, "oversized release evidence")
    count = ev.validate(doc, *policy_data())
    print(count, "valid observations", doc["target"], doc["revision"], doc["execution"], digest(raw))
    for state in STATES[:-1]:
        ids = sorted(x["id"] for x in doc["observations"] if x["outcome"] == state)
        if ids:
            print(state, ", ".join(ids))
    print("Independent review required.")


def validate_review(review, policy, fingerprint):
    ev.fields(review, "format policy candidates decisions reports exceptions resolutions carry")
    require(type(review["format"]) is int and review["format"] == 1 and review["policy"] == fingerprint,
            "review the exact policy revision")
    ev.fields(review["candidates"], "mac universal")
    require(all(value is None or ev.sha(value) for value in review["candidates"].values()),
            "invalid product revisions")
    ev.fields(review["decisions"], " ".join(REVIEWS))
    require(all(x in ("approved", "pending", "rejected") for x in review["decisions"].values()),
            "invalid review state")
    for name in ("reports", "exceptions", "resolutions", "carry"):
        require(isinstance(review[name], list) and len(review[name]) <= 1024, "invalid " + name)
    for name, extra in (("exceptions", "kind fallback approved"), ("resolutions", "failure replacement"), ("carry", "from")):
        seen = set()
        for entry in review[name]:
            ev.fields(entry, "target id reason " + extra)
            target, key = entry["target"], entry["id"]
            require(target in ("mac", *ev.PRIMARY) and isinstance(key, str) and key in ev.scope(policy, target)
                    and parity.text(entry["reason"]) and 10 <= len(entry["reason"]) <= 240,
                    "review requires an applicable ID and a concise reason")
            unit = (target, key)
            tier = policy["checks"][key]["tier"]
            if name == "exceptions":
                require(tier != 1 and entry["kind"] in ("gap", "excluded") and entry["approved"] is True,
                        "no critical or unreviewed waivers")
                fallback = entry["fallback"]
                require((entry["kind"] == "gap" and fallback is None)
                        or (entry["kind"] == "excluded" and isinstance(fallback, str)
                            and fallback in ev.scope(policy, target) and policy["checks"][fallback]["tier"] == 1),
                        "an excluded feature needs an applicable critical fallback test")
            if name == "resolutions":
                require(ev.sha(entry["failure"], 64) and ev.sha(entry["replacement"], 64), "invalid resolution")
                unit += (entry["failure"],)
            if name == "carry":
                require(tier == 3 and ev.sha(entry["from"], 64), "only physical history can carry forward")
            require(unit not in seen, "duplicate review")
            seen.add(unit)


def reports(review, folder, policy, fingerprint):
    """The review list is append-only. Preserve negative observations even if no pass was accepted."""
    seen = set()
    for ref in review["reports"]:
        ev.fields(ref, "digest accepted")
        name = ref["digest"]
        require(ev.sha(name, 64) and name not in seen, "missing or duplicate evidence digest")
        seen.add(name)
        require(folder.resolve() == folder.absolute(), "linked evidence directory")
        raw = regular_file(folder / (name + ".json"), limit=128 * 1024, unique_link=False)
        require(digest(raw) == name, "evidence has changed")
        doc = ev.decode(raw)
        ev.validate(doc, policy, fingerprint, historical=True)
        passed = {obs["id"] for obs in doc["observations"] if obs["outcome"] == "passed"}
        ev.choices(ref["accepted"], passed)
        yield name, doc, set(ref["accepted"])


def candidate(review, target):
    return review["candidates"]["mac" if target == "mac" else "universal"]


def collect(review, folder, policy, fingerprint, native):
    history = defaultdict(list)
    indexed = {}
    accepted_passes = set()
    for name, doc, accepted in reports(review, folder, policy, fingerprint):
        target = doc["target"]
        current = doc["revision"] == candidate(review, target) and ev.identity(doc, policy, fingerprint)
        for obs in doc["observations"]:
            key = obs["id"]
            state = obs["outcome"]
            if state == "passed" and key not in accepted:
                state = "untested"
            if state == "passed":
                accepted_passes.add((name, target, key))
            if not current or (native and doc["execution"] != "native"):
                state = "stale"
            row = (name, state, obs, doc)
            previous = history[target, key]
            require(not previous or previous[-1][3]["date"] <= doc["date"],
                    "order reports by observation date for " + target + " " + key)
            history[target, key].append(row)
            indexed[name, target, key] = row
    resolved = set()
    for item in review["resolutions"]:
        target, key = item["target"], item["id"]
        bad = indexed.get((item["failure"], target, key))
        good = indexed.get((item["replacement"], target, key))
        rows = history[target, key]
        require(bad and good and bad[2]["outcome"] == "failed"
                and (good[0], target, key) in accepted_passes
                and good[3]["date"] >= bad[3]["date"] and rows.index(good) > rows.index(bad),
                "resolving a failure requires a later accepted pass")
        # A valid review stays readable after a candidate change and in stricter
        # modes. Only an eligible replacement can close the incident here.
        same_image = (bad[3]["source"] != "actions" or good[3]["source"] != "actions"
                      or bad[3]["image"] == good[3]["image"])
        if good[1] == "passed" and same_image:
            resolved.add((bad[0], target, key))
    for item in review["carry"]:
        target, key = item["target"], item["id"]
        old = indexed.get((item["from"], target, key))
        require(old and old[3]["execution"] == "native" and old[2]["method"] in ("device", "community")
                and old[2]["outcome"] == "passed" and old[3]["revision"] != candidate(review, target)
                and any(r["digest"] == old[0] and key in r["accepted"] for r in review["reports"]),
                "missing reviewed original physical observation")
    return history, resolved


def threshold(passed, total):
    return 0 < total and 0 <= passed <= total and 100 * passed >= 95 * total


def evaluate(record, mode, path=REVIEW):
    require(mode in ("preview", "stable", "coordinated"), "unknown readiness decision")
    policy, fingerprint = policy_data()
    review = read_json(Path(path))
    validate_review(review, policy, fingerprint)
    native = mode == "coordinated"
    history, resolved = collect(review, Path(path).parent / "evidence", policy, fingerprint, native)
    decisions = review["decisions"]
    exceptions = {(e["target"], e["id"]): e for e in review["exceptions"]}
    issues, results = [], {}
    for item in ("comparisons", "clean-setup", "limitations", *(
            ("preview-label",) if mode == "preview" else ("distribution", "maintainer"))):
        if decisions[item] != "approved":
            issues.append(item + " " + decisions[item])
    if mode != "preview":
        product = record["product"]
        if record["review"] != "approved":
            issues.append("compatibility review " + record["review"])
        if int(product["version"].split(".")[0]) < 3 or not CAPABILITIES <= set(product["capabilities"]) or \
                product["contracts"].get("saves") != 1:
            issues.append("select the shared 3.0 or later product, saves contract and capabilities")
        for name, host in record["implementations"].items():
            if (host["state"] == "development" or host["version"] != product["version"] or
                    host["revision"] != review["candidates"][name] or
                    any(host["contracts"].get(k) != v for k, v in product["contracts"].items()) or
                    set(host["capabilities"]) != set(product["capabilities"])):
                issues.append(name + " candidate, version or common promises differ")
    # Safety is global, including optional features and historical unresolved incidents.
    for (target, key), rows in history.items():
        for name, _, obs, _ in rows:
            if obs["risk"] != "none" and (name, target, key) not in resolved:
                issues.append(target + " " + key + " " + obs["risk"])
    for target in (*ev.PRIMARY, *(("mac",) if mode != "preview" else ())):
        if not candidate(review, target):
            issues.append(target + " select the tested revision")
        states = {1: {}, 2: {}, 3: {}}
        results[target] = states
        for key, row in ev.scope(policy, target).items():
            rows = history[target, key]
            observations = [state for name, state, _, _ in rows
                            if (name, target, key) not in resolved and state != "stale"]
            if "failed" in observations:
                state = "failed"
            elif observations:
                state = observations[-1]
            else:
                state = "stale" if rows else "untested"
            states[row["tier"]][key] = state
        for tier, data in states.items():
            for key, status in data.items():
                item = exceptions.get((target, key))
                if item and item["kind"] == "excluded":
                    if states[1][item["fallback"]] != "passed":
                        issues.append(target + " " + key + " verify the isolated fallback " + item["fallback"])
                    elif status != "failed":
                        data[key] = status = "excluded"
                if status == "passed":
                    continue
                if tier == 1 or native:
                    issues.append(f"{target} {key} {status}")
                elif tier == 2 and mode == "stable" and not item:
                    issues.append(f"{target} {key} review {status}")
            if tier == 2 and mode == "stable" and not threshold(list(data.values()).count("passed"), len(data)):
                issues.append(target + " Tier 2 below 95%")
    return {"mode": mode, "targets": results, "issues": issues, "review": review, "history": history}


def summary(states):
    counts = Counter(states.values())
    return ", ".join(f"{counts[k]} {k}" for k in STATES if counts[k]) + " / " + str(len(states))


def report(record, mode, path=REVIEW, strict_gaps=()):
    result = evaluate(record, mode, path)
    review = result["review"]
    print("Release policy", review["policy"], "mode", mode)
    for target, tiers in result["targets"].items():
        print(target, candidate(review, target) or "pending")
        for tier, data in tiers.items():
            print("  Tier", tier, summary(data))
            for state in STATES[1:]:
                keys = [key for key, value in data.items() if value == state]
                if keys:
                    print("   ", state, ", ".join(keys))
    # Shared prerequisites can also be listed by the compatibility review.
    issues = list(dict.fromkeys([*strict_gaps, *result["issues"]]))
    for issue in issues:
        print("  Open ·", issue)
    audit = review["decisions"]["audit"]
    print("Technical readiness", "blocked" if issues else "met")
    print("Publication audit", audit)
    print("Owner authorization", review["decisions"]["authorization"], "· no publication operation")
    require(not issues and audit == "approved", mode.title() + " release requirements are unmet.")
