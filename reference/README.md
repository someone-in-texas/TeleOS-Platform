# Public Mac reference

On 2026-12-23 the public [main commit](https://github.com/someone-in-texas/TeleOS-for-Mac/tree/fc3e814f16f52e65c06a2c87944fab8f150630aa) matched the peeled [v2.1.0 release](https://github.com/someone-in-texas/TeleOS-for-Mac/releases/tag/v2.1.0). There was no unreleased default-branch delta. Authenticated repository metadata, the branch and latest release endpoints, a separate public clone, tag resolution and committed Resources/Info.plist establish the [pin](pin.json). Version 2.1.0, build 20. The pin remains fixed until explicit review.

- **Source text** — [Cartridge](mac/2.1.0/CARTRIDGE-SPEC.md), [Controller](mac/2.1.0/CONTROLLER-SPEC.md), [Shop](mac/2.1.0/SHOP-SPEC.md). Each comes from the same basename at the Mac root. Only links to files outside this snapshot are rewritten to the exact public tree. [SHA-256 index](mac/2.1.0/index.json) covers original and stored bytes. Keep the [MIT license](mac/2.1.0/LICENSE) and [media notice](mac/2.1.0/NOTICE). Artwork and audio have separate terms. The snapshot carries no original game files.
- **Inspected behavior** — [inventory](../parity/README.md) and [gaps](gaps.md). A source observation does not establish device or runtime behavior.
- **Proposals** — architecture notes and future decisions require independent review. Neither host nor Website takes a new runtime dependency on Platform. Keep existing installs, player data, independent origins and update contracts intact.

The [official Gallery](https://github.com/someone-in-texas/TeleOS-Game-Gallery/tree/b787ae33de420c4ab0c47ee071278cb2bbbc7076) main matched Mac's reviewed GameGallery.seed at verification. Version 1.2.0 has five distinct games. Its XML, NOTICE and 12 assets are byte-identical to the Mac preview. The Comet Run listing points to a previous Mac commit, the last change to that cartridge. Both revisions have the same 4.0.1 Git tree. Use that exact tree for end-to-end comparisons. A clone or matching catalog title alone grants no trust.

## Review a candidate

1. Check authenticated public repository owner and numeric identities, visibility, default branch, full tip, latest published tag and peeled tag separately. Compare release notes, release date and Info.plist. Use a clean separate public clone with tags and history. Never fetch into a protected checkout. Offline findings are provisional. Do not replace a verified pin using them.
2. Configure the clean reference per [workspace setup](../docs/workspace.md). Run `python3 teleos.py reference --gallery` and `python3 teleos.py reference --against FULL_PUBLIC_SHA`. Review the changed paths, mappings and unmapped files. Review the actual Git diff in that public clone at the two committed revisions. No command advances the target.
3. In a separate reviewed change update pin fields, release evidence, contract and official resource digests, tests, inventory and outstanding gaps together. For a new version, generate the snapshot in a new empty directory after editing the pin. The following invocation refuses to replace a snapshot.

```sh
python3 -c "from tools.baseline import SNAPSHOT, snapshot, reference; files = snapshot(reference('mac')); SNAPSHOT.mkdir(parents=True); [(SNAPSHOT / path).write_bytes(data) for path,data in files.items()]"
```

4. If the same version has new commits, keep the prior snapshot and use a separate revision-qualified directory in the reference tool. Preserve historic notes. Compare the two source and stored checksums, read every link change, and check external links separately. The initial ten external spec URLs returned HTTP 200 at verification, which does not verify future content or third-party anchors.
5. Regenerate the dashboard, verify against both committed public trees, and record affected rechecks, changed defaults and remaining follow-up. A changed baseline invalidates earlier runtime evidence until reviewed. A later handoff can make Platform own a versioned contract after both hosts pass unchanged fixtures, maintainers agree on backwards compatibility and each host can independently pin a reviewed copy. Until then Mac is authoritative.
