# TeleOS 3.0.3 release checklist

Review the [coordination record](coordination.json) and [current evidence](../parity/README.md). A local build supplies no publication authority. Keep the earlier released apps, the frozen comparison and the original player data available throughout.

## Reviewed revisions

| Project | Published release or source preview | Verification |
| --- | --- | --- |
| [Platform dependency](https://github.com/someone-in-texas/TeleOS-Platform/tree/1c663f2a335e3f0aed1c592af3b774434bf5cc57) | [Source Moves 1](../docs/SOURCE-MOVES.md) | Keep shop, cartridge, bridge, controller and save formats at 1. Verify the exact vendored contract and fixtures. |
| [Game Gallery](https://github.com/someone-in-texas/TeleOS-Game-Gallery) | [1.2.8](https://github.com/someone-in-texas/TeleOS-Game-Gallery/tree/2407e531487d76bbfc8cee7fada546aef78aec62) · published | Compare the release with 1.2.7. Keep all five pins, both Comet Run placements, artwork, music and credits. |
| [Mac](https://github.com/someone-in-texas/TeleOS-for-Mac) | [3.0.3 build 31](https://github.com/someone-in-texas/TeleOS-for-Mac/releases/tag/v3.0.3) | Verify the app, receipts, old catalog recovery, native window and controller decisions. |
| [Universal](https://github.com/someone-in-texas/TeleOS-Universal) | [3.0.3 preview build 100](https://github.com/someone-in-texas/TeleOS-Universal/tree/4d032580d2e138004d2326fef2a7dc3cc0ad1611) | Verify the four Windows and Linux targets independently. Keep Mac development results separate. |
| [Boot integration](https://github.com/someone-in-texas/TeleOS-Universal/tree/boot-integration) | [Universal build 101](https://github.com/someone-in-texas/TeleOS-Universal/tree/10168e0cd5c4bab5d3dd35c00b33253e38246f34) | Compare protected package, save and library files with build 100. Test the trusted preview and source decisions separately. |
| [Boot](https://github.com/someone-in-texas/TeleOS-Boot) | [3.0.3 preview build 7](https://github.com/someone-in-texas/TeleOS-Boot/tree/6b7584932164444a33f97f2d278147dbd331ef29) | Build a fresh image. The previous image's signed console updater cannot replace its library reader. No desktop or hardware credit follows from an emulated boot. |

Test the reverse upgrade order too. Refresh a 1.2.3 subscription to 1.2.8 with a 3.0.2 reader. Upgrade the console and try opening that same revision with and without the old media cache. The saved destination and all five pins must match. No extra source decision should appear. A different manifest, pin or owner must fail verification.

The shared [fixtures](../contract/fixtures/source-moves.json) identify real historical manifests and pins. The game is an example for the tests. Any eligible GitHub shop can use the same contract.

## Verification results

- **Mac.** A signed-out install and an upgrade from 3.0.2 both reached build 31. The recovery test restored the previous app and checked the checkout, shortcut, starter game and a separate game in a disposable library.
- **Universal.** The [four desktop reports](../docs/universal-progress.md#preview-status) cover Windows and Linux on x64 and ARM64. The manual update from build 98 to 100 left the test library byte for byte intact. The new reader reopened the saved 1.2.0 subscription.
- **Boot.** Builds from ordinary and owner-only checkouts produced identical images. The keyboard, device and virtual controller packages passed under x86-64 emulation and in a Linux ARM64 VM with translated x86-64 applications. Earlier runs had intermittent music and save checkpoint failures. We repeated those checks on the same packages and repeated the full build with unchanged deadlines.

The [Boot source check](https://github.com/someone-in-texas/TeleOS-Boot/actions/runs/53230331209) verified the final revision. Reassembling the ISO from the public checkout with the same verified package and Debian base reproduced the image byte for byte. The USB boot and 34 separate guest trials passed. The tests covered the build 6 library copy, recovery from interrupted writes, an offline console update with a test key, return to the ISO version and a separate game update decision. All 89 protected disk checks passed without a save warning.

The [optional hosted image build](https://github.com/someone-in-texas/TeleOS-Boot/actions/runs/53178067096) stopped before checkout because KVM was unavailable. Local image tests used QEMU on Apple silicon. Physical device testing, a downloadable ISO and a production console update service remain outside this source preview.

## Player checks

Use a disposable library and synthetic profiles, histories, permissions and receipts.

1. Start with the 1.2.0 catalog, including the original game in the Mac repository under `Cartridges/CometRun`. Test both a saved package review and an unpreviewed listing. Verify the retained shop, original revision, digest, repository and owner IDs, package manifest, path and pin. Test once with the cache and once without. A version label alone is insufficient.
2. Reproduce the undeclared 1.2.7 conflict. The accepted evidence and earlier catalog must survive. Refresh to the reviewed 1.2.8 revision without removing the subscription. Both shelves must show one pending decision. Confirm unrelated games can still be browsed and checked normally. Also test first use without previous evidence.
3. With a trusted same-owner shop in full screen, release all controls. Verify initial Cancel, X for full details, B to back out, then reopen. Switch controllers, disconnect, change focus, change trust and change a destination pin. Each stale attempt must end safely. Repeat with the initiating pad and accept deliberately. Check the wishlist, visits, notifications and individual version approvals after a restart.
4. Revoke trust and try a move between owners. Require a window and explicit acknowledgement. Compare the independently constructed source and commit links. No URL opens without a player action. Test a separate synthetic game moving between root and nested paths, including skipped releases. Reject malformed declarations, rewritten histories, duplicate or mismatched identities, cycles and rollbacks.
5. Accept the new listing and verify that the old game still launches on its original receipt. Test **Change Update Source** only with a clean, eligible same-shop installation and newer compatible version. Interrupt before and after activation. Check journal recovery, rollback, saved progress, play statistics, access and notification settings. Repeat with a fork, edited files, a different shop and an independent checkout. None qualifies for takeover. Test [save compatibility](../docs/gallery-saves.md) separately.
6. Open [TeleOS Developer Log](../docs/settings.md#teleos-developer-log) offline with a suspended game. Check a short entry, a longer entry, dates, scrolling, return focus, different window sizes and controller input. Leave the game’s separate developer log available.
7. From the first shelf, press Up. Verify that the heart has focus, Right reaches Refresh, Left reaches the speaker where available and A acts only on the highlighted control. Use Down or B to return to the same game. Repeat from a listing and verify that the first available action keeps its place. Check the version and X and Y hints against the actual catalog.
8. Test with automatic checks off, with an enabled 3.0.2 subscription and with a changed source list. A TeleOS version upgrade can bring forward one enabled check after the usual idle delay. Keep the limits of two shops and four featured listings. Test offline, restart, a new build of the same version, an older console version and an interrupted check. Never approve a move from the scheduler.
9. Test the signed-out request budget with a skipped catalog update. Recheck the live tree before reusing media. If GitHub limits a request, keep the old shelf and pending decision available and retry after the limit resets.

## Repeatable checks

Start in clean development copies with the contributor defaults off in the distribution inputs. Run the full checks documented by each project. Use this map to locate a failed case and confirm that the equivalent check still runs on the other host.

| Behavior | Mac | Universal |
| --- | --- | --- |
| Parser, bounds, legacy catalog and restart | `ShopSourceMovesTests.swift`, `GameGalleryTests.swift` | `source-moves.test.cjs`, `gallery-source.test.cjs` |
| Occupied paths, skipped versions, trust, stale reviews, pins and ancestry | `ShopSourceApprovalTests.swift` | `source-approval.test.cjs` |
| Controller input, window acknowledgement and cancellation | `SourceMoveChecks.swift` in the app checks | `source-controller.test.cjs` and the console checks |
| Installed games, edited files, interruption and recovery | `ShopSourceInstallTests.swift` | `source-install.test.cjs`, `replace-export.test.cjs` and the native channel helper |
| Shelf controls and upgrade scheduling | `ShopStyleChecks.swift` | `shop-pages.test.cjs`, `catalog-checks.test.cjs`, `gallery-membership.test.cjs` and the packaged console |
| Developer Log navigation and return | `SettingsChecks.swift` | `menu.test.cjs` and the packaged console |

Platform checks the [shared cases](../tests/test_source_moves.py) with `python3 teleos.py verify`. The Gallery checks the [companion contract](../contract/source_moves.py) against the listings and checks the public trees with `python3 tools/check.py --upstream`. Compare repeated shelf placements, original package pins and per-file media hashes independently of successful XML parsing. For Boot, run the image and recovery tests described in its development guide. Save signed-out installation and physical device checks for each actual candidate.

## Release order after approval

1. Recheck public heads and proposed histories. Resolve intervening Gallery work without overwriting any newer catalog. Re-run its offline suite and live upstream verifier. Compare both host bundles and their recovery archives. A change to an input commit requires new pins and another affected test run.
2. Publish the reviewed Platform contract dependency before consoles that refer to it. The Gallery is already public. Recheck anonymous access to the [companion at the catalog commit](https://github.com/someone-in-texas/TeleOS-Game-Gallery/blob/2407e531487d76bbfc8cee7fada546aef78aec62/TeleOS-Source-Moves.xml). An older reader with an identity conflict can keep its previous snapshot until it upgrades.
3. Prepare the Mac release notes and recovery steps before advancing the branch players follow. A new commit on that branch can trigger an update reminder before a GitHub release appears. After approval, advance the branch to the reviewed build, confirm the release tag and recheck signed-out setup, upgrade and recovery from 3.0.2. Keep the frozen comparison unchanged.
4. Publish the Universal desktop preview after its own evidence review and approval. Test its documented manual upgrade and the [independent starter](README.md#check-the-independent-starter). Keep the desktop branch separate from Boot.
5. Publish Universal’s `boot-integration` branch and verify public access to both Universal revisions before publishing the matching Boot source. Verify a clean public build and try the ISO in a disposable guest. Run the separate `library-copy` suite with the released build 6 image. Protect the original volume and exercise the explicit upgrade on a copy. Confirm that build 6 refuses the upgraded copy without writing to it. Review downloads, signing and physical hardware separately.
6. Record actual public revisions and dates in Platform only after verification. Retain previous release records. Review the website independently against the published versions. Never force an older reader to open a newer subscription store or ask players to clear their library.

Apply the [release modes and retest rules](evidence.md) before making any release decision. Automated checks cannot approve a release.
