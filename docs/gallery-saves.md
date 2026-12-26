# Universal Saves rollout for the TeleOS Game Gallery

**Scope for review.** The offline Gallery 1.2.0 catalog at `b787ae33de420c4ab0c47ee071278cb2bbbc7076` lists five distinct game IDs. Repeated placements count once. This is the local catalog snapshot. Reconcile it with the release catalog before scheduling any publication. Only the bundled Comet Run is implemented in this milestone. The other four entries are plans.

## Game-by-game decisions

| Game and cartridge ID | Catalog source revision | Model to review | First acceptance test |
| --- | --- | --- | --- |
| Comet Run · `teleos.comet-run` | `5f253fad8247e1e7976df034aa6bd5f7a7b97493` | Six independent pilots, schema 1 | Move Ivy from 02 to 05, play, return to 02 and earn the finish reward once. |
| Splitstone · `games.splitstone` | `d0ab8e782e9a96fc5376fcd05ee5158d8426ebb0` | Six independent campaigns | Resume with the same party, room state, XP and route. Corrupt the primary and protect its recovery copy. |
| Soccer Breaker: Rebound · `games.soccer-breaker` | `69fb944cef72de0a3ba236fa483a2bed5a672a3f` | One shared scorebook, up to twelve players | Transfer a full linked book, reject a dangling reference, switch and restore with local settings unchanged. |
| Lantern Isles · `games.lantern-isles` | `978d8ee5e78913ce8372900269e7615b41671436` | Candidate independent journey. Confirm actual file count and shared data in source. | Resume on another device at the same puzzle, verify chart and unlocked paths, then return. |
| Sustain · `games.sustain` | `21887be535975b3a4e6d279e5b4e35eb50fa86b8` | Candidate independent journey. Confirm what persists and whether recordings span files. | Transfer a saved point in the story and confirm a recorded tune plays the same notes and timing when supported. |

The Comet Run implementation starts from the pinned Mac development baseline `fc3e814f16f52e65c06a2c87944fab8f150630aa`. The Gallery source revision differs. Compare the released tree, game version and install source before advancing the listing. Keep one cartridge ID and one package across the two hosts. Never republish a changed package under an already public version.

### 1. Establish the independent campaign pattern with Splitstone

Inventory current slot keys, each `.good` backup, revision markers, fallback order and reset behavior. Preserve the current party, routes, unlocks, progress, XP and restorable room state. Test damaged, missing, newer and conflicting backup pairs. Surface the source choice when both copies look valid but disagree. Keep device preferences, the shared wardrobe and Arcade scores local unless the reviewed game format gives them safe, independent ownership. Do not multiply a shared reward by importing a campaign twice.

### 2. Prove the shared model with Soccer Breaker

Inventory its existing custom backup and supported versions, including the 5 MiB input boundary. Convert only through a reviewed adapter. Carry linked player IDs, trips, Ball Rack, Patch Board, Arcade unlocks, boards, rooms and records as one book. Validate references, campaigns, room versions, lengths and uniqueness before activation. Keep console and local game preferences out. Preserve the existing custom backup route for old copies. Include a book larger than 1 MiB, overlapping names across two books, a missing player, an unknown room and all twelve players. Require whole-book consent and verify recovery.

### 3. Audit Lantern Isles and Sustain before fixing the schema

These proposals use the catalog descriptions. The source and legacy persistence paths need a dedicated review in each game project.

* For **Lantern Isles**, map the save menu, individual puzzle state, chapter progress, world unlocks and optional modes. Determine whether a calendar contains private activity. Keep it local unless the player deliberately includes it. Check saved positions after a world or puzzle revision. Test a journey spanning several shores and a replayed import.
* For **Sustain**, map locations, story flags, collected objects and musical data. Establish whether recordings are bounded note events, audio assets or transient play. Keep hardware, output routing and preferences local. Never silently discard oversized or unsupported content. If the game currently has no persistence, define a minimal resume point with the author before adding it. Test a story branch and the original game's ending.

Use independent slots only for self-contained journeys. If shared references cross slots, choose a single complete book or explicitly document which local data stays behind. Do not infer slot count from the number of local players.

## Checklist for each game

1. Verify the public source revision, author guidance, cartridge ID, update policy and shipped storage behavior. Record supported legacy shapes, corruption behavior, create, erase, autosave, close and recovery paths. Build synthetic examples without using personal saves.
2. Write a payload contract, bounded validator, version policy and migration map. Preserve original bytes. Inventory twice and require reviewed consent. Simulate cancellation, changed inputs, a failed transaction and a second launch. Keep damaged slots reserved. A later old-game edit or an erase must never silently resurrect progress.
3. Implement one [save API](SAVE-SPEC.md) adapter and a tested browser or legacy-host path. Define semantics for shared links and older schemas. Exercise acknowledgments, checkpoints, queue draining, rapid resume, no space and stale tokens.
4. Check the exact same package through local install, shop preview and update on both hosts. Run the [native matrix](save-checks.md) with each game, including different slot positions, replay, unexported divergence, controller inspection, desktop confirmations, history and rollback. Attach a testable transfer guide and a concise migration warning.
5. Keep release work separate. Prepare version changes, digests, release notes and catalog edits only after game and host reviews. Recheck every pin, use the same tested game bytes, and coordinate the host, game, catalog and eventual website changes. Current work changes no public listing, support claim, channel or repository visibility.

## Website advisory for a later review

Describe each game's actual support and minimum compatible host. Show controller browsing, desktop-only actions, adoption, backup exclusions, gallery privacy, uninstalled games and recovery. Distinguish independent slots from linked books. Link the author guide and version policy. Use screenshots of synthetic profiles. Hold public claims until each host and game has its own evidence. Website timing remains independent of technical checks.
