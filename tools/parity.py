"""Inventory, source evidence, generated dashboard and portable observations."""
import datetime
from pathlib import Path
import re
from urllib.parse import quote

from .baseline import MAC, blob
from .core import PIN, ROOT, Problem, read_json, require

INVENTORY = ROOT / "parity/inventory.json"
DASHBOARD = ROOT / "parity/README.md"
TARGETS = ["mac", "windows-x64", "windows-arm64", "linux-x64", "linux-arm64",
           "macos-x64", "macos-arm64"]
STATES = {"inspected": "S", "untested": "–", "blocked": "B", "automated": "A",
          "manual": "M", "failed": "F"}
CLASSES = {"identical", "equivalent", "hardware", "decision"}


def text(value):
    return isinstance(value, str) and value.strip() and "\n" not in value


def items(data=None):
    data = data if data is not None else read_json(INVENTORY)
    require(data["format"] == 1 and data["revision"] == MAC["revision"] and data["targets"] == TARGETS,
            "inventory format, pin or targets differ")
    seen = set()
    for group in data["groups"]:
        require(text(group["name"]) and text(group["blocker"]) and group["items"], "incomplete group")
        for item in group["items"]:
            code = item["id"]
            require(re.fullmatch(r"[A-Z]+-[0-9]{2,3}", code) and code not in seen,
                    "duplicate or malformed ID " + code)
            seen.add(code)
            require(item["class"] in CLASSES and text(item["method"]) and text(item["acceptance"]),
                    "missing method or criterion in " + code)
            for key in ("evidence", "checks"):
                require(isinstance(item[key], list) and item[key], "missing " + key + " in " + code)
                for location in item[key]:
                    path = location.split("#")[0]
                    require(text(location) and not path.startswith("/") and "\\" not in path
                            and all(part not in (".", "..", "") for part in path.split("/")),
                            "invalid reference in " + code)
            require(set(item["status"]) == set(TARGETS) and set(item["status"].values()) <= STATES.keys(),
                    "bad target status in " + code)
            for target, status in item["status"].items():
                if status in ("manual", "automated", "failed"):
                    check_claim(item, target, status)
            yield item
    require(seen, "empty inventory")


def check_claim(item, target, state):
    path = item.get("results", {}).get(target, "")
    require(re.fullmatch(r"[a-z0-9-]+\.json", path), "observed status requires a result file")
    data = read_json(ROOT / "parity/results" / path)
    validate_result(data, {item["id"]}, single=False)
    require(data["target"] == target and data["execution"] == "native" and
            any(o["id"] == item["id"] and o["status"] == state for o in data["observations"]),
            "result must match native claim")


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


def validate_result(data, allowed=None, single=True):
    allowed = allowed if allowed is not None else {item["id"] for item in items()}
    keys = {"format", "baseline", "target", "revision", "os", "arch", "execution", "date", "observations"}
    require(isinstance(data, dict) and set(data) == keys and data["format"] == 1,
            "invalid result fields or format")
    require(data["baseline"] == MAC["revision"] and re.fullmatch("[a-f0-9]{40}", data["revision"]),
            "result baseline or tested revision mismatch")
    require(data["target"] in TARGETS and data["arch"] in ("arm64", "x64") and text(data["os"]),
            "unknown result platform")
    if data["target"] != "mac":
        require(data["target"].endswith("-" + data["arch"]), "result architecture mismatch")
    require(data["execution"] in ("native", "emulated", "browser", "static", "cross-build"),
            "unknown execution type")
    try:
        datetime.date.fromisoformat(data["date"])
    except (ValueError, TypeError) as error:
        raise Problem("invalid result date") from error
    seen = set()
    require(isinstance(data["observations"], list) and data["observations"], "empty observations")
    for obs in data["observations"]:
        require(set(obs) == {"id", "status", "method", "observed"} and
                text(obs["method"]) and text(obs["observed"]) and obs["status"] in STATES,
                "incomplete observation")
        require(obs["id"] not in seen and (obs["id"] in allowed or not single), "duplicate or unknown ID")
        seen.add(obs["id"])
        require(data["execution"] == "native" or obs["status"] not in ("manual", "automated"),
                "only native execution can confirm a target")
    return len(seen)


def link(loc):
    path, _, symbol = loc.partition("#")
    label = Path(path).name + (" · " + symbol if symbol else "")
    return "[" + label + "](" + MAC["url"] + "/blob/" + MAC["revision"] + "/" + quote(path) + ")"


def dashboard(data=None):
    data = data if data is not None else read_json(INVENTORY)
    rows = list(items(data))
    release = MAC["release"]
    lines = [
        "# TeleOS compatibility dashboard", "",
        f'**{len(rows)} requirements** against [Mac {MAC["version"]} build {MAC["build"]}]'
        f'({MAC["url"]}/tree/{MAC["revision"]}) at `{MAC["revision"]}`. '
        f'[Released {release["tag"]}]({MAC["url"]}/releases/tag/{release["tag"]}) at '
        f'`{release["revision"]}`.', "",
        "Generated from [inventory.json](inventory.json). See [gaps](../reference/gaps.md) and "
        "[evidence policy](../docs/parity.md). The source and check links describe the Mac reference. "
        "A linked check may still need to be ported or run.", "",
        "S = source inspection only · – = untested · B = blocked · A = automated native pass · "
        "M = manual native confirmation · F = failure. Mac is the official reference. "
        "The last two columns cover voluntary Universal development on macOS.", "",
        "| Target | Inspected | Untested | Blocked | Automated | Manual | Failed |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"
    ]
    for target in TARGETS:
        counts = [str(sum(r["status"][target] == state for r in rows)) for state in STATES]
        lines.append("| " + target + " | " + " | ".join(counts) + " |")
    for group in data["groups"]:
        lines += ["", "## " + group["name"], "", group["blocker"], "",
                  "| ID / class | Acceptance and test | Mac | Win x64 | Win ARM | Linux x64 | Linux ARM | Mac x64 dev | Mac ARM dev |",
                  "| --- | --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: |"]
        for row in group["items"]:
            cells = [STATES[row["status"][t]] for t in TARGETS]
            evidence = ", ".join(link(e) for e in row["evidence"])
            checks = ", ".join(link(e) for e in row["checks"])
            content = (row["acceptance"] + "<br>**Test** · " + row["method"] +
                       "<br>**Source** · " + evidence + "<br>**Checks** · " + checks)
            lines.append("| **" + row["id"] + "**<br>" + row["class"] + " | " +
                         content.replace("|", "&#124;") + " | " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def report(args):
    rendered = dashboard()
    if args.write:
        DASHBOARD.write_bytes(rendered.encode())
    else:
        require(DASHBOARD.read_bytes() == rendered.encode(),
                "stale dashboard, run python3 teleos.py parity --write and review the diff")
    rows = list(items())
    if args.id:
        row = next((r for r in rows if r["id"] == args.id), None)
        require(row is not None, "unknown requirement")
        print(row["id"], row["class"], "—", row["acceptance"])
        print("Test —", row["method"])
        for key in ("evidence", "checks"):
            print(key, *row[key], sep="\n  ")
        print(row["status"])
        return
    print(f'Mac {MAC["version"]} build {MAC["build"]} at {MAC["revision"]}')
    print("Published", MAC["release"]["tag"], MAC["release"]["revision"])
    print("Comet Run", PIN["cometRun"]["version"], "tree", PIN["cometRun"]["tree"])
    for target in TARGETS:
        counts = {k: sum(i["status"][target] == k for i in rows) for k in STATES}
        print(target, "·", ", ".join(str(v) + " " + k for k, v in counts.items() if v))
    print(len(rows), "requirements. See parity/README.md or use parity --id WEB-01.")
