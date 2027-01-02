# TeleOS 3.0.4 desktop release checks

[Install](../INSTALL.md) · [Update an existing copy](../UPDATE.md) · [Desktop settings](../docs/settings.md#desktop-update-checks-in-304) · [Reviewed software coverage](../parity/README.md#candidate-evidence)

## What players receive

| Edition | Source | What to verify |
| --- | --- | --- |
| [TeleOS for Mac 3.0.4, build 32](https://github.com/someone-in-texas/TeleOS-for-Mac/releases/tag/v3.0.4) | [`b590137`](https://github.com/someone-in-texas/TeleOS-for-Mac/tree/b59013731ae9603acad98aab5c324087b9bab62a) | On an eligible linked copy, review the official branch. Preserve the previous application, checkout and library. |
| [Universal 3.0.4, build 102 · development preview](https://github.com/someone-in-texas/TeleOS-Universal/releases/tag/v3.0.4) | [`85f90f4`](https://github.com/someone-in-texas/TeleOS-Universal/tree/85f90f4b7cd8bdd6d6c6372ee5d46ba7f1b792d2) | Check the release, tag, ancestry and build on a clean official Windows or Linux checkout. Update earlier builds manually. |
| [Boot 3.0.3, build 7](https://github.com/someone-in-texas/TeleOS-Boot/tree/6b7584932164444a33f97f2d278147dbd331ef29) | [Universal integration build 101](https://github.com/someone-in-texas/TeleOS-Universal/tree/10168e0cd5c4bab5d3dd35c00b33253e38246f34) | Keep the existing image and [portable library baseline, build 100](https://github.com/someone-in-texas/TeleOS-Universal/tree/4d032580d2e138004d2326fef2a7dc3cc0ad1611). |

Both desktop starters include [Game Gallery 1.2.12](https://github.com/someone-in-texas/TeleOS-Game-Gallery/tree/1b7994e8e41a737829f1e857ecdd30cd6f380696) and [Comet Run 5.1.0](https://github.com/someone-in-texas/Comet-Run-for-TeleOS/releases/tag/v5.1.0). Both bundled copies matched the 115 files in the published cartridge. The starter works offline. A console upgrade leaves installed games in place. Review game updates separately.

## Repeat on a disposable library

1. Try a fresh installation and an upgrade from 3.0.3. Before upgrading, save, quit and verify a backup. Compare the original library after reopening. Test offline startup with no account.
2. Verify the default console check on eligible copies. Opt out, restart and upgrade again. Verify the opt-out is retained. Test an unlinked checkout and a fork. Keep the invitation for game and controller checks separate from console notices and shop refreshes.
3. Try **Yes**, **Not now** and **No** on separate new profiles. Check source consent, deferral until a later upgrade and the permanent dismissal. Confirm a player can change either preference in **Settings → Updates → Review updates**.
4. Exercise expired, missing and mismatched release information. A failed check must leave the console usable. Verify that background checks cannot install software. On Universal, test the [normal channel helper and read-only fallback](https://github.com/someone-in-texas/TeleOS-Universal/blob/v3.0.4/docs/updates.md#normal-desktop-setup) separately from [console notices](https://github.com/someone-in-texas/TeleOS-Universal/blob/v3.0.4/docs/console-updates.md).
5. Check both public tags against the [recorded revisions and publication times](coordination.json). Confirm the [web update guide](https://teleos.games/update-help/) and the two GitHub checklists work independently. Never use the advisory website report as evidence of a working update.

## Observations and limits

On Apple silicon, the Mac suite passed 275 Swift tests plus the JavaScript and offscreen console checks. A fresh install and a build 31 upgrade reached build 32 from the signed-out public checkout. The new app and backup passed local signature verification. All 107 files in the upgrade test library matched the original bytes, including the older starter. The Mac reader identified build 32 for a simulated build 31 installation and stayed quiet for build 32. Local signature verification establishes neither notarization nor distribution approval.

The [Universal desktop runs](../docs/universal-progress.md#preview-verification) verified all Tier 1 checks on each of the four virtual targets. The earlier failures and the reasons for accepting specific replacements remain in the [evidence index](review.json). Ubuntu’s virtual X11 displays lacked WebGL 2, so the Linux shader checks remain blocked. No virtual session counts as physical evidence.

After the [public branch checks](https://github.com/someone-in-texas/TeleOS-Universal/actions/runs/53261960789), a signed-out Universal setup and a build 100 upgrade reached build 102 on the Apple silicon development host. The fresh starter installed Comet Run 5.1.0 offline. The upgrade preserved all 109 files of the synthetic library, including Comet Run 5.0.0. The 3.0.4 notice reader resolved the live GitHub release and its annotated tag. With simulated identities for all four desktops, the reader offered the new version to the earlier build, respected an opt-out, stayed quiet on the current build and rejected the notice as installation authority. The earlier software itself needs a manual upgrade.

The [Boot comparison](boot-images.md) found runtime, packaging and update changes between the existing integration and the desktop candidate. Incorporating that full change would require a separately built and tested image for each variant. The source comparison grants no patch authority. This desktop release changes no Boot image, feed, key or library baseline.

Keep the frozen Mac comparison and [3.0.3 results](source-moves.md) separate from the desktop release. The [review](review.json) covers a source preview. Stable and coordinated approvals remain pending.
