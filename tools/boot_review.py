"""Offline Boot test planning. Never verify a package, grant evidence or select an update."""
from base64 import b64decode, b64encode
from collections import Counter
import json
from pathlib import Path
import re
import subprocess

from contract.readiness.v1 import retest
from .core import Problem, digest, exact_root, git, git_bytes, read_json, require, unique
from .workspace import DEFAULTS, origin_matches

# Reviewed image/session/console_release.py from Boot builds 6 and 7.
# A change to the actual base reader needs a new review of these rules.
READER = "de0ed89d4910f99d5666a7bf414f5853180ab538ff12cb53ee4306ad4d6d8161"
LOGIC = re.compile(r"src/console/(?:[a-z0-9_-]+/)*[a-zA-Z0-9_-]+\.(?:c?js|css|html)")
VARIANTS = ("keyboard", "devices")
# The protected paths in Boot tools/inputs.py are compared by tree identity.
PROTECTED = ("contract.lock.json", "vendor", "native", "Settings", "reference", "src/saves",
             "src/runtime", "src/console/storage.cjs", "src/updates", "src/packages")
IMAGE = {"system", "runtime", "helper", "reader", "trust"}
HOLD = {"network", "permission", "toolchain", "rollback-failed", "unknown"}


def options(parser):
    parser.add_argument("--boot", required=True, type=Path, help="authorized local Boot repository")
    parser.add_argument("--universal", required=True, type=Path, help="authorized local Universal repository")
    parser.add_argument("--base", required=True, help="full Boot commit of the original ISO")
    proposal = parser.add_mutually_exclusive_group(required=True)
    proposal.add_argument("--head", help="full proposed Boot commit, including its console lock")
    proposal.add_argument("--console", help="full proposed Universal commit for this base")
    parser.add_argument("--image", type=Path, help="verified record.json of one specific ISO")
    parser.add_argument("--iso-sha256", help="independently checked ISO digest for --image")
    parser.add_argument("--impact", action="append", choices=sorted(IMAGE | HOLD), default=[],
                        help="additional reviewed impact, repeat for mixed changes")


def hex_id(value, size=40):
    return isinstance(value, str) and len(value) == size and bool(re.fullmatch("[0-9a-f]+", value)) and value != "0" * size


def version(text):
    require(isinstance(text, str) and re.fullmatch(r"(?:0|[1-9][0-9]{0,5})(?:\.(?:0|[1-9][0-9]{0,5})){2}", text),
            "invalid console version")
    return tuple(map(int, text.split(".")))


def build(value):
    return type(value) is int and 0 < value < 2**31


def commit(root, ref):
    require(hex_id(ref) and git(root, "cat-file", "-t", ref) == "commit", "expected a local full commit ID")
    return ref


def blob(root, revision, name):
    spec = revision + ":" + name
    require(0 < int(git(root, "cat-file", "-s", spec)) <= 2**20, "unexpected source size")
    return git_bytes(root, "cat-file", "blob", spec)


def document(raw):
    obj = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    require(isinstance(obj, dict), "expected an object")
    return obj


def lock(root, revision):
    data = document(blob(root, commit(root, revision), "sources.lock.json"))
    reader = data["libraryBaseline"]
    require(set(data) == {"format", "version", "preview", "build", "universal", "universalBuild", "libraryBaseline"}
            and type(data["format"]) is int and data["format"] == 1 and build(data["build"]) and build(data["preview"])
            and set(reader) == {"universal", "universalBuild"} and hex_id(data["universal"]) and build(data["universalBuild"]) and
            hex_id(reader["universal"]) and build(reader["universalBuild"]) and
            reader["universalBuild"] <= data["universalBuild"], "unsupported Boot lock")
    version(data["version"])
    return data


def reader_tree(root, data):
    def identity(revision):
        tree = git_bytes(root, "ls-tree", revision, "--", *PROTECTED)
        require(len(tree.splitlines()) == len(PROTECTED), "incomplete library comparison")
        return tree

    baseline = data["libraryBaseline"]
    ref = commit(root, baseline["universal"])
    package = document(blob(root, ref, "package.json"))
    tree = identity(ref)
    require(build(package["teleosBuild"]) and package["teleosBuild"] == baseline["universalBuild"] and
            package["version"] == data["version"] and identity(data["universal"]) == tree,
            "Boot integration differs from the claimed library baseline")


def changes(root, old, new):
    # Read tree entries only. Never inspect the working files, execute a
    # checkout's comparison drivers or treat a rename as an existing file.
    data = git_bytes(root, "diff-tree", "--no-commit-id", "--raw", "--no-abbrev", "-r", "-z",
                     "--no-ext-diff", "--no-textconv", "--no-renames", old, new, "--")
    if not data:
        return {}
    require(data.endswith(b"\0") and len(data) <= 2**21, "unreadable change set")
    parts = data[:-1].decode("utf-8").split("\0")
    require(len(parts) % 2 == 0 and len(parts) <= 2048, "change set needs manual review")
    paths = {}
    for meta, path in zip(parts[::2], parts[1::2]):
        before, after, _, _, status = meta[1:].split()
        require(path and path not in paths and meta.startswith(":") and status in ("M", "A", "D")
                and {before, after} <= {"000000", "100644", "100755"},
                "unsupported Git change, mode or linked input")
        paths[path] = status == "M" and before == after == "100644"
    return paths


def images(path, sha, revision, old):
    if path is None:
        require(sha is None, "supply an image record with its digest")
        return [(variant, "unverified", None) for variant in VARIANTS]
    require(hex_id(sha, 64) and path.is_file() and not path.is_symlink() and path.stat().st_size <= 2**20,
            "supply a checked ISO digest and a regular record file")
    record = read_json(path)
    source = record["upstream"]
    preview = record["preview"]
    inventory = preview["inventorySha256"]
    require(record["product"] == "TeleOS Boot" and type(record["format"]) is int and record["format"] == 2
            and record["architecture"] == "amd64" and record["firmware"] == "x86-64 UEFI"
            and record["bootRevision"] == revision and record["variant"] in VARIANTS and hex_id(inventory, 64)
            and preview["smoke"] == "passed" and hex_id(preview["channelHelper"], 64) and hex_id(preview["archiveSha256"], 64)
            and (preview["helper"] == "none" if record["variant"] == "keyboard" else hex_id(preview["helper"], 64))
            and build(record["developerPreview"]) and record["developerPreview"] == old["preview"]
            and build(record["libraryBaseline"]["universalBuild"]) and record["libraryBaseline"] == old["libraryBaseline"]
            and build(record["build"])
            and record["build"] == old["build"] and record["version"] == old["version"]
            and build(source["universalBuild"]) and all(source[k] == old[k] for k in ("version", "universal", "universalBuild")),
            "image record does not match the Boot lock")
    # This is only a description of the provisioned route. The Boot verifier
    # is responsible for key, URL, signature, inventory and recovery checks.
    authority = "plain"
    if "consoleUpdates" in record:
        policy = record["consoleUpdates"]
        require(isinstance(policy, dict) and set(policy) == {"format", "publicKey", "url"} and
                type(policy["format"]) is int and policy["format"] == 1 and
                isinstance(policy["publicKey"], str) and len(policy["publicKey"]) == 60, "unsupported update policy")
        key, url = b64decode(policy["publicKey"], validate=True), policy["url"]
        require(len(key) == 44 and key.startswith(bytes.fromhex("302a300506032b6570032100")) and any(key[12:])
                and b64encode(key).decode() == policy["publicKey"], "unrecognized public key format")
        if url is not None:
            require(isinstance(url, str) and len(url) <= 512 and
                    re.fullmatch(r"https://(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}/[A-Za-z0-9._/-]+", url)
                    and not set(url.split("/")[3:]) & {"", ".", ".."}, "unrecognized channel")
        authority = "declared local key" if url is None else "declared channel"
    return [(record["variant"], authority, inventory)]


def package_changes(root, base, candidate, paths):
    old, new = base["universal"], candidate["universal"]
    before = document(blob(root, old, "package.json"))
    raw = blob(root, new, "package.json")
    after = document(raw)
    require(build(before["teleosBuild"]) and build(after["teleosBuild"]) and
            (before["version"], before["teleosBuild"]) == (base["version"], base["universalBuild"]) and
            (after["version"], after["teleosBuild"]) == (candidate["version"], candidate["universalBuild"]),
            "console identity differs from the Boot lock")
    # Format 1 regenerates only these package fields, with exact formatting.
    before.update(version=after["version"], teleosBuild=after["teleosBuild"])
    if "package.json" in paths and raw != (json.dumps(before, indent=2) + "\n").encode():
        return True
    bump = base["version"] != candidate["version"]
    if bump != ("package-lock.json" in paths):
        return True
    if bump:
        lockfile = document(blob(root, old, "package-lock.json"))
        lockfile["version"] = lockfile["packages"][""]["version"] = after["version"]
        if (json.dumps(lockfile, indent=2) + "\n").encode() != blob(root, new, "package-lock.json"):
            return True
    return any(not paths[name] for name in ("package.json", "package-lock.json") if name in paths)


def package_size(variant, candidate, sizes):
    """Count the exact format 1 envelope without reading or encoding the file bodies."""
    fields = dict(format=1, application="TeleOS Boot", target="linux-x64", variant=variant,
                  library="console-v1", base="0"*64, inventory="0"*64, version=candidate["version"],
                  build=candidate["universalBuild"], commit=candidate["universal"],
                  changes={"resources/app/" + path: "" for path in sizes})
    envelope = len(b"TeleOS Boot console v1\0") + len(json.dumps(fields, separators=(",", ":"))) + 1 + 64
    return envelope + sum(4 * ((size + 2) // 3) for size in sizes.values())


def classify(boot, console, variant, impact):
    """Keep mechanical eligibility separate from human judgments about behavior."""
    reasons = Counter()
    rebuild, hold = set(impact) & IMAGE, set(impact) & HOLD
    eligible = []
    for project, paths in (("Boot", boot), ("Universal", console)):
        for path, existing in paths.items():
            if path.startswith(("docs/", "tests/")) or path in ("README.md", "CHANGELOG.md", "AGENTS.md"):
                reasons["documentation and tests"] += 1
                continue
            if project == "Boot":
                if path == "sources.lock.json":
                    continue  # Both console pins and the library baseline are checked separately.
                if path.startswith("image/") or path in ("LICENSE", "NOTICE"):
                    rebuild.add("Boot image contents")
                elif path.startswith("builder/") or path in (
                        "tools/candidate.py", "tools/inputs.py", "tools/debian.py", "tools/machine.py"):
                    rebuild.add("Boot build inputs")
                elif path in ("tools/vm.py", "tools/controller.py", "tools/evidence.py", "tools/translated.py"):
                    reasons["test harness or evidence"] += 1
                else:
                    hold.add("unclassified Boot input")
                continue
            if path in ("package.json", "package-lock.json"):
                continue
            if path.startswith("native/pads/") and variant == "keyboard":
                reasons["device helper outside keyboard image"] += 1
            elif path == "src/console/storage.cjs" or path.startswith(("src/saves/", "src/packages/", "src/updates/")):
                rebuild.add("storage, package or update rules")
            elif LOGIC.fullmatch(path):
                if existing:
                    eligible.append(path)
                else:
                    rebuild.add("console file list or mode")
            elif path.startswith(("src/", "vendor/", "reference/", "native/", "Settings/")) or path in (
                    "targets.json", "contract.lock.json", "LICENSE", "NOTICE"):
                rebuild.add("runtime, resources, native code or contract")
            elif path in ("tools/run.cjs", "tools/standard-channels.cjs"):
                # Neither launcher runs inside Boot. The Python helpers below
                # are dependencies of channels.py or portable.py in the builder.
                reasons["checkout launcher outside Boot"] += 1
            elif path == "tools/readiness_install.py":
                reasons["test harness or evidence"] += 1
            elif path in ("tools/comet.py", "tools/gallery.py", "tools/cartridges.py",
                          "tools/payload.py", "tools/preview_layout.py", "tools/portable.py", "tools/resources.py",
                          "tools/bridge.py", "tools/notice_index.py", "tools/channels.py", "tools/pads.cjs",
                          "tools/pads.py", "tools/check_preview.py", "tools/native_helper.py", "tools/standard_channels.py"):
                rebuild.add("Universal build inputs")
            else:
                hold.add("unclassified Universal input")
    if eligible:
        reasons["existing console files to verify"] = len(eligible)
    if len(eligible) > 256:
        rebuild.add("more than 256 edits")
    return reasons, rebuild, hold, eligible


def plan(variant, authority, inventory, boot, console, old, new, impact, size):
    reasons, rebuild, hold, eligible = classify(boot, console, variant, impact)
    if old["build"] != new["build"]:
        rebuild.add("Boot build or volume compatibility floor")
    if old["libraryBaseline"]["universalBuild"] != new["libraryBaseline"]["universalBuild"]:
        rebuild.add("library baseline changed")
    if new["build"] < old["build"]:
        hold.add("Boot build went backwards")
    estimated = None
    if eligible:
        if (new["universal"] == old["universal"] or new["universalBuild"] <= old["universalBuild"]
                or version(new["version"]) < version(old["version"])):
            hold.add("a console patch needs a distinct commit, higher build and nondecreasing version")
        if not rebuild:
            sizes = {path: size(path) for path in eligible}
            estimated = package_size(variant, new, sizes)
            if any(not 0 < n <= 2**21 for n in sizes.values()) or estimated > 8 * 2**20:
                rebuild.add("console patch size limits")
    elif not rebuild and old["universalBuild"] != new["universalBuild"]:
        reasons["no eligible payload from a build number alone"] += 1
    if rebuild:
        tests = "Build and test a new ISO"
        evidence = "Clean boot, platform and devices, permission changes, storage, upgrade and offline recovery."
    elif hold:
        tests = "Hold for review"
        evidence = "Resolve the open risks, obtain missing inputs and repeat the wider affected checks."
    elif eligible:
        tests = "Test a console update on the current ISO"
        evidence = ("Verify cumulative packages and inventories, consent, staging interruption, restart, "
                    "saves and offline return to the ISO console.")
        if authority == "plain":
            evidence += " Compare offline. Use a separate keyed rehearsal image for signed trials."
    else:
        tests = "Keep the current image and console"
        evidence = "Confirm unchanged image inputs and inventories. Run affected project checks."
    if reasons["test harness or evidence"]:
        evidence += " Repeat checks affected by the changed test harness."
    if "library baseline changed" in rebuild or "reader" in rebuild:
        evidence += " Verify any supported copy upgrade separately. Reopen the untouched original on its original ISO."
    if hold or not inventory:
        players = "Hold for review. Keep the current selection and offer manual help."
    elif rebuild:
        players = "Review a replacement only after testing. Preserve the original ISO and volume."
    elif eligible and authority == "declared channel":
        players = "Consider explicit Review only after verifying the channel, signed package and rollback."
    elif eligible:
        players = "Keep the current selection. No online delivery. Offer manual help."
    else:
        players = "Keep the current image and console."
    return dict(variant=variant, inventory=inventory, authority=authority, tests=tests,
                players=players, evidence=evidence, changes=dict(reasons), estimatedSignedBytes=estimated,
                imageReasons=sorted(rebuild),
                review=sorted(hold | ({"no checked image record supplied"} if not inventory else set())))


def compare(args):
    boot, universal = args.boot, args.universal
    for root, name in ((boot, "someone-in-texas/TeleOS-Boot"), (universal, DEFAULTS["universal"])):
        require(exact_root(root) and origin_matches(root, name), "check repository root and both official origin URLs")
    old = lock(boot, args.base)
    new = lock(boot, args.head) if args.head else dict(old)
    if args.console:
        package = document(blob(universal, commit(universal, args.console), "package.json"))
        version(package["version"])
        new.update(universal=args.console, universalBuild=package["teleosBuild"], version=package["version"])
    commit(universal, old["universal"])
    if args.head and new["universal"] != old["universal"]:
        commit(universal, new["universal"])
    variants = images(args.image, args.iso_sha256, args.base, old)
    system = changes(boot, args.base, args.head or args.base)
    console = changes(universal, old["universal"], new["universal"])
    impact = set(args.impact)
    reader_tree(universal, old)
    if args.head and old != new:
        reader_tree(universal, new)
    # A protected input may affect only one variant. Classify paths below,
    # independently of whether each integration matches its own baseline.
    protected = any(path == name or path.startswith(name + "/") for path in console for name in PROTECTED)
    if digest(blob(boot, args.base, "image/session/console_release.py")) != READER:
        impact.add("unknown")
    if package_changes(universal, old, new, console):
        impact.add("runtime")
    if old["preview"] != new["preview"] or not system.get("sources.lock.json", True):
        impact.add("unknown")
    sizes = {}

    def size(name):
        if name not in sizes:
            sizes[name] = int(git(universal, "cat-file", "-s", new["universal"] + ":" + name))
        return sizes[name]

    def identity(ref, data):
        return dict(boot=ref, isoBuild=data["build"], console=data["universal"], version=data["version"],
                    consoleBuild=data["universalBuild"], libraryBaseline=data["libraryBaseline"]["universal"],
                    libraryBuild=data["libraryBaseline"]["universalBuild"])

    # Use the common retest map for scope only. It cannot decide delivery.
    scope = retest.affected(dict.fromkeys(console))["level"] if console else "unchanged"
    return dict(advisory="Source comparison only. No ISO, package, authority or release is approved.",
                base=identity(args.base, old), isoSha256=args.iso_sha256,
                proposal=identity(args.head or args.base, new), universalRetest=scope,
                bootFiles=len(system), consoleFiles=len(console), protectedInputsChanged=protected,
                variants=[plan(*v, system, console, old, new, impact, size) for v in variants],
                next="Check package inventories and changes outside Git. Review network and permission behavior. "
                     "Repeat the release core suite on the actual candidate.")


def report(args):
    try:
        result = compare(args)
    except Problem as error:
        raise Problem("Hold for review. " + str(error)) from error
    except (OSError, TypeError, KeyError, ValueError, RecursionError, subprocess.SubprocessError) as error:
        raise Problem("Hold for review. Check the local revisions, image identity, metadata and supported format.") from error
    print(json.dumps(result, indent=2))
