"""Opt-in website advice. Treat checkout bytes and HTTPS responses as inert text."""
from datetime import datetime, timezone
from http.client import HTTPSConnection
from pathlib import Path
import re
import subprocess
import sys

from . import release, workspace
from .core import PIN, ROOT, git, git_bytes, read_json, require, exact_root

LOCAL = ("src/catalog.mjs", "README.md", "content/install.md", "content/agents.md",
         "content/docs/terminal.md", "src/guides.mjs", "src/discovery.mjs", "src/layout.mjs",
         "scripts/build.mjs", "content/open-source.md")
LIVE = ("/llms.txt", "/agents.md", "/install/index.md", "/docs/terminal/index.md", "/open-source/index.md")
LIMIT = 512 * 1024
MAC = PIN["mac"]["url"]
AGENT = MAC.replace("github.com", "raw.githubusercontent.com") + "/main/docs/agent-install-instructions.md"
PROMPT = (f"Clone {MAC} into a new folder on this Mac. Read docs/agent-install-instructions.md "
          "there and follow it with me to install and verify TeleOS.")
VERSION = r"([0-9]{1,9}[.][0-9]{1,9}[.][0-9]{1,9})"


def committed(config=None):
    repos, drafts = workspace.load(config=config, include_site=True)
    if "website" not in repos:
        return {}
    path, origin = repos["website"]
    require("website" not in workspace.problems(ROOT, repos, drafts) and path.is_dir() and exact_root(path)
            and workspace.origin_matches(path, origin), "unverified website checkout")
    revision = git(path, "rev-parse", "--verify", "HEAD^{commit}")
    print("Local Website commit", revision)
    content = {}
    for name in LOCAL:
        obj = revision + ":" + name
        size = git(path, "cat-file", "-s", obj, optional=True)
        if size and size.isdigit() and int(size) <= LIMIT:
            raw = git_bytes(path, "cat-file", "blob", obj, optional=True)
            if raw is not None:
                content[name] = raw.decode("utf-8", "replace")
    return content


def fetch(path):
    require(path in LIVE, "unknown public page")
    connection = HTTPSConnection("teleos.games", timeout=2)
    try:
        connection.request("GET", path, headers={"Accept": "text/markdown, text/plain",
                                                 "User-Agent": "TeleOS-Platform-Site-Check/1"})
        response = connection.getresponse()
        require(response.status == 200, "site response unavailable")
        data = response.read(LIMIT + 1)
        require(len(data) <= LIMIT, "unexpected page size")
        return data.decode("utf-8")
    finally:
        connection.close()


def online():
    pages = {}
    for path in LIVE:
        try:
            pages[path] = fetch(path)
        except Exception:
            # Independent pages can still give useful guidance when a route fails.
            print("Unavailable", path, "— retry this public page separately.")
    return pages


def match(pattern, text):
    value = re.search(pattern, text, re.M)
    return value[1] if value else None


def analyze(docs, released, live=False):
    """Return only known labels and bounded observations, never arbitrary source excerpts."""
    mac = released["mac"]
    version = mac["version"]
    checks = []

    def compare(label, expected, observed, action):
        checks.append((label, expected, observed or "missing or malformed",
                       "current" if observed == expected else action))

    def present(label, expected, found, action):
        compare(label, expected, expected if found else "missing or different", action)

    def check_version(label, observed):
        action = "review the version source"
        if observed:
            action = ("newer — verify publication before promotion" if release.number(observed) >
                      release.number(version) else "stale — reconcile with the published release")
        compare(label, version, observed, action)

    def page(name):
        return docs.get(name, "")

    if live:
        check_version("Published guide index", match(r"guides cover TeleOS " + VERSION, page("/llms.txt")))
        for path in LIVE[1:]:
            check_version(path, match(r"TeleOS " + VERSION, page(path)))
        for path in LIVE[1:4]:
            present("Installation prompt in " + path, "exact Mac prompt", PROMPT in page(path),
                    "compare the rendered prompt to the Mac README")
        present("Agent installation references", "Mac guide", all(AGENT in page(p) for p in LIVE[:2]),
                "review agent Markdown and the guide index")
        notes = page("/open-source/index.md")
        metadata = page("/agents.md")
    else:
        catalog = page("src/catalog.mjs")
        check_version("Catalog", match(r"^export const version\s*=\s*['\"]" + VERSION + r"['\"]", catalog))
        check_version("README guides", match(r"guides target TeleOS " + VERSION, page("README.md")))
        compare("README build", str(mac["build"]), match(r"guides target TeleOS [0-9.]+, build ([0-9]{1,12})",
                                                         page("README.md")), "confirm the documentation build")
        repo = match(r"^export const repo\s*=\s*['\"]([^'\"]+)['\"]", catalog)
        prompt = match(r"^export const installPrompt\s*=\s*[`]([^`\n]+)[`]$", catalog)
        present("Catalog installation prompt", "exact Mac prompt",
                repo == MAC and prompt and prompt.replace("${repo}", MAC) == PROMPT, "compare to the Mac README")
        guides = page("src/guides.mjs")
        for name in ("content/install.md", "content/docs/terminal.md", "content/agents.md"):
            present(name, "shared prompt", "{{installPrompt}}" in page(name)
                    and "replaceAll('{{installPrompt}}',installPrompt)" in guides,
                    "review the prompt and Markdown expansion")
        present("Documentation", "versioned Markdown", "TeleOS ${version}" in guides
                and "guides cover TeleOS ${version}" in page("scripts/build.mjs"),
                "review generated guides and index version")
        for name in ("content/agents.md", "src/discovery.mjs", "scripts/build.mjs"):
            present("Agent guide in " + name, "Mac guide", AGENT in page(name),
                    "review the installation reference")
        layout = page("src/layout.mjs")
        present("Footer", "Mac releases and version",
                repo == MAC and "${repo}/releases" in layout and "v${version}" in layout,
                "review release navigation and footer")
        notes = page("content/open-source.md")
        metadata = page("src/discovery.mjs")
    present("Release history", "Mac release index", MAC + "/releases)" in notes,
            "review the release history link")
    tags = re.findall(re.escape(MAC) +
                      r"/releases/tag/(v?[0-9]{1,9}(?:[.][0-9]{1,9}){2}(?:-build[.][0-9]{1,20})?)"
                      r"""(?=[)\s>?#"']|$)""", notes)
    compare("Direct release link", mac["tag"], mac["tag"] if mac["tag"] in tags else next(iter(tags), None),
            "review a direct link to the current tag and preserve historical links")
    present("Mac platform coverage", "Mac guidance", "macOS" in metadata and "Mac" in metadata,
            "review official Mac support and routing")
    for os_name in ("Windows", "Linux"):
        found = os_name in metadata
        if "universal" in released:
            present(os_name, "published guidance", found, "review the released Universal guide and architectures")
        else:
            checks.append((os_name, "future launch", "mentioned" if found else "absent",
                           "future launch only — review after a verified release"))
    return checks


def inspect(source, config=None):
    live = source == "live"
    record = read_json(release.DEFAULT)
    release.published(record)
    mac = record["published"]["mac"]
    print("Advisory only ·", source, "· expected Mac", mac["version"], "build", mac["build"], mac["tag"])
    docs = online() if live else committed(config)
    if not docs:
        print("No observations. Check connectivity and retry." if live else
              "No observations. Configure an optional Website checkout to compare committed references.")
        return
    for label, expected, observed, action in analyze(docs, record["published"], live):
        print(label, "· expected", expected, "· observed", observed, "·", action)


def follow_up(value, now=None):
    if not value:
        return
    try:
        due = datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except ValueError:
        print("Invalid follow-up. Use a UTC time like YYYY-MM-DDThh:mm:ssZ.")
        return
    print("Follow-up", "overdue" if due <= (now or datetime.now(timezone.utc)) else "planned",
          due.strftime("%Y-%m-%dT%H:%M:%SZ"), "· reconcile the outstanding observations independently.")


def report(live=False, followup=None, config=None):
    """Separate processes bound slow Git, network and DNS. No effect on console commands."""
    follow_up(followup)
    for source in (("local", "live") if live else ("local",)):
        try:
            args = [sys.executable, "-B", "-E", "-s", "-X", "utf8", "-m", "tools.advisory", source]
            if config and source == "local":
                args.append(str(Path(config).absolute()))
            result = subprocess.run(args, cwd=ROOT, timeout=12 if source == "live" else 8,
                                    stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
            if result.stdout:
                print(result.stdout.decode("utf-8", "replace").rstrip())
            if result.returncode:
                print(source, "site unavailable or malformed. Review its configuration and retry separately.")
        except subprocess.TimeoutExpired:
            print(source, "site timed out. Retry separately.")
        except Exception:
            print(source, "site check unavailable. Retry separately.")
    print("Advisory complete. No deployment or console gate.")


if __name__ == "__main__":
    inspect(*sys.argv[1:])
