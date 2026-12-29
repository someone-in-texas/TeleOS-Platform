# Universal Saves compatibility checks

Development evidence for [spec 1](SAVE-SPEC.md). The pinned Mac release, existing parity dashboard and official target support remain unchanged. Use disposable profiles, synthetic games and public reference bytes. Keep logs, generated exports, application paths and machine identifiers outside history.

## Commands

Run `python3 teleos.py verify` and `python3 teleos.py release` at the Platform root. Run `python3 teleos.py verify --integration` with configured local references for cross-project checks. To repeat only the portable vectors and simulated handoffs, use `node --test contract/saves/v1/conformance.cjs` with Node 24.

In an authorized Mac development copy, run the Comet Run and Saves Node suites, `make test`, `scripts/smoke.sh --offscreen --settings`, `scripts/smoke.sh --offscreen --saves`, `scripts/smoke.sh --offscreen --campaign` and `make check`. The last command uses a unique WebKit store across launches and removes it afterward.

In Universal, run `npm test`, `node --test vendor/contract/saves/v1/conformance.cjs`, `npm run targets` and `npm run build -- all`. Check the reviewed offline source with `python3 -I tools/official.py --check`. Use `npm run desktop:check -- --plan TARGET` first. On a matching native system, run `npm run play:smoke -- --bundle official TARGET`, `npm run storage:smoke -- --bundle official TARGET` and `npm run console:smoke -- --bundle official --theme --snapshot TARGET`. Try the default sample and the virtual controller setup separately. Execute native desktop checks only on matching hardware. Never claim a native result from a package plan.

## Review on Apple silicon

The development run uses an Apple M5 on macOS 27.2.1, arm64, native Swift/WebKit and native Universal Electron in its unofficial Mac development mode. Offscreen input, synthetic media and controller reports are simulations. The OS-level accessibility window, a physical controller, detachable-media loss, power interruption and other platforms require separate observation.

| Group | Local evidence | Remaining review |
| --- | --- | --- |
| P01–P04 | Both settings traces remain available. The enabled trace visits Save Data. Offscreen checks cover the eleven original commands, nesting, held input, custom shortcuts, display sizes, return paths and preference persistence. | Full-screen hardware, screen readers, pairing and reconnect on every target. |
| S01 | Frozen 644, 3,837 and 5,165 byte packages, slot change, canonical ordering, escapes, Unicode and number boundaries. | Repeat in every native runtime. |
| S02 | Comet Run's circuit helper verifies 12,900 points at 40 seconds, 33,460 on finish, three stars, 113 credits, a 450-sample ghost and no active flight. WebKit resumes the actual imported checkpoint. | Directed plays and a three-machine loop. |
| S03–S05 | ID and profile checks, slot tokens, occupied files, duplicates, contest resolution, full capacity and different local placement. | Replacement by an untrusted installation and real profile switches on each host. |
| S06 | Synthetic migration chains, Fern and actual WebKit and Chromium pilot inventory, cancellation, repeat launch, old edits, reservations and erase. | [First import and review](#check-the-first-import) and rollback for each supported game on all targets. |
| S07–S09 | Parser and validator limits, malformed files, no-clobber exports, stale tokens, concurrency, rollback and interrupted acknowledgment simulations. Both native game bridges exercise one 8 MiB book and the next byte. | Real media removal, full physical volume, access revocation, power loss and filesystem-specific behavior. |
| S10 | Current input policy supersedes the earlier controller-only transfer exercise. Both hosts allow controller inspection and block restricted actions. Check Cancel first, desktop action, focus and return. | Actual controller, pointer and keyboard with a full-screen transition and unplug. |
| S11 | Browser and old-host paths, protected unreadable keys, six files across separate processes, checkpoint and lifecycle probes. | Hardware checks with older custom backups and platform-specific crash recovery. |
| S12–S14 | Two simulated 100-handoff runs with autosaves, six occupied slots, skew, replay, divergence, lineage truncation, retention, pinning and restoration. | Repeat on native machines with removable media. |
| S15–S16 | Synthetic whole books, campaign and story adapters, typed calendar placements, linked players, malformed references, validator examples and size limits. See [Gallery evidence](gallery-saves.md). | Repeat with installed packages and directed transfers on native targets. |
| S17–S18 | Both navigation routes, uninstalled and game-managed labels, partial backups, index verification, retry and gallery conflict checks. The shared suite exercises 1,000 screenshots, group totals, title collisions, renamed games, page limits, cancellation and changed membership. | A real uninstall and reinstall in a test installation on each target, per-game and whole-gallery round trips, and cross-filesystem retry. |

## Check the first import

For a 3.0.2 [declared transfer](save-migration.md), start in a window. Use an unrelated synthetic ID and repeat with each updated game. Confirm that only the named keys are read and Cancel comes first. Check the source key, chosen copy, destination, label and conflicts. Try changing a backup, marker, validator or manifest while reviewing. Check interruption before and after commit, an existing catalog without an adoption ledger, a recognized game receipt, deletion and returning to an earlier installation. Reopen twice and compare active files, original bytes, History and receipts.

For the previously shipped cartridges, keep the automatic checks below.

1. Use a fresh profile for each [reviewed adapter](SAVE-SPEC.md#legacy-and-payload-evolution). Start with readable synthetic progress in the game's old storage. Open it in full screen. Expect one checkmark and the correct number of files after the copy. Check that input stays in the game, the originals are unchanged and the game can read the new saves. Reopen and verify no second import or notice. Try an empty profile and expect no notice.
2. Repeat with a damaged file, an unsupported format and a damaged companion alongside a readable fallback. In a normal window check that the review identifies the issue and defaults to **Cancel**. Cancel the first import and verify the original storage stays active. Continue on another launch and verify readable files and reserved slots. Full screen must never approve or cancel a review for the player.
3. After adoption, change an original file and review it. Confirm that readable changes go to pinned history and the active save stays intact. Check the trust warning for a change of installation source. Change an input between checks and simulate a failed commit in separate runs. Neither may produce a success notice or a partial import.

## Directed native matrix

Rows are sources. Columns are destinations. **U** means **Unverified**. A diagonal identifies a second isolated device of the same type. The local Mac host-to-host file test exercises a single machine and cannot certify any of these transfers.

| Source | Mac ARM64 | Mac Intel | Windows x64 | Windows ARM64 | Linux x64 | Linux ARM64 |
| --- | --- | --- | --- | --- | --- | --- |
| TeleOS for Mac ARM64 | U | U | U | U | U | U |
| TeleOS for Mac Intel | U | U | U | U | U | U |
| Universal Windows x64 | U | U | U | U | U | U |
| Universal Windows ARM64 | U | U | U | U | U | U |
| Universal Linux x64 | U | U | U | U | U | U |
| Universal Linux ARM64 | U | U | U | U | U | U |

The Mac → Windows → Linux → Mac loop and reverse loop are **Unverified**. Direct ARM64 removable-media travel and emulated or translated runs have no local hardware result. Keep a separate report for each OS, CPU, runtime version, execution mode, source and destination package digest, filesystem and input device.

### Reproduce a transfer

1. Use the identical offline game tree. Build two new profiles, occupy all six files and place the same Ivy identity in 02 on one and 05 on the other. Set five unique neighbors on both. Record the original files, tokens, history, legacy key bytes, playtime and profile scope. Verify the [reference vectors](../contract/saves/v1/fixtures/cases.json) independently.
2. Export the first sealed head and import it on the other device. Continue First Light at the frozen 40-second checkpoint. Compare the resumed run to the [reference file](../contract/saves/v1/fixtures/ivy-02.json) and to an uninterrupted control on that engine. Return and finish once. Check the final award, ghost and cleared checkpoint. Verify the five unrelated files after each operation.
3. Repeat for 100 handoffs, with ordinary writes between exports. Keep a different local slot on each machine and skew the clocks. Replay every file. Prove the second application changes no tokens, receipts, versions or payloads. Restore a displaced version and check expiration warnings, pins and manual cleanup.
4. Branch independently from one head, leave local progress unexported, present an older version and a truncated lineage, then cancel each proposed action. Test an archive and a copy. Check every change against the before-images. Repeat on a whole linked scorebook, a library set and an exported gallery with a duplicate and a same-ID conflict.
5. Remove the media, deny a write and exhaust available space during separate trials. Force interruption before commit, after commit and before the final index appears. Reopen cold. Expect complete old or complete new per-game state, no partial activation, no overwritten export and a safe retry. Keep the original profiles and source copies until the review is complete.
6. Run the [player steps](save-data.md) in a normal window and full screen, using a keyboard, pointer and real controller. Check that import, export, erasure and overwriting are unavailable from the controller, all storage details are readable and a held input cannot cross a warning. Document failures separately from untested cases.
