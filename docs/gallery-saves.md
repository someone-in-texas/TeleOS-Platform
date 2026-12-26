# Universal Saves rollout for the TeleOS Game Gallery

**Scope for review.** The offline Gallery 1.2.0 catalog at `b787ae33de420c4ab0c47ee071278cb2bbbc7076` lists five distinct game IDs. Repeated placements count once. This is the local catalog snapshot. Reconcile it with the release catalog before scheduling any publication. All five games have local Universal Saves implementations for review. No catalog listing, published version or public support status changes here.

## Game-by-game decisions

| Game and cartridge ID | Catalog source revision | Local model | First acceptance test |
| --- | --- | --- | --- |
| Comet Run · `teleos.comet-run` | `5f253fad8247e1e7976df034aa6bd5f7a7b97493` | Six independent pilots, schema 1 | Move Ivy from 02 to 05, play, return to 02 and earn the finish reward once. |
| Splitstone · `games.splitstone` | `d0ab8e782e9a96fc5376fcd05ee5158d8426ebb0` | Six independent campaigns | Resume with the same party, room state, XP and route. Corrupt the primary and protect its recovery copy. |
| Soccer Breaker: Rebound · `games.soccer-breaker` | `69fb944cef72de0a3ba236fa483a2bed5a672a3f` | One shared scorebook, up to twelve players | Transfer a full linked book, reject a dangling reference, switch and restore with local settings unchanged. |
| Lantern Isles · `games.lantern-isles` | `978d8ee5e78913ce8372900269e7615b41671436` | Three independent journeys and three independently selectable calendars | Resume on another device at the same puzzle, verify chart and unlocked paths, then return. |
| Sustain · `games.sustain` | `21887be535975b3a4e6d279e5b4e35eb50fa86b8` | One independent cassette with the current walk and first finished recording | Transfer a saved point in the story and confirm a recorded tune plays the same notes and timing when supported. |

The Comet Run implementation starts from the pinned Mac development baseline `fc3e814f16f52e65c06a2c87944fab8f150630aa`. The Gallery source revision differs. Compare the released tree, game version and install source before advancing the listing. Keep one cartridge ID and one package across the two hosts. Never republish a changed package under an already public version.

## Local review evidence

The reviewed implementations opt into API 1 and schema 1. The initial catalog references above identify the older public releases. Keep private development history and local play data out of public snapshots. The following checks used disposable profiles on Apple silicon, a local save service and synthetic game data. The unmodified offline runtime of each of the four added games exercised a simulated TeleOS bridge in Chromium and WebKit. These are development results. The [native matrix](save-checks.md) remains open.

* **Splitstone** prefers a valid main campaign, then its last good copy. A damaged or future set stays protected. Six files keep their party, route, XP, Puzzle Club cards and restorable room. Tests covered all 56 rooms, a damaged primary, suspension and return. The shared wardrobe, Arcade scores and device preferences stay local.
* **Soccer Breaker** validates the original two revisions and chooses the newest readable book. Named seats, trophies, personal runs, shared boards, Arcade cards and checkpoints move together. Historic credits can survive a player deletion. The two older editions supplied 200 synthetic upgrade cases, including 51 changed layouts. A perfect campaign replay exercised 5,445 moving positions and 26 checkpoints. A 12-player book larger than 1 MiB covered duplicate names, refusal, an explicit switch, restoration, replay, dangling references, unknown rooms and local preferences. The original 5 MiB JSON import is separate from TeleOS packages.
* **Lantern Isles** keeps each journey separate from the corresponding mindfulness dates. The local game checks 113 puzzles, their replay boards and world progress. It recovers from a main file, backup or pending write. Tests covered a calendar on its own, separate placement, incorrect destination, changed source, history and backup. Export Selected can omit every calendar. Back Up All Saves includes the eligible calendars and discloses that activity dates and names travel in plaintext.
* **Sustain** stores the current walk and first completed recording atomically in one file. Tests included a complete first performance, another walk, an older coordinate format, tap timing, a damaged interval, suspension and cancellation. Starting over requires desktop input. A managed replacement keeps the outgoing cassette in Save History. Browser storage remains separate.

Keep the former storage untouched. The shared [contract](SAVE-SPEC.md) lists every recovery key, version and transfer boundary. Players can [move files or recover a prior version](save-data.md) without installing developer repositories.

## Checklist for each game

1. Verify the public source revision, author guidance, cartridge ID, update policy and shipped storage behavior. Record supported legacy shapes, corruption behavior, create, erase, autosave, close and recovery paths. Build synthetic examples without using personal saves.
2. Write a payload contract, bounded validator, version policy and migration map. Preserve original bytes. Inventory twice and require reviewed consent. Simulate cancellation, changed inputs, a failed transaction and a second launch. Keep damaged slots reserved. A later old-game edit or an erase must never silently resurrect progress.
3. Implement one [save API](SAVE-SPEC.md) adapter and a tested browser or legacy-host path. Define semantics for shared links and older schemas. Exercise acknowledgments, checkpoints, queue draining, rapid resume, no space and stale tokens.
4. Check the exact same package through local install, shop preview and update on both hosts. Run the [native matrix](save-checks.md) with each game, including different slot positions, replay, unexported divergence, controller inspection, desktop confirmations, history and rollback. Attach a testable transfer guide and a concise migration warning.
5. Keep release work separate. Prepare version changes, digests, release notes and catalog edits only after game and host reviews. Recheck every pin, use the same tested game bytes, and coordinate the host, game, catalog and eventual website changes. Current work changes no public listing, support claim, channel or repository visibility.

## Website advisory

Describe each game's actual support and minimum compatible host. Show controller browsing, desktop-only actions, adoption, backup exclusions, gallery privacy, uninstalled games and recovery. Distinguish independent slots from linked books. Link the author guide and version policy. Use screenshots of synthetic profiles. Hold public claims until each host and game has its own evidence. Website timing remains independent of technical checks.
