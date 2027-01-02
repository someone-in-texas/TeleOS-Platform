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
UNIVERSAL = MAC.rsplit("/", 1)[0] + "/TeleOS-Universal"
PLATFORM = MAC.rsplit("/", 1)[0] + "/TeleOS-Platform"
REPOSITORIES = {"mac": MAC, "universal": UNIVERSAL, "platform": PLATFORM}
AGENT = MAC.replace("github.com", "raw.githubusercontent.com") + "/main/docs/agent-install-instructions.md"
PROMPT = (f"Clone {MAC} into a new folder on this Mac. Read docs/agent-install-instructions.md "
          "there and follow it with me to install and verify TeleOS.")
VERSION = r"([0-9]{1,9}[.][0-9]{1,9}[.][0-9]{1,9})"
GUIDE = r"([0-9]{1,9}[.][0-9]{1,9}(?:[.][0-9]{1,9})?)(?![.][0-9]|[\w-])"
SHARED = (f"Use https://teleos.games/agents.md or {PLATFORM}/blob/main/INSTALL.md to install and verify TeleOS "
          "on this computer. Check for an existing copy first and ask before changing it. Preserve my games and saves.")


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


def states(released, public_sources=()):
    """Offline expectations. Finding a site link never changes a repository's state."""
    require(set(public_sources) <= REPOSITORIES.keys(), "unknown source")
    status = dict.fromkeys(REPOSITORIES, "private")
    for key in public_sources:
        status[key] = "public source" if key == "platform" else "public source preview"
    for key in ("mac", "universal"):
        if key in released:
            status[key] = ("published source preview" if released[key].get("channel") == "source-preview"
                           else "published stable")
    return status


def links_agent(page, url):
    raw = url.replace("github.com", "raw.githubusercontent.com") + "/main"
    tail = "/docs/agent-install-instructions.md"
    return any(re.search(re.escape(start + tail) + r"""(?=[)\s>?#"']|$)""", page)
               for start in (raw, url + "/blob/main"))


def linked_tags(page, url):
    return re.findall(re.escape(url) +
                      r"/releases/tag/(v?[0-9]{1,9}(?:[.][0-9]{1,9}){2}(?:-build[.][0-9]{1,20})?)"
                      r"""(?=[)\s>?#"']|$)""", page)


def analyze(docs, released, live=False, public_sources=()):
    """Return only known labels and bounded observations, never arbitrary source excerpts."""
    status = states(released, public_sources)
    mac = released.get("mac", {})
    version = mac.get("version")
    shared = all(status[key] != "private" for key in ("mac", "universal"))
    expected_prompt, prompt_label = (SHARED, "shared edition prompt") if shared else (PROMPT, "exact Mac prompt")
    checks = []

    def compare(label, expected, observed, action):
        checks.append((label, expected, observed or "missing or malformed",
                       "current" if observed == expected else action))

    def present(label, expected, found, action):
        compare(label, expected, expected if found else "missing or different", action)

    def check_version(label, observed):
        if not version:
            return
        action = "review the version source"
        if observed:
            action = ("newer — verify publication before promotion" if release.number(observed) >
                      release.number(version) else "stale — reconcile with the published release")
            if len(observed.split(".")) == 2:
                action = "guide series only — check the precise published version"
        compare(label, version, observed, action)

    def page(name):
        return docs.get(name, "")

    catalog = page("src/catalog.mjs")

    def expanded(name):
        text = page(name)
        for key, url in (("repo", MAC), ("universal", UNIVERSAL), ("platform", PLATFORM)):
            if match(r"^export const " + key + r"\s*=\s*['\"]([^'\"]+)['\"]", catalog) == url:
                text = text.replace("$" + "{" + key + "}", url)
        return text

    prompt_action = "compare the common prompt and edition routing" if shared else "compare to the Mac README"
    if live:
        index = page("/llms.txt")
        if "guides cover TeleOS" in index or not shared:
            check_version("Published guide index", match(r"guides cover TeleOS " + GUIDE, index))
        else:
            # The shared index routes readers to both editions. Verify the build on the release page.
            routes = ("agents.md", "install/index.md", "docs/compatibility/index.md", "open-source/index.md")
            present("Published guide index", "edition and version links",
                    all(f"](https://teleos.games/{route})" in index for route in routes)
                    and all(links_agent(index, url) for url in (MAC, UNIVERSAL)),
                    "review the edition guides, compatibility and release links")
        for path in LIVE[1:]:
            check_version(path, match(r"TeleOS " + GUIDE, page(path)))
        if status["mac"] != "private":
            for path in LIVE[1:4]:
                present("Installation prompt in " + path, prompt_label, expected_prompt in page(path), prompt_action)
            present("Agent installation references", "Mac guide", all(links_agent(page(p), MAC) for p in LIVE[:2]),
                    "review agent Markdown and the guide index")
        notes = page("/open-source/index.md")
        if shared and mac.get("tag") and mac.get("build"):
            release_link = f"{MAC}/releases/tag/{mac['tag']}"
            display = f"TeleOS for Mac {version}, build {mac['build']}"
            present("Published Mac build", display, f"[{display}]({release_link})" in notes,
                    "check that the displayed Mac version and build link to their own tag")
        metadata = page("/agents.md")
        references = [page(p) for p in LIVE[:2]]
        install = page("/install/index.md")
    else:
        check_version("Catalog", match(r"^export const version\s*=\s*['\"]" + VERSION + r"['\"]", catalog))
        readme = page("README.md")
        check_version("README guides", match(r"guides target TeleOS " + GUIDE, readme))
        if mac:
            # An upcoming guide series may be different from the edition pictured in the tour.
            reference = r"\bpublished Mac reference (?:is|remains? at) "
            build = r", build ([0-9]{1,12})(?=[.]?(?:\s|$))"
            published = re.search(reference, readme)
            if published:
                pair = re.compile(VERSION + build).match(readme, published.end())
                check_version("README Mac reference", pair[1] if pair else None)
                compare("README Mac build", str(mac["build"]), pair[2] if pair and pair[1] == version else None,
                        "check the published Mac build")
            else:
                compare("README build", str(mac["build"]), match(r"guides target TeleOS [0-9.]+" + build, readme),
                        "confirm the documentation build")
            if re.search(r"^export const macBuild\b", catalog, re.M):
                compare("Catalog Mac build", str(mac["build"]),
                        match(r"^export const macBuild\s*=\s*([0-9]{1,12});?[ \t]*$", catalog),
                        "check the published Mac build")
        repo = match(r"^export const repo\s*=\s*['\"]([^'\"]+)['\"]", catalog)
        prompt = re.search(r"^export const installPrompt\s*=\s*([`'\"])([^\n]+)\1;?$", expanded("src/catalog.mjs"), re.M)
        if status["mac"] != "private":
            present("Catalog installation prompt", prompt_label,
                    repo == MAC and prompt and prompt[2] == expected_prompt, prompt_action)
        series = match(r"^export const guideVersion\s*=\s*['\"]" + GUIDE + r"['\"]", catalog)
        if series:
            check_version("Guide series", series)
        guides = page("src/guides.mjs")
        for name in ("content/install.md", "content/docs/terminal.md", "content/agents.md"):
            present(name, "shared prompt", "{{installPrompt}}" in page(name)
                    and "replaceAll('{{installPrompt}}',installPrompt)" in guides,
                    "review the prompt and Markdown expansion")
        present("Documentation", "versioned Markdown",
                bool(series and "TeleOS ${guideVersion}" in guides) or
                ("TeleOS ${version}" in guides and "guides cover TeleOS ${version}" in page("scripts/build.mjs")),
                "review generated guides and index version")
        names = ("content/agents.md", "src/discovery.mjs", "scripts/build.mjs")
        references = [expanded(p) for p in names]
        if status["mac"] != "private":
            for name, text in zip(names, references):
                present("Agent guide in " + name, "Mac guide", links_agent(text, MAC),
                        "review the installation reference")
        if mac:
            layout = page("src/layout.mjs")
            present("Footer", "Mac releases and version",
                    repo == MAC and "${repo}/releases" in layout and "v${version}" in layout,
                    "review release navigation and footer")
        notes = page("content/open-source.md")
        metadata = expanded("src/discovery.mjs")
        install = page("content/install.md")

    # Count only precise edition links. Neither a source URL nor a guide
    # series is proof of a published build.
    visible = "\n".join([install, notes, *references, expanded("src/layout.mjs"),
                         page("/docs/terminal/index.md" if live else "content/docs/terminal.md")])
    for key, label in (("mac", "Mac"), ("universal", "Universal"), ("platform", "Platform")):
        url, state = REPOSITORIES[key], status[key]
        linked = bool(re.search(re.escape(url) + r"""(?=[/)\s>?#"']|$)""", visible))
        if state == "private":
            compare(label + " visibility", "private", "linked" if linked else "private",
                    "hold public links and setup instructions until the repository is public")
            continue
        present(label + " visibility", state, linked, "check the official source link")
        if key == "platform":
            present("Platform role", "optional for players", PLATFORM in notes and bool(re.search(
                r"(?i)only (?:the |one )?(?:selected |chosen )?console|choose one console|do not need|optional", notes)),
                "explain which checkout players and game authors need")
            continue
        if state in ("public source preview", "published source preview"):
            # Scope the preview label to the named edition on the same line.
            title = "TeleOS for Mac" if key == "mac" else "TeleOS Universal"
            wording = any(title in line and re.search(r"\b(?:source|development) preview\b", line, re.I)
                          for line in (install + "\n" + notes).splitlines())
            present(label + " preview label", "preview identified", wording,
                    "label the development preview and explain its limits")
        if state == "public source preview":
            present(label + " release claims", "no advertised release",
                    url + "/releases/" not in visible,
                    "remove installer and release links until a stable tag is published")
        else:
            entry = released[key]
            prefix = "" if key == "mac" else label + " "
            present(prefix + "Release history", label + " release index", url + "/releases)" in notes,
                    "review the release history link")
            tags = linked_tags(notes, url)
            tag = entry.get("tag")
            if tag:
                compare(prefix + "Direct release link", tag, tag if tag in tags else next(iter(tags), None),
                        "review a direct link to the current tag and preserve historical links")
            if state == "published source preview":
                display = f"{title} {entry['version']}, build {entry['build']} · development preview"
                present(label + " preview build", display, f"[{display}]({url}/releases/tag/{tag})" in notes,
                        "link the labeled source preview to its own version, build and tag")
        if key == "mac":
            present("Mac platform coverage", "Mac guidance", "macOS" in metadata and "Mac" in metadata,
                    "review official Mac support and routing")
        else:
            present("Universal installation references", "Universal guide",
                    all(links_agent(text, url) for text in references), "review the Universal setup links")
            present("Universal CPUs", "x64 and ARM64", "x64" in install and "ARM64" in install,
                    "give matching CPU instructions for both desktops")
            if key in released:
                observed = match(r"TeleOS Universal(?: v| )" + VERSION + r"(?![.][0-9]|[\w-])", visible)
                compare("Universal version", released[key]["version"], observed,
                        "refer to the exact published Universal version")
    for os_name in ("Windows", "Linux"):
        found = os_name in metadata
        if status["universal"] == "published stable":
            present(os_name, "published guidance", found, "review the released Universal guide and architectures")
        elif status["universal"] in ("public source preview", "published source preview"):
            present(os_name, "preview guidance", found, "show the preview for this OS")
        else:
            checks.append((os_name, "private", "mentioned" if found else "absent",
                           "future launch only — wait for public source or stable release"))
    return checks


def inspect(source, config=None, *public_sources):
    live = source == "live"
    record = read_json(release.DEFAULT)
    release.published(record)
    print("Advisory only ·", source, "· offline release expectations")
    for key, state in states(record["published"], public_sources).items():
        entry = record["published"].get(key)
        info = [entry["version"], "build", entry["build"], entry["tag"]] if entry else []
        print(key, "·", state, *info)
    docs = online() if live else committed(config or None)
    if not docs:
        print("No observations. Check connectivity and retry." if live else
              "No observations. Configure an optional Website checkout to compare committed references.")
        return
    for label, expected, observed, action in analyze(docs, record["published"], live, public_sources):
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


def report(live=False, followup=None, config=None, public_sources=()):
    """Separate processes bound slow Git, network and DNS. No effect on console commands."""
    follow_up(followup)
    for source in (("local", "live") if live else ("local",)):
        try:
            args = [sys.executable, "-B", "-E", "-s", "-X", "utf8", "-m", "tools.advisory", source]
            args.append(str(Path(config).absolute()) if config and source == "local" else "")
            args.extend(public_sources)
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
