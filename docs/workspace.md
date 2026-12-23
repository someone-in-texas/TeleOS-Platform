# Local workspace

Run `python3 teleos.py doctor` without a configuration for a standalone report. No network, fetch, branch changes, parent index refresh or installation is needed. Use `--share` to suppress local revisions, branches, versions and private checkout details. Review any output before sharing. The doctor inspects repository metadata and selected committed version files. It never opens a player's library. A configured invalid primary root fails the diagnostic. Dirty state is information. Website and private tracking availability are advisory.

`workspace.local.json` is ignored. An alternate file can be selected with `doctor --config PATH`. The strict validator lives in [workspace.py](../tools/workspace.py). The top level requires integer `format` 1. Both maps are optional. Console operations skip the website and web draft entries. The doctor reports invalid website fields and conflicts separately. The configuration file itself must be valid JSON.

- `repositories` accepts `platform`, `mac`, `universal`, `website`, `gallery` and `private`. Each entry takes a literal `path` and an optional GitHub `origin` in owner/repository form. A Platform entry must refer to this checkout. Defaults are the official repositories, except that a private path has no implied origin. An explicit origin supports a fork for inspection. Pinned reference operations always require the official identity.
- `workingCopies` maps `platform`, `universal`, `web` or `gallery` to independent paths. This records unpublished work for inspection only. No lookup follows a working copy into the baseline or staged content.
- Paths may be absolute, relative to Platform, or start with `~/`. Spaces and shell syntax stay literal. Use forward slashes or escape Windows backslashes in JSON. No variables, command evaluation or symlinks. Use distinct Git roots. Nested repositories are diagnostic errors except for deliberate ignored references under `.local/refs/` and scratch work under `.local/work/`.
- Keep the public Mac reference separate from any running installation or private development checkout. The latter is an optional status entry only. Keep credential-bearing URLs, private paths and machine configuration out of version control.

## Optional setup

```sh
python3 teleos.py work
python3 teleos.py work --gallery
```

The first command creates ignored `.local/work/platform/`, `universal/` and `web/` scratch directories. The second adds an independent clone of the [official Gallery](https://github.com/someone-in-texas/TeleOS-Game-Gallery) at `.local/work/gallery/`. It checks both origin URLs before reuse and never fetches into, resets or replaces a draft. The initial clone needs network access. Do not run catalog scripts or install packages as part of an audit. Do not publish from drafts. These commands write only the fixed local paths, regardless of configuration.

Use separate fresh checkouts for pinned comparisons. For example, after checking the destinations are empty, run the following and set the corresponding `repositories` paths to `.local/refs/mac` and `.local/refs/gallery`.

```sh
git clone https://github.com/someone-in-texas/TeleOS-for-Mac.git .local/refs/mac
git clone https://github.com/someone-in-texas/TeleOS-Game-Gallery.git .local/refs/gallery
```

This layout keeps every write outside a player's checkout. Mac packages entire cartridge and controller trees, loads linked and portable personal libraries, scans additional game roots, and can replace source or clear build output during updates. Ignore rules do not change those behaviors. Keep scratch work outside all such locations, including shop projects and subscriptions. Do not modify exclusions or contributor settings in another project. To relocate later, review the destination's project rules, discovery, installer, updater and build scripts first. Choose a dedicated independent location, verify real paths and ignore/index status, make a separate backup, then point the working-copy map at it. There is no sync, automated transfer or parent backup. Existing primary folders stay in place.
