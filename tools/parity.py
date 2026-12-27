"""Inventory, source evidence, generated dashboard and portable observations."""
import datetime
import os
from pathlib import Path
import re
import tempfile
from urllib.parse import quote

from contract.safety import read_json as read_regular_json, real_directory, regular_file
from .baseline import MAC, blob
from .core import PIN, ROOT, Problem, read_json, require

INVENTORY = ROOT / "parity/inventory.json"
DASHBOARD = ROOT / "parity/README.md"
RESULTS = ROOT / "parity/results"
TARGETS = ["mac", "windows-x64", "windows-arm64", "linux-x64", "linux-arm64",
           "macos-x64", "macos-arm64"]
STATES = {"inspected": "S", "untested": "–", "blocked": "B", "virtualized": "V", "emulated": "E",
          "partial": "P", "automated": "A", "manual": "M", "failed": "F"}
CONFIRMED = {"manual", "automated"}
MEASURED = CONFIRMED | {"partial"}
NATIVE_CLAIMS = MEASURED | {"failed"}
GUEST_MODES = {"virtualized", "emulated"}
RECORDED = NATIVE_CLAIMS | GUEST_MODES
CLASSES = {"identical", "equivalent", "hardware", "decision"}


def text(value):
    return isinstance(value, str) and bool(value.strip()) and not re.search(r"[\x00-\x1f\x7f]", value)


def items(data=None, *, evidence=None):
    data = data if data is not None else read_json(INVENTORY)
    require(isinstance(data, dict) and type(data.get("format")) is int and data["format"] == 1
            and data.get("revision") == MAC["revision"] and data.get("targets") == TARGETS
            and isinstance(data.get("groups"), list), "inventory format, pin or targets differ")
    seen, rows = set(), []
    for group in data["groups"]:
        require(isinstance(group, dict) and text(group.get("name")) and text(group.get("blocker"))
                and isinstance(group.get("items"), list) and group["items"], "incomplete group")
        for item in group["items"]:
            require(isinstance(item, dict) and text(item.get("id")), "missing requirement ID")
            code = item["id"]
            require(re.fullmatch(r"[A-Z]+-[0-9]{2,3}", code) and code not in seen,
                    "duplicate or malformed requirement ID")
            seen.add(code)
            require(text(item.get("class")) and item["class"] in CLASSES and text(item.get("method"))
                    and text(item.get("acceptance")), "missing method or criterion in " + code)
            for key in ("evidence", "checks"):
                require(isinstance(item.get(key), list) and item[key], "missing " + key + " in " + code)
                for location in item[key]:
                    require(text(location), "invalid reference in " + code)
                    path = location.split("#")[0]
                    require(not path.startswith("/") and "\\" not in path
                            and all(part not in (".", "..", "") for part in path.split("/")),
                            "invalid reference in " + code)
            require(isinstance(item.get("status"), dict) and set(item["status"]) == set(TARGETS)
                    and all(text(s) and s in STATES for s in item["status"].values()),
                    "bad target status in " + code)
            results = item.get("results", {})
            require(isinstance(results, dict) and set(results) <= set(TARGETS), "invalid result targets")
            rows.append(item)
    require(seen, "empty inventory")
    reports = {}
    for item in rows:
        for target, state in item["status"].items():
            if state in RECORDED or target in item.get("results", {}):
                revision = check_claim(item, target, state, seen, reports)
                if evidence is not None and state in CONFIRMED:
                    evidence[target, item["id"]] = revision
        yield item


def evidence_file(name, allowed, reports):
    require(text(name) and re.fullmatch(r"[a-z0-9-]+\.json", name),
            "observed status requires a result file")
    if name not in reports:
        require(RESULTS.resolve() == RESULTS, "use an unlinked results directory")
        data = read_regular_json(RESULTS / name)
        validate_result(data, allowed)
        reports[name] = data
    return reports[name]


def check_claim(item, target, state, allowed, reports):
    data = evidence_file(item.get("results", {}).get(target), allowed, reports)
    require(data["target"] == target and
            (state not in NATIVE_CLAIMS or data["execution"] == "native") and
            any(o["id"] == item["id"] and o["status"] == state for o in data["observations"]),
            "result must match the claim")
    return data["revision"]


def check_evidence(repo):
    files = {}
    for item in items():
        for location in item["evidence"] + item["checks"]:
            path, _, token = location.partition("#")
            if path not in files:
                files[path] = blob(repo, path)
            require(files[path] and token.encode() in files[path],
                    "missing source or symbol " + item["id"] + " " + location)
    print("Verified", len(files), "committed source and check paths, including named symbols.")


def validate_result(data, allowed=None):
    allowed = allowed if allowed is not None else {item["id"] for item in items()}
    keys = {"format", "baseline", "target", "revision", "os", "arch", "execution", "date", "observations"}
    require(isinstance(data, dict) and set(data) == keys and type(data["format"]) is int and data["format"] == 1,
            "invalid result fields or format")
    require(data["baseline"] == MAC["revision"] and text(data["revision"])
            and re.fullmatch("[a-f0-9]{40}", data["revision"]) and data["revision"] != "0" * 40,
            "result baseline or tested revision mismatch")
    require(data["target"] in TARGETS and data["arch"] in ("arm64", "x64") and text(data["os"]),
            "unknown result platform")
    if data["target"] == "mac":
        require(data["revision"] == MAC["revision"], "the reference must use the reviewed Mac revision")
    else:
        require(data["target"].endswith("-" + data["arch"]), "result architecture mismatch")
    if data["execution"] in ("native", "virtualized", "emulated"):
        family = "macos" if data["target"] == "mac" else data["target"].split("-")[0]
        require(data["os"].lower().split()[0] == family, "record the actual OS family and version")
        require(len(data["os"].split()) >= 2, "missing OS version")
    require(data["execution"] in ("native", "virtualized", "emulated", "browser", "static", "cross-build"),
            "unknown execution type")
    try:
        require(datetime.date.fromisoformat(data["date"]).isoformat() == data["date"], "use YYYY-MM-DD")
    except (ValueError, TypeError) as error:
        raise Problem("invalid result date") from error
    seen = set()
    require(isinstance(data["observations"], list) and data["observations"], "empty observations")
    for obs in data["observations"]:
        require(isinstance(obs, dict) and set(obs) == {"id", "status", "method", "observed"} and
                text(obs["id"]) and text(obs["method"]) and text(obs["observed"]) and
                text(obs["status"]) and obs["status"] in STATES,
                "incomplete observation")
        require(obs["id"] not in seen and obs["id"] in allowed, "duplicate or unknown ID")
        seen.add(obs["id"])
        require(obs["status"] not in GUEST_MODES or data["execution"] == obs["status"],
                "guest evidence requires a matching execution mode")
        require(data["execution"] == "native" or obs["status"] not in MEASURED,
                "partial and confirmed observations require native execution")
    return len(seen)


def link(loc):
    path, _, symbol = loc.partition("#")
    label = Path(path).name + (" · " + symbol if symbol else "")
    return "[" + label + "](" + MAC["url"] + "/blob/" + MAC["revision"] + "/" + quote(path) + ")"


def evidence_row(digest, doc, accepted, current):
    # Only format validated fields. Keep the OS image and negative outcomes
    # visible even after another report supersedes the tested revision.
    scope = "current" if current else "earlier"
    issues = [row["id"] + " " + row["outcome"] for row in doc["observations"]
              if row["outcome"] != "passed"]
    method = doc["execution"] + " · " + doc["image"]
    count = len(doc["observations"])
    return (f'| {doc["target"]} | {doc["date"]} | {method} | '
            f'[{doc["revision"][:12]}](../release/evidence/{digest}.json) · {scope} | '
            f'{len(accepted)} / {count} | {", ".join(issues) or "—"} |')


def candidate_section(rows):
    from . import readiness, release
    # Partial historical inventories can be viewed on their own. Never compute
    # release coverage against a reduced or changed denominator.
    if readiness.inventory_digest(rows) != readiness.ev.load_policy()[0]["inventory"]:
        return ["Candidate totals unavailable for this inventory. Review the policy scope.", ""]
    result = readiness.evaluate(read_json(release.DEFAULT), "stable")
    review = result["review"]
    lines = [
        "## Candidate evidence", "",
        "Each cell uses the [reviewed evidence](../release/review.json) for one revision and the "
        "[release policy](../contract/readiness/v1/policy.json). A pass in a same-CPU virtual machine "
        "can verify software. Only physical checks can verify hardware. "
        "See the [release modes](../release/README.md) for the decision rules.", "",
        "| Target | Tier 1 · critical | Tier 2 · expected | Tier 3 · devices |",
        "| --- | --- | --- | --- |"
    ]
    for target, tiers in result["targets"].items():
        lines.append("| " + target + " | " + " | ".join(readiness.summary(x) for x in tiers.values()) + " |")
    lines += ["", " · ".join(name.title() + " " + (sha or "pending")
                             for name, sha in review["candidates"].items()),
              "", "Run **python3 teleos.py release --preview** or **--stable** for blockers by ID. "
              "The Mac row refers to the official app. Universal on macOS is development coverage.", ""]
    if review["reports"]:
        policy, fingerprint = readiness.ev.load_policy()
        lines += ["| Target | Date | Execution and image | Evidence by revision | Accepted / observed | Other outcomes |",
                  "| --- | --- | --- | --- | ---: | --- |"]
        for name, doc, accepted in readiness.reports(review, readiness.REVIEW.parent / "evidence",
                                                    policy, fingerprint):
            current = (doc["revision"] == readiness.candidate(review, doc["target"])
                       and readiness.ev.identity(doc, policy, fingerprint))
            lines.append(evidence_row(name, doc, accepted, current))
        lines += ["", "Open a revision to inspect the full report. Each row represents one attempt. "
                  "Earlier attempts and unaccepted observations give no credit. "
                  "Only the current scope counts in the totals above.", ""]
    return lines


def dashboard(data=None):
    data = data if data is not None else read_json(INVENTORY)
    rows = list(items(data))
    release = MAC["release"]
    lines = [
        "# TeleOS compatibility dashboard", "",
        *candidate_section(rows),
        "## Historical Mac comparison", "",
        f'**{len(rows)} requirements** against [Mac {MAC["version"]} build {MAC["build"]}]'
        f'({MAC["url"]}/tree/{MAC["revision"]}) at `{MAC["revision"]}`. '
        f'[Released {release["tag"]}]({MAC["url"]}/releases/tag/{release["tag"]}) at '
        f'`{release["revision"]}`.', "",
        "Generated from [inventory.json](inventory.json). See [gaps](../reference/gaps.md) and "
        "[evidence policy](../docs/parity.md). The source and check links describe the Mac reference. "
        "A linked check may still need to be ported or run.", "",
        "S = source inspection only · – = untested · B = blocked · V = same-CPU virtual machine · "
        "E = CPU emulation · "
        "P = partial native evidence · "
        "A = automated native pass · M = manual native confirmation · F = failure. "
        "These legacy V, E and P cells never earn pass credit. Linked cells open observations. "
        "Mac is the official reference. "
        "The last two columns cover voluntary Universal development on macOS.", "",
        "| Target | " + " | ".join(s.title() for s in STATES) + " |",
        "| --- |" + " ---: |" * len(STATES)
    ]
    for target in TARGETS:
        counts = [str(sum(r["status"][target] == state for r in rows)) for state in STATES]
        lines.append("| " + target + " | " + " | ".join(counts) + " |")
    for group in data["groups"]:
        lines += ["", "## " + group["name"], "", group["blocker"], "",
                  "| ID / class | Acceptance and test | Mac | Win x64 | Win ARM | Linux x64 | Linux ARM | Mac x64 dev | Mac ARM dev |",
                  "| --- | --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: |"]
        for row in group["items"]:
            cells = []
            for target in TARGETS:
                value = STATES[row["status"][target]]
                name = row.get("results", {}).get(target)
                cells.append(f"[{value}](results/{name})" if name else value)
            evidence = ", ".join(link(e) for e in row["evidence"])
            checks = ", ".join(link(e) for e in row["checks"])
            content = (row["acceptance"] + "<br>**Test** · " + row["method"] +
                       "<br>**Source** · " + evidence + "<br>**Checks** · " + checks)
            lines.append("| **" + row["id"] + "**<br>" + row["class"] + " | " +
                         content.replace("|", "&#124;") + " | " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def write_dashboard(destination, content):
    real_directory(destination.parent)
    if os.path.lexists(destination):
        regular_file(destination)
    handle = tempfile.NamedTemporaryFile(dir=destination.parent, prefix=".dashboard-", delete=False)
    path = Path(handle.name)
    try:
        with handle:
            handle.write(content)
        path.chmod(0o644)
        path.replace(destination)
    finally:
        path.unlink(missing_ok=True)


def report(args):
    rendered = dashboard()
    if args.write:
        write_dashboard(DASHBOARD, rendered.encode())
    else:
        require(DASHBOARD.read_bytes() == rendered.encode(),
                "stale dashboard, run python3 teleos.py parity --write and review the diff")
    rows = list(items())
    if args.id:
        from . import readiness
        checks = readiness.ev.load_policy()[0]["checks"]
        require(args.id in checks, "unknown requirement")
        for code, rule in checks.items():
            if code == args.id or code.startswith(args.id + "."):
                print(code, "Tier", rule["tier"], rule["targets"], "/".join(rule["evidence"]))
                print(rule["method"], "·", rule["reason"])
        row = next((r for r in rows if r["id"] == args.id), None)
        if row is None:
            return
        print("Historical Mac comparison")
        print(row["id"], row["class"], "—", row["acceptance"])
        print("Test —", row["method"])
        for key in ("evidence", "checks"):
            print(key, *row[key], sep="\n  ")
        print(row["status"])
        reports = {}
        for target, name in row.get("results", {}).items():
            data = evidence_file(name, {r["id"] for r in rows}, reports)
            observation = next(o for o in data["observations"] if o["id"] == row["id"])
            print(target, data["date"], data["execution"], data["os"], data["arch"], data["revision"])
            print("Method —", observation["method"])
            print("Observed —", observation["observed"])
        return
    print(f'Mac {MAC["version"]} build {MAC["build"]} at {MAC["revision"]}')
    print("Published", MAC["release"]["tag"], MAC["release"]["revision"])
    print("Comet Run", PIN["cometRun"]["version"], "tree", PIN["cometRun"]["tree"])
    for target in TARGETS:
        counts = {k: sum(i["status"][target] == k for i in rows) for k in STATES}
        print(target, "·", ", ".join(str(v) + " " + k for k, v in counts.items() if v))
    print(len(rows), "requirements. See parity/README.md or use parity --id WEB-01.")
