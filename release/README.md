# Release coordination

[The coordination record](coordination.json) is a reviewed point in development, governed by [schema 1](model.schema.json). It has no download endpoints or updater integration. Nothing here installs, promotes, tags, deploys or changes another repository. Use these commands in Platform.

```sh
python3 teleos.py release
python3 teleos.py release --file release/coordination.json
python3 teleos.py release --preview
python3 teleos.py release --stable
python3 teleos.py release --coordinated
```

The first two validate and report. Mac 3.0 and the Universal development preview have separate distribution decisions. The historical 2.1 reference stays fixed until a new comparison is approved. The other commands are separate [release decisions](evidence.md). Choose a development preview, a stable candidate or exhaustive native parity. They fail until the applicable evidence and reviews are complete. Use `--review PATH` to assess a separate evidence index. Each index is bound to its policy and exact product commits. No console build requires a release decision. Website status is independent. Inspect the site separately with `python3 teleos.py site`.

- **Baseline** is the full [frozen public Mac revision](../reference/pin.json). **Product** names the common version, game-facing contract versions and intended capabilities. Align observable behavior across operating systems. Keep build tools such as bundle schema 1 separate from game APIs.
- **Published** records actual public tags, build numbers, revisions and UTC publication times. Use `"channel": "source-preview"` for a tagged development preview such as Universal 3.0.4. Publications without this field retain the earlier stable classification. A public tag does not establish stable or coordinated readiness. Confirm release provenance against GitHub and the tagged source before editing. Keep a published tag immutable. Never list a planned release here. Check the site against published versions, even when development is far ahead.
- **Implementations** records the exact revisions under review. The Universal development version comes from package.json. The host uses an internal coordination build number. Build 3 records the [first console checkpoint](../docs/universal-progress.md) and carries no release claims. A platform correction can keep the product version and increase just that host's build. Preserve existing Mac version and update rules. Never move a release tag, silently swap its artifacts or change developer forks. If a version-only updater needs a new version, plan a compatible coordinated version change separately.
- **Targets** distinguishes official Mac, the four primary Universal targets and two development-only macOS targets. A historical native claim requires all [inventory rows](../parity/README.md) backed by matching native results at that exact revision. The separate candidate review accepts same-architecture virtual software results for preview and stable. No virtual result counts as native or physical evidence.
- **Review** starts pending. Update the reviewed Mac pin deliberately for a changed reference build. Validate both hosts against the same unmodified resources, licenses and identifiers. Check capabilities, supported hardware and documented fallbacks. Resolve regressions and repeat affected tests. Only then record approval. The coordinated check also requires matching product versions, complete common contracts, equal capabilities, reviewed candidate or published builds, and native coverage for Mac and all four primary targets. It cannot verify a reviewer's judgment or the provenance of a newly entered release without human review.

## Check the desktop update path

Review the [3.0.4 desktop releases](desktop-updates.md) and [settings comparison](../docs/settings.md#desktop-update-checks-in-304). Verify both GitHub release identities and the actual reader on each host. Keep console checks, package checks and installation approval separate. A desktop release does not move Boot’s integration or storage pins.

## Check a shop source transition

Follow the [3.0.3 release checklist](source-moves.md). The optional `sourceMoves` contract is versioned separately. Shop XML stays at format 1. A release record that predates this feature may omit the companion contract. When the product specifies it, verify the same version and player protections on both hosts.

## Review Boot image changes

For each supported Boot base and variant, use [Does Boot need a new ISO?](boot-images.md) to separate the test plan from the player delivery decision. The optional [offline comparison](boot-images.md#compare-committed-changes-offline) explains which changes call for wider testing.

## Check the independent starter

For the 3.0.3 review, compare the exact [reviewed revisions](source-moves.md#reviewed-revisions) from each authorized project. This comparison is separate from an ordinary build.

1. In [Comet Run](https://github.com/someone-in-texas/Comet-Run-for-TeleOS/blob/main/docs/DISTRIBUTION.md), use `python3 -I -B scripts/package.py COMMIT --check` with the full game revision from the installer index. Compare the byte count and SHA-256 with the archive in Mac `Resources/CometRun.tar` and Universal `reference/CometRun.tar`. Compare both hosts’ local starter records with the matching entry.
2. Check both placements in the official Gallery against the game revision, repository ID, root manifest and notices. For the [3.0.4 selection](../docs/bundles.md#default-game-selection), compare Gallery 1.2.12 with Comet Run 5.1.0 and reopen an existing 5.0.0 installation. Verify the [save checks](../docs/gallery-saves.md) and the complete [installation and removal cycle](../docs/bundles.md#default-game-selection) with disposable data. Exercise offline setup, an incompatible later release, a damaged download and a newer compatible release.
3. Before distribution, verify the approved public release asset and source, then the installer index and Gallery listing from a signed-out session. Confirm the two public installation paths and the release media separately. A local package comparison cannot establish public availability.

## Before public distribution

Review [workflow selection, costs and rollback](workflows.md) alongside the [evidence rules](evidence.md).

1. Review both histories, diffs, branches, authorship and all tracked files, including lockfiles, test data, examples and generated reports. Exclude private roots, personal details, ignored plans, secrets, credentials, captured data, nested repositories, unsourced art and local build output. Resolve problems before requesting publication. Check links again when access changes.
2. Audit licenses, commercial distribution and attribution for every included component and installer. Keep the [MIT notice](../LICENSE) with covered code and substantial copies. The [Mac media notice](../reference/mac/2.1.0/NOTICE) treats logos, embedded artwork, audio and video separately. Review [commercial use guidance](https://github.com/someone-in-texas/TeleOS-for-Mac/blob/fc3e814f16f52e65c06a2c87944fab8f150630aa/COMMERCIAL-USE.md) and [bundle constraints](../docs/bundles.md). Preserve applicable Gallery, Electron, Chromium and third-party terms. Verify rights to ship each asset and avoid implied official endorsement.
3. Use clean clones without private configuration. Recheck all documented commands, default bundles and notices, dependency locks, offline launch, accessibility, device permissions, security updates, native installer identities, signatures, rollback and uninstallation. Exercise existing installs and forks only on authorized disposable fixtures. Confirm data, preferences, contributor settings and origins survive. Check Windows and Linux x64 and ARM64 independently. Mac users should always get the official Mac guide by default.
4. Review version and contract diffs, check target evidence and obtain explicit approval. Run the coordinated check for a matched release. Separately authorize each publication action. Publish and verify required dependencies and host artifacts before advertising them. Verify public access, checksums and links from a clean machine before changing any shared installer entry point. Keep the existing Mac route functional throughout.
5. After verification, record real releases and reconcile guides, agent prompts, release links and platform claims. A soft launch can precede website changes. Track a follow-up independently. A missing, broken, delayed or stale website never gates any console operation. Never deploy automatically.
