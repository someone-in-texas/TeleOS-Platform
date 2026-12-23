"""Read a pinned Git tree. Reference checks never use working-tree bytes."""
import json
import plistlib
import re
from urllib.parse import unquote, urlsplit

from .core import PIN, ROOT, Problem, digest, git, git_bytes, read_json, require
from .workspace import reference

MAC = PIN["mac"]
GALLERY = PIN["gallery"]
COMET = PIN["cometRun"]
SNAPSHOT = ROOT / "reference/mac" / MAC["version"]
SOURCES = ("CARTRIDGE-SPEC.md", "CONTROLLER-SPEC.md", "SHOP-SPEC.md", "LICENSE", "NOTICE")
LINK = re.compile(r"(!?\[[^\]\n]*\]\()([^)]+)\)")


def blob(repo, path, rev=MAC["revision"]):
    return git_bytes(repo, "cat-file", "blob", rev + ":" + path)


def headings(text):
    for title in re.findall(r"^#{1,6} (.+)$", text, re.M):
        yield re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


def render(source, text, tree, repo):
    """Keep source wording intact, point out-of-tree references at the pinned bytes."""
    def link(match):
        lead, url = match.groups()
        parsed = urlsplit(url)
        if parsed.scheme:
            require(parsed.scheme == "https" and parsed.hostname, "unsupported external link")
            return match[0]
        path = unquote(parsed.path) or source
        require(path in tree, "missing specification link " + path)
        if parsed.fragment:
            require(parsed.fragment in headings(blob(repo, path).decode()),
                    "missing heading " + url)
        if path == source or path in SOURCES:
            return match[0]
        kind = "tree" if tree[path] == "tree" else "blob"
        target = MAC["url"] + "/" + kind + "/" + MAC["revision"] + "/" + url
        if lead.startswith("!"):
            target = target.replace("github.com", "raw.githubusercontent.com").replace("/blob/", "/")
        return lead + target + ")"
    return LINK.sub(link, text)


def snapshot(repo):
    listing = git(repo, "ls-tree", "-rt", MAC["revision"])
    tree = {line.split("\t", 1)[1]: line.split()[1] for line in listing.splitlines()}
    files, checks = {}, {}
    for source in SOURCES:
        data = blob(repo, source)
        stored = render(source, data.decode("utf-8"), tree, repo).encode("utf-8")
        files[source] = stored
        checks[source] = {"sourceSha256": digest(data), "storedSha256": digest(stored)}
    index = {"format": 1, "url": MAC["url"], "revision": MAC["revision"], "files": checks}
    files["index.json"] = (json.dumps(index, indent=2) + "\n").encode()
    return files


def check_snapshot():
    index = read_json(SNAPSHOT / "index.json")
    require(index["format"] == 1 and index["revision"] == MAC["revision"] and index["url"] == MAC["url"]
            and set(index["files"]) == set(SOURCES), "snapshot is out of sync with pin")
    for source, info in index["files"].items():
        require(digest((SNAPSHOT / source).read_bytes()) == info["storedSha256"]
                and re.fullmatch("[0-9a-f]{64}", info["sourceSha256"]), "snapshot mismatch " + source)


def check_source(repo):
    revision = MAC["revision"]
    info = plistlib.loads(blob(repo, "Resources/Info.plist"))
    require(info["CFBundleShortVersionString"] == MAC["version"]
            and info["CFBundleVersion"] == str(MAC["build"]), "Mac version or build mismatch")
    require(git(repo, "rev-parse", MAC["release"]["tag"] + "^{commit}") == MAC["release"]["revision"],
            "release tag mismatch or unavailable")
    for rev in (revision, COMET["lastChange"]):
        require(git(repo, "rev-parse", rev + ":Cartridges/CometRun") == COMET["tree"],
                "unexpected Comet Run tree")
    require(("<version>" + COMET["version"] + "</version>").encode() in
            blob(repo, "Cartridges/CometRun/cartridge.xml"), "Comet Run version mismatch")
    for path, expected in snapshot(repo).items():
        require((SNAPSHOT / path).read_bytes() == expected, "reference drift in " + path)
    print("Verified Mac source, release tag, Comet Run tree, specification bytes and internal links.")


def check_gallery(mac, gallery):
    base = "Shops/Game Gallery/"
    seed = blob(mac, "Sources/CartridgeKit/GameGallery.swift").decode().replace("_", "")
    for key in ("revision", "url", "ownerId", "repositoryId", "catalogSha256"):
        require(str(GALLERY[key]) in seed, "Gallery seed differs at " + key)
    paths = git(mac, "ls-tree", "-r", "--name-only", MAC["revision"], "--", base).splitlines()
    published = git(gallery, "ls-tree", "-r", "--name-only", GALLERY["revision"], "--",
                    "TeleOS-Shop.xml", "NOTICE", "assets").splitlines()
    require(paths == [base + name for name in published] and len(paths) == 14,
            "Gallery file selection differs")
    for name in published:
        require(blob(mac, base + name) == blob(gallery, name, GALLERY["revision"]),
                "Gallery byte mismatch " + name)
    catalog = blob(mac, base + "TeleOS-Shop.xml")
    require(digest(catalog) == GALLERY["catalogSha256"] and COMET["lastChange"].encode() in catalog
            and ("<version>" + GALLERY["version"] + "</version>").encode() in catalog,
            "Gallery catalog digest, version or Comet Run revision changed")
    print("Gallery seed matches the public pin, catalog, notice and 12 assets.")


def compare(repo, revision, items):
    require(re.fullmatch("[0-9a-f]{40}", revision), "use a full lowercase public commit ID")
    try:
        git(repo, "merge-base", "--is-ancestor", revision, "refs/remotes/origin/" + MAC["branch"])
    except ValueError as exc:
        raise Problem("comparison must be available on the public tracking branch") from exc
    changed = set(git(repo, "diff", "--no-ext-diff", "--no-renames", "--name-only",
                      MAC["revision"], revision).splitlines())
    print("Comparison", MAC["revision"], "→", revision, "/", len(changed), "changed paths")
    covered = set()
    for item in items:
        affected = changed & {loc.split("#")[0] for loc in item["evidence"] + item["checks"]}
        if affected:
            covered.update(affected)
            print(item["id"], "changed", ", ".join(sorted(affected)))
            print("  Recheck", item["method"], "using", ", ".join(item["checks"]))
    for path in sorted(changed - covered):
        print("Unmapped — review for new or affected requirements", path)
    if changed:
        print("Review source, public release, tests, inventory, fixtures, notices and bundle pins before refresh.")
    else:
        print("No file changes. Pin remains unchanged.")


def audit(args):
    from .parity import items, check_evidence
    repo = reference("mac")
    if args.against:
        compare(repo, args.against, items())
        return
    check_snapshot()
    check_source(repo)
    check_evidence(repo)
    if args.gallery:
        check_gallery(repo, reference("gallery"))
