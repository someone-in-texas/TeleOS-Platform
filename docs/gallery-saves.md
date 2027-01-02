# Universal Saves rollout for the TeleOS Game Gallery

## TeleOS 3.0.4 · Desktop starter

[Game Gallery 1.2.12](https://github.com/someone-in-texas/TeleOS-Game-Gallery/tree/1b7994e8e41a737829f1e857ecdd30cd6f380696) points both Comet Run listings at the same [5.1.0 source](https://github.com/someone-in-texas/Comet-Run-for-TeleOS/tree/bdea7440bc73122929ba80ed659dadbc21ddc281) as the offline starter. The game keeps its ID, six independent pilot slots, schema 1 validator and Home cover.

On Mac and Universal, reopen a disposable 5.0.0 installation with a saved checkpoint before testing a separate game update. Check that the original save source still matches and that an edited runtime requires review. Repeat with a fresh offline 5.1.0 install, then transfer a pilot between hosts. Check both versions before moving any player data.

Keep the subscription and any pending repository decision when the bundled Gallery changes. Test older 1.2.8 subscriptions with the move pending and accepted, both with and without cached artwork. Refresh to 1.2.12 and check both shelves. A pending review must keep the original source and earlier proposed pin until the player decides.

## TeleOS 3.0.3 · Source recovery

[Gallery 1.2.8](https://github.com/someone-in-texas/TeleOS-Game-Gallery/tree/2407e531487d76bbfc8cee7fada546aef78aec62) keeps the game pins, artwork and sound of 1.2.7. It declares a [source move](SOURCE-MOVES.md) for both placements of Comet Run. An older Gallery 1.2.0 lists version 4.0.1 in the Mac repository. The new listing pins version 5.0.0 at the root of the game repository. The change needs one listing decision.

An earlier console may have already refreshed to 1.2.8. When upgrading, keep the same subscription. If the verified destination was already recorded, it can reopen without another decision. A player who still has the original source needs TeleOS 3.0.3 to compare the two locations. The catalog requirements are unchanged from 1.2.7. Mac 2.1 can read both, while Mac 2.0 rejects their presentation fields.

Refresh the original subscription and open **Review New Source** from Discover. Check the verified repositories and game versions. Cancel to keep browsing. An installed game keeps its receipt and update channel until a separate eligible replacement succeeds. A starter or a game you checked out yourself keeps its own channel.

Keep the original pilot and test each game’s [save migration](save-migration.md) separately. A shop can move a listing without proving that two game versions interpret saved data the same way. The [3.0.3 checklist](../release/source-moves.md) includes recovery without a historical catalog cache.

In a local compatibility check, [4.0.1](https://github.com/someone-in-texas/TeleOS-for-Mac/tree/5f253fad8247e1e7976df034aa6bd5f7a7b97493/Cartridges/CometRun) generated six synthetic pilots with 0, 3, 6, 12, 24 and 42 stars. Both editions’ save modules handled adoption, cancellation, an interrupted write and transfer in both directions. [5.0.0](https://github.com/someone-in-texas/Comet-Run-for-TeleOS/tree/91a4250f5a5adeff37ee7ddf550b48f5dfb5940d) resumed each checkpoint with its original scores, parts and ghost data, advanced the flight and reloaded the new save. The original files stayed intact.

The transfer ran with the shared in-memory test store on Apple silicon. A separate pass exercised both SQLite stores with the same six pilots. It checked cancellation on unreadable data, refusal after a change during review, stable save IDs across new writes and a restart. A different installation required a separate decision. Repeat the transfer screens on each target and check each game independently.

## TeleOS 3.0.2 · 30 December 2026

[Game Gallery 1.2.3](https://github.com/someone-in-texas/TeleOS-Game-Gallery/tree/d4f60d1031bfd92b2383f74b055f55595f4de880) lists [Splitstone 1.3.1](https://github.com/someone-in-texas/Splitstone-for-TeleOS/releases/tag/v1.3.1), [Soccer Breaker 1.1.1](https://github.com/someone-in-texas/Soccer-Breaker-for-TeleOS/releases/tag/v1.1.1), [Lantern Isles 1.4.1](https://github.com/someone-in-texas/Lantern-Isles-For-TeleOS/releases/tag/v1.4.1) and [Sustain 1.3.1](https://github.com/someone-in-texas/Sustain/releases/tag/v1.3.1). Both hosts include the same catalog for offline browsing. To update an installed game, review its new version in Discover.

Each updated cartridge declares its [own source keys and limits](save-migration.md). Open the game in a window with a keyboard or mouse. Check that **Cancel** is selected first and that the review shows the source, destination and conflicts. After a transfer, change an original and confirm the new copy goes into [Save History](save-data.md#older-games-and-rollback). Test the original game versions too. They still use the earlier schema 1 adapters. Comet Run 5.0.0 remains the bundled game.

## TeleOS 3.0.1 · 29 December 2026

The two Comet Run placements in [Game Gallery 1.2.2](https://github.com/someone-in-texas/TeleOS-Game-Gallery/tree/1a9021fcd656c63bcdce39b9383766e200dcd0e9) select the root of [Comet Run 5.0.0](https://github.com/someone-in-texas/Comet-Run-for-TeleOS/tree/91a4250f5a5adeff37ee7ddf550b48f5dfb5940d). The other four games retain their existing versions. The change of source keeps `teleos.comet-run`, the schema 1 validator, all six pilot slots and the Home icon. [Both hosts](bundles.md#default-game-selection) carry the same 105 package files, including the license and notice.

All five games can [bring old progress into Save Data](save-data.md#older-games-and-rollback) when opened in 3.0.1. Check a clean first import with a controller in full screen and a damaged file in a normal window. Follow the [first import checks](save-checks.md#check-the-first-import) on both hosts.

Test a synthetic pilot from 4.1.0, resume a checkpoint, remove the game while keeping saves, reinstall from the Gallery and load the same slot. Repeat on both hosts. Keep an original copy and verify that a custom project with the same ID is never overwritten.

## First releases with Universal Saves

**27 December 2026.** All five games in [TeleOS Game Gallery 1.2.1](https://github.com/someone-in-texas/TeleOS-Game-Gallery/tree/4be6c5bd381f4e9cb8ebd6fca56d5306b7027330) support [Universal Saves v1](SAVE-SPEC.md). Each listing points to a version newer than the one in Gallery 1.2.0. Repeated placements use the same cartridge ID and source revision.

Use [TeleOS 3.0 for Mac](https://github.com/someone-in-texas/TeleOS-for-Mac/releases/tag/v3.0.0) or the [Universal development preview](universal-progress.md#preview-status) for managed saves. Back up existing progress before importing. After a game offers to bring older progress into TeleOS, open it and check the result before removing any original files.

## Game-by-game decisions

| Game and cartridge ID | Version and catalog source revision | Save model | First acceptance test |
| --- | --- | --- | --- |
| Comet Run · `teleos.comet-run` | [4.1.0](https://github.com/someone-in-texas/TeleOS-for-Mac/releases/tag/v3.0.0) · `c812098de2dd514f787e40d3b1f918a772725e88` | Six independent pilots, schema 1 | Move Ivy from 02 to 05, play, return to 02 and earn the finish reward once. |
| Splitstone · `games.splitstone` | [1.3.0](https://github.com/someone-in-texas/Splitstone-for-TeleOS/releases/tag/v1.3.0) · `10acb3381a3f67473cc10a5c651765eace8773bf` | Six independent campaigns | Resume with the same party, room state, XP and route. Corrupt the primary and protect its recovery copy. |
| Soccer Breaker: Rebound · `games.soccer-breaker` | [1.1.0](https://github.com/someone-in-texas/Soccer-Breaker-for-TeleOS/releases/tag/v1.1.0) · `a452280381d06c966d22cab56289119d7749ce2e` | One shared scorebook, up to twelve players | Transfer a full linked book, reject a dangling reference, switch and restore with local settings unchanged. |
| Lantern Isles · `games.lantern-isles` | [1.4.0](https://github.com/someone-in-texas/Lantern-Isles-For-TeleOS/releases/tag/v1.4.0) · `d4ac3f723242cdecbdf9a82c9199d0fcd1f2afa0` | Three independent journeys and three independently selectable calendars | Resume on another device at the same puzzle, verify chart and unlocked paths, then return. |
| Sustain · `games.sustain` | [1.3.0](https://github.com/someone-in-texas/Sustain/releases/tag/v1.3.0) · `6b060f2011ce1a103cc8675ef20f6493ad11b067` | One independent cassette with the current walk and first finished recording | Transfer a saved point in the story and confirm a recorded tune plays the same notes and timing when supported. |

Gallery 1.2.1 pointed to the original Comet Run game commit. Its 54 files matched the copy bundled with Mac 3.0 and Universal build 91. Sustain 1.3.0 is the TeleOS cartridge release. Its standalone browser release stays on a separate track.

## Transfer verification

On Apple silicon, tests with the public game files, the Mac save service and the Universal Electron host moved nine synthetic saves, including two calendars, from Universal to Mac and back. The checks covered five screenshots, legacy adoption, repeat imports, two relaunches and refusal of damaged or newer packages. This exercise covers file interchange. Physical Windows and Linux tests remain open.

## Earlier development checks

The reviewed implementations opt into API 1 and schema 1. Keep private development history and local play data out of public snapshots. The following checks used disposable profiles on Apple silicon, a local save service and synthetic game data. The unmodified offline runtime of each of the four added games exercised a simulated TeleOS bridge in Chromium and WebKit. These are development results. The [native matrix](save-checks.md) remains open.

* **Splitstone** prefers a valid main campaign, then its last good copy. A damaged or future set stays protected. Six files keep their party, route, XP, Puzzle Club cards and restorable room. Tests covered all 56 rooms, a damaged primary, suspension and return. The shared wardrobe, Arcade scores and device preferences stay local.
* **Soccer Breaker** validates the original two revisions and chooses the newest readable book. Named seats, trophies, personal runs, shared boards, Arcade cards and checkpoints move together. Historic credits can survive a player deletion. The two older editions supplied 200 synthetic upgrade cases, including 51 changed layouts. A perfect campaign replay exercised 5,445 moving positions and 26 checkpoints. A 12-player book larger than 1 MiB covered duplicate names, refusal, an explicit switch, restoration, replay, dangling references, unknown rooms and local preferences. The original 5 MiB JSON import is separate from TeleOS packages.
* **Lantern Isles** keeps each journey separate from the corresponding mindfulness dates. The local game checks 113 puzzles, their replay boards and world progress. It recovers from a main file, backup or pending write. Tests covered a calendar on its own, separate placement, incorrect destination, changed source, history and backup. Export Selected can omit every calendar. Back Up All Saves includes the eligible calendars and discloses that activity dates and names travel in plaintext.
* **Sustain** stores the current walk and first completed recording atomically in one file. Tests included a complete first performance, another walk, an older coordinate format, tap timing, a damaged interval, suspension and cancellation. Starting over requires desktop input. A managed replacement keeps the outgoing cassette in Save History. Browser storage remains separate.

Keep the former storage untouched. The shared [contract](SAVE-SPEC.md) lists every recovery key, version and transfer boundary. Players can [move files or recover a prior version](save-data.md) without installing developer repositories.

## Checklist for future game updates

1. Verify the public source revision, author guidance, cartridge ID, update policy and shipped storage behavior. Record supported legacy shapes, corruption behavior, create, erase, autosave, close and recovery paths. Build synthetic examples without using personal saves.
2. Write a payload contract, bounded validator, version policy and migration map. Preserve original bytes. Inventory twice and follow the [first import rules](SAVE-SPEC.md#legacy-and-payload-evolution). Check for a single notice after a clean import and desktop review for a damaged backup. Simulate cancellation, changed inputs, a failed transaction and a second launch. Keep damaged slots reserved. A later old-game edit or an erase must never silently resurrect progress.
3. Implement one [save API](SAVE-SPEC.md) adapter and a tested browser or legacy-host path. Define semantics for shared links and older schemas. Exercise acknowledgments, checkpoints, queue draining, rapid resume, no space and stale tokens.
4. Check the exact same package through local install, shop preview and update on both hosts. Run the [native matrix](save-checks.md) with each game, including different slot positions, replay, unexported divergence, controller inspection, desktop confirmations, history and rollback. Attach a testable transfer guide and a concise migration warning.
5. Keep release work separate. Prepare version changes, digests, release notes and catalog edits only after game and host reviews. Recheck every pin, use the same tested game bytes, and coordinate the host, game, catalog and eventual website changes.

## Website advisory

Describe each game's actual support and minimum compatible host. Show controller browsing, desktop-only actions, adoption, backup exclusions, gallery privacy, uninstalled games and recovery. Distinguish independent slots from linked books. Link the author guide and version policy. Use screenshots of synthetic profiles. Hold public claims until each host and game has its own evidence. Website timing remains independent of technical checks.
