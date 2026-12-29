# TeleOS Universal Saves · specification 1

Development implementation for review. A cartridge opts in once to save progress on either host. A player moves an offline copy and decides what goes into play. There is no account, background transfer or automatic conflict winner. This document specifies behavior independently of the console release number.

Start with the [player guide](save-data.md), [versioned contract](../contract/saves/v1/) and [compatibility checks](save-checks.md). The [Gallery compatibility notes](gallery-saves.md) distinguish local adapters from published cartridges.

## Compatibility promise

Keep every adopted spec generation working indefinitely, including its declarations, validator dialect, semantics, bridge, reader, writer, canonical vectors and tests. A game that never ships another update must be able to launch, read, write, checkpoint and exchange its original format on later hosts. Never force a game update to retain these abilities. This promise is a requirement for future hosts. It does not grant an older host knowledge of a future format.

| Layer | Spec 1 | Rule for changes |
| --- | --- | --- |
| Cartridge XML and TeleOS bridge | 1 and 1 | Opt-in extension. Existing cartridges retain their storage and existing bridge. |
| Save API and validator dialect | `api="1"` | Dispatch by declared API, expose its exact frozen surface. Introduce a separate handler for incompatible semantics. |
| Portable save | `teleos.save` version 2 | Route by format and version. Change the number for new fields, meaning, encoding, identity or hash rules. Never reinterpret an older envelope. |
| Library backup and gallery | `teleos.backup` 1 and `teleos.gallery` 1 | Independent readers. A set lists complete files with their own version checks. |
| Game payload | positive integer per cartridge ID | Bump for any change an older reader could drop, reject or misread. Keep cosmetic releases on the same schema. Never recycle a number or infer it from the game release. |
| Local catalog | private format 1 | Keep scope, durable receipts, archive and migration state local. Internal implementation changes must preserve the public contracts. |

Keep `contract/saves/v1` and its frozen fixtures when adding a v2 alongside it. Run every generation's suite on both hosts and test an unchanged game from each generation before accepting a new one. Do not route by highest available API. Unrecognized future formats, incomplete conversions, incompatible models and unsupported declarations fail closed. Leave the original bytes available. A failed managed open must never present an empty replacement or silently resume a pre-cutover store.

### Authoring

**Use Universal Saves by default for games with durable player progress.** Select one model and declare it once under `cartridge`. These examples belong to different games.

```xml
<portableSaves api="1" model="independent" slots="6" schema="1" validator="validators/pilot-v1.json"/>
```

An independent game has 1–32 slots. Each is one complete campaign. Use an empty slot for a second playable copy. The position may differ between consoles.

```xml
<portableSaves api="1" model="shared" slots="1" schema="1" validator="validators/book-v1.json"/>
```

A shared game has one logical slot. Carry every linked player, unlock, score and reference in one book. Preserve player IDs and validate cross-references together. Never split a shared book into player saves. Leave device choices, input bindings, credentials, logs, caches and unrelated statistics local.

The validator is a self-contained UTF-8 JSON asset below the runtime root. Include it in the installed game and shop preview. Resolve the same confined regular asset at validation and use. Invalid declarations, missing validators and unreadable progress must remain visible as errors.

Use the closed subset in [SaveValidator](../contract/saves/v1/SaveValidator.js). Limit input to 128 KiB, 32 levels and 4,096 schema nodes. Require an explicit `type` on each node. Pair one type with `null` for nullable values. Objects require `properties` and `additionalProperties: false`, with optional `required`. Arrays require `items` and `maxItems`. Strings require `maxLength`. Both support corresponding minima. Numbers and integers support `minimum` and `maximum`. Use `enum` and `const` only within the supported subset. No references, executable validators, regular expressions or network. Project variable dictionaries into bounded sorted records and reject duplicate or dangling IDs in game logic.

Examples include [one campaign](../contract/saves/v1/fixtures/one-v1.json), [a book](../contract/saves/v1/fixtures/book-v1.json) and [six pilots](../contract/saves/v1/fixtures/pilot-v1.json). Every game must still check its own invariants before using loaded data. Preserve unreadable slots.

### API 1

Detect `window.TeleOS?.saves?.version === 1` in the game main frame. Only the host determines the profile, installation, game ID, origin and document session. Bind every request to the live document. Deny subframes, developer logs, navigated documents and stale sessions. Game code has no path, cross-game, import, export, history or confirmation authority.

| Frozen member | Contract |
| --- | --- |
| `version`, `model`, `capacity`, `schema` | Read-only API generation, model, number of one-based slots and game payload schema. |
| `await saves.list()` | Ordered descriptors `{slot,status,token,label,savedAt}`. Status is `ready`, `empty`, `damaged` or `unsupported`. Only `empty` permits creation. |
| `await saves.read(slot)` | Detached `{token,entry}`. Only an empty slot returns `entry: null`. |
| `await saves.write({slot,token,label,payload})` | Returns `{token,saveId,savedAt}` after durable commit. The host creates or preserves identity and computes ancestry. |
| `await saves.erase({slot,token})` | Requests a separate native, desktop-only confirmation. On consent and recheck, retire the identity, archive the outgoing version and return the empty descriptor. |
| `saves.setCheckpointProvider(fn)` | Register a synchronous function returning a pending write object or `null`. Pass `null` to unregister. Never perform I/O in the callback. |

Keep a single persistence layer. Serialize writes per file, snapshot game state when enqueueing and carry acknowledgments forward only for that same file. Never retry a stale write against a new occupant. Show failure and keep the last good copy. Explicit saves must await acknowledgment. Observe `error.code` including `STALE`, `BUSY`, `INVALID`, `UNSUPPORTED`, `QUOTA`, `CANCELLED` and `IO`. A missing capability on a legacy host can use an existing browser route. A rejection on a capable host must stay visible. Only a specific first-time adoption cancellation can select the unchanged legacy route.

Save during play. On Home or close, freeze input, request one synchronous final snapshot, drain earlier accepted writes and reject unrelated late messages. A checkpoint may advance over its own acknowledged token chain only. Keep the lock through suspension. Reuse the drained state on close from suspension. Refresh tokens before further edits on resume. Retain a warning and the last confirmed progress after a crash or missed checkpoint. Never rely on `pagehide` to finish an asynchronous write.

### Legacy and payload evolution

Read only allowlisted keys for the game being opened, in its original storage origin. Inventory twice and bind the decision to the exact installation, catalog generation, source copies and validated proposals. A read error differs from an absent key. Abort on changed input, failure or cancellation. Atomically adopt all eligible files once and leave the original keys untouched. Never resurrect a retired ID or start over on a downgrade.

In TeleOS 3.0.1 the host can do this automatically for Comet Run and the four schema 1 adapters below. The game must have no catalog in this profile, at least one readable file and a valid proposal or pilot for every nonempty slot. A damaged companion copy requires review even if a fallback works. After a successful automatic commit, show a brief count of imported saves without taking input or leaving full screen. Keep the receipt private to the host. Empty inventories and unchanged launches need no notice.

Use windowed desktop review with **Cancel** selected for damaged or unsupported data, later changes to original files and a change of installation source. Identify the affected slots and explain what continuing will do. On initial adoption reserve unreadable slots. After adoption, preserve readable edits as pinned copies in Save History and keep active saves intact. Only an explicit initial cancellation can leave the game using its original files. A full-screen restriction never implies cancellation. Manual imports, restore and erasure keep their own confirmation rules.

Comet Run adopts only `comet.pilot.1.1` through `comet.pilot.1.6`. `comet.lastPilot`, `record` and `comet.race.*` stay local. The pilot includes campaign state, historical course order, sparse progress, Hangar, ghosts and the mid-flight layout. Unrecognized circuit versions stay protected. Games without an adapter keep their own saves. Never scan arbitrary web storage or treat custom game exports as TeleOS packages.

### Cartridge migration declaration

The optional [`teleos-save-migration.json` version 1 declaration and decoder](save-migration.md) is available in TeleOS 3.0.2. The closed JSON grammar is checked by the [offline reader](../contract/validators.py) and [runtime validator](../contract/saves/v1/SaveValidator.js). It adds no save API member. The game supplies the ordered recovery sets, size and version ceilings, optional receipt keys and decoder. A declaration replaces the older fallback in full. Only the game main document receives the synchronous event. Neither imports nor Settings execute cartridge code.

Review every new declared transfer in a window with Cancel first, even when all originals are readable. Show the selected key, destination, label, protected entries and conflicts. Bind the decision to the installation, catalog generation, ordered source and receipt digests, chosen copy, status, label and validated payload. A missing decoder, changed input or failed read cannot commit. Revalidate before the atomic transaction. Keep the original keys read-only.

Track adoption by installation, slot, ordered source keys and input digest separately from import receipts. Recognize the matching positional receipt from older releases. A prior catalog never becomes a clean first adoption. Preserve active saves and reserve changed readable copies in pinned History. A lost acknowledgement, erasure or replay of an older accepted input cannot silently place it back in play. Roll back progress and receipt together on failure.

### Reviewed adoption adapters

The following schema 1 releases shipped before the declaration. [Frozen compatibility rules](../contract/saves/v1/SaveLegacy.js) preserve their approved recovery sets, pilot conversion, import checks, labels and privacy notices. Keep new games out of this list. For these old packages only, the host defines the ordered key names, reads the existing origin, checks each raw string with the strict JSON decoder and compares every copy and the proposed payload across both passes. Unknown or unreadable data stays protected. Never execute a game decoder in Settings or when previewing an import.

| Cartridge | Original recovery sets | Selection and validation |
| --- | --- | --- |
| `games.splitstone` | `splitstone.campaign.v2.N` and its `.good` copy for N from 1 through 6 | Prefer the first valid campaign. Preserve the actual party, XP, world and puzzle state. |
| `games.soccer-breaker` | `games.soccer-breaker.book.0` and `.1` | Select the greatest valid local revision. Protect a future format or room. Transfer the complete linked club. Validate active owners, award recipients, retired score credits, room identities, map dimensions, moving positions and checkpoints. Keep preferences local. |
| `games.lantern-isles` | `lantern-isles.NAME`, `.bak` and `.tmp` for willow, alder and birch, then `lantern-isles.mindfulness.NAME` for each | Journeys occupy 1–3, calendars 4–6. Each calendar is a separate identity. Validate dates and activity IDs. Restrict all placement, return and restore paths to the matching kind. |
| `games.sustain` | `sustain.story` and `sustain.first` | One cassette carries a current walk and an optional first completed recording. Preserve music, traces and timing. An invalid component protects the cassette. |

The existing main-frame decoder event is also used by the declared path. The [cartridge migration guide](save-migration.md) specifies the input states, proposal fields and receipt behavior. New games without old progress need only the save declaration and normal API.

Independent files are normally interchangeable. The Lantern Isles schema explicitly distinguishes journey and calendar payloads. A forged placement or a cross-kind identity is invalid. Export Selected can include a calendar without a journey. Back Up All Saves includes all eligible active calendars and warns about private activity dates. Never attach device preferences to a portable calendar.

### Payload evolution

For a different payload schema, require a complete deterministic chain for the exact game ID. Validate the source, every converted copy and the destination within the same budgets. Never execute cartridge code in preview. Missing steps, a future schema, a changed model or unavailable validator preserve the original and block activation. Retain files beyond a reduced capacity for backup. Re-enabling those slots must reveal their previous contents.

## Exchange 2

The exact shapes are in [exchange-2.schema.json](../contract/saves/v1/exchange-2.schema.json). Each `.teleos-save` file contains one closed object with `format` equal to `teleos.save`, `version` equal to 2, `cartridgeId`, `model`, `entries` and `sha256`. Bind ID and model to the reviewed cartridge. Writers order entries by ascending source slot. Readers handle reordered entries and conflicts across the entire selection. Independent packages carry 1–32 entries. Shared packages contain one entry at slot 1.

| Entry field | Constraint |
| --- | --- |
| `saveId` | Canonical lowercase random UUID v4, stable across placements. Only one active occurrence per game and profile. |
| `slot` | One-based source location. Never an instruction to replace that destination. |
| `label`, `gameVersion` | `null` or nonblank display strings up to 64 and 32 Unicode scalars respectively. Reject control and direction overrides. |
| `savedAt` | `null` or UTC with millisecond precision in `YYYY-MM-DDTHH:mm:ss.sssZ` form. Display only. |
| `schema`, `payload` | Positive 31-bit integer and a complete object valid for that game and schema. |
| `base`, `lineage`, `revisionId` | Starting revision or `null`, up to 64 prior state fingerprints in chronological order and the recomputed head digest. A non-null base requires 64 fingerprints. |

Use strict UTF-8 without a BOM. Reject duplicate decoded keys before constructing a map, invalid Unicode and noncharacters, extra fields or trailing values, unsafe integers, nonfinite values and underflow to zero. Decode keys without Unicode normalization. Bound the raw and canonical package at 16 MiB and canonical payload at 8 MiB. Limit nesting to 32, value count to 2,000,000, keys to 256 UTF-8 bytes and strings to 1 MiB. Preserve positional nulls from sparse arrays. Reserve space for the complete lineage when admitting a write.

Define `H(x)` as lowercase hexadecimal SHA-256 of the UTF-8 bytes of RFC 8785 canonical JSON. Sort object keys by UTF-16 code units. Use ECMAScript number and string encoding, including zero for negative zero. The reference [codec](../contract/saves/v1/SaveCodec.js) shares this implementation across engines.

```text
sha256      = H(root with only sha256 omitted)
state       = H([cartridgeId, schema, payload])
revision(p, s) = H(["teleos.revision", 2, cartridgeId, model, saveId, p, s])
```

Start the parent at `base`. For each fingerprint in `lineage`, advance to `revision(parent, fingerprint)`. Compare `revision(parent, state)` with `revisionId`. Reject cycles, malformed ancestry and checksum mismatches before preview. A local slot or timestamp change affects the envelope checksum while leaving the revision intact. Digests detect corruption. They cannot establish authorship or prevent editing.

Seal exported and accepted heads. Ordinary writes are durable and update the working revision against the last sealed head. Do not append a history item per autosave. On a new sealed state append the prior state and, at overflow, fold the oldest fingerprint into `base` with the same revision function. Compare against current unexported progress too. Missing lineage means uncertainty. Never choose progress by clock, name, score or device label. Reject the draft version 1 envelope, which lacks verifiable parent links.

## Activation, archive and recovery

Validate the entire file, compare on detached data and resolve competing assignments together. Show local and incoming summaries and the exact destination. Default to keeping current progress until a fresh desktop confirmation. Keep controllers available for all information.

| Situation | Available choice |
| --- | --- |
| Exact replay or already accepted copy | No change. Preserve local placement. |
| New independent ID | Add to an empty file or archive. Ask when the preferred slot is disputed, full or ambiguous. |
| Proven continuation of the local working head | Update the same local file, even with every file occupied. Archive the displaced version. |
| Same ID, different branches | Keep current, archive incoming, fork to a free file, or explicitly activate a reviewed sibling while preserving the outgoing version. |
| Older, retired or missing proof | Protect current play. Offer only applicable archive or new-identity copy choices. |
| A second, unrelated shared book | Keep or archive it, or explicitly switch the whole book with outgoing recovery. Never combine players. |

Use a private per-profile catalog with immutable validated payloads. Close the target game first, including a suspended game. Bind the reviewed plan to the profile, installation, manifest, input digest, catalog generation, active revisions, reservations and tokens, including empty ones. Recheck space and every guard on commit. In one serialized transaction preserve outgoing data, change the active version, update tokens, receipts and retirement state and record the operation. Verify durability before pruning. Refuse the change if preservation fails. After an interrupted acknowledgment reopen and compare before retrying. Receipts survive moves, forks, cleanup and deletion.

Keep the newest ten unpinned recovery versions per identity by local archive sequence. Pins sit outside the ten. Show projected expirations before proceeding. History supports export, restore, copy into a free independent slot, whole-book switch and explicit cleanup. Restoring a retired independent file creates a fresh ID. A restored version replacing active progress archives the outgoing state.

## Backup sets and screenshot galleries

Use a fresh destination and generated names. Never follow paths from imported data. Reject links, special files, unexpected members, path changes and partial sets. Stage privately, check lengths and digests, re-read published bytes and publish the index last. Keep sources unchanged and avoid replacing an existing export. All data is plaintext.

* A [library set](../contract/saves/v1/collection-1.schema.json) is a `.teleos-backup` directory. Its closed `index.json` carries `format` equal to `teleos.backup`, `version` 1, `members`, `excluded` and `sha256`. Use the same canonical checksum rule. Each member gives `cartridgeId`, exact `bytes` and raw-file `sha256`. Use `000001.teleos-save` onward. Limit the index to 256 KiB, 512 members and 2 GiB overall. Exclusions pair each cartridge ID with `busy`, `unavailable`, `damaged`, `unsupported`, `game-managed` or `failed`. Bulk backup covers eligible active progress. Export historical versions separately. Verify every member before offering any change. Review each game's complete group independently. On interruption, reimport the set, skip accepted work and finish the remaining games.
* A [gallery set](../contract/saves/v1/gallery-1.schema.json) is a separate `.teleos-gallery` directory. Its closed `index.json` carries `format` equal to `teleos.gallery`, `version` 1, `members` and `sha256`. Each member gives a unique screenshot UUID `id`, exact `bytes` and raw-file `sha256` for `000001.png` onward. Limit the index to 1 MiB, members to 4,096, each PNG to 220,000,000 bytes and member data to 16 GiB. Verify photo metadata and bytes. Add new IDs only. Report duplicates and conflicting bytes for existing IDs separately. Never overwrite a local screenshot. Keep gallery deletion separate from save history.

Storage views group TeleOS Photo 1 files by their recorded game ID, with a separate group for console captures. Count each accepted file once, including filtered copies. Sum the original PNG byte lengths before rounding. A single-game export uses the same gallery set format as a full export. The viewer's sorting, pagination, thumbnails and confirmation state stay outside the transfer format. Before group deletion, verify the exact reviewed membership and file revisions again and leave other groups untouched.

Use the [conformance suite](../contract/saves/v1/conformance.cjs) with the [fixed vectors](../contract/saves/v1/fixtures/cases.json) as a release gate. Preserve these examples immutably. Extend future format coverage with new vectors.
