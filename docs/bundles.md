# Build a resource set

Platform owns [profile schema 1](../contract/profile.schema.json) and [the staging tool](../contract/bundle.py). These commands use Python and Git only. No game, profile, catalog script or package installer runs while staging. No network access is required.

## Try a fork offline

From a clean checkout run these examples once per output name.

```sh
python3 teleos.py bundle validate --profile fork
python3 teleos.py bundle list --profile fork
python3 teleos.py bundle stage --profile fork --out sample
python3 teleos.py bundle list --profile minimal --compare out/sample/manifest.json
python3 teleos.py bundle stage --profile minimal --out pad-only
```

The [fork](../contract/profiles/fork.json) ships the original offline Signal Bench game and Test Pad controller. The [minimal profile](../contract/profiles/minimal.json) removes the game and substitutes Keys. Their fixture shop is for validation only. Each stage adds Legal/LICENSE and Legal/NOTICE plus a deterministic manifest.json with no clock, absolute paths or workstation metadata. Compare shows added, removed and changed files with old and new SHA-256. Validate and list write no bundle output.

For the official profile, configure the [verified public Mac checkout](workspace.md) first.

```sh
python3 teleos.py bundle validate
python3 teleos.py bundle list
python3 teleos.py bundle stage
```

Platform reads only the pinned public commit into a temporary export. [Production selection](../tools/bundles.py) checks the build script digest and compares the exact path set to the [reviewed profile](../contract/profiles/official.json). The set is 52 Comet Run 4.0.1 files, the Switch Pro and Wireless HORIPAD XML profiles, and 14 Gallery files including its own NOTICE. The other four catalog games are listings. Orbit Arcade is Checks-only, Examples are optional and neither ships. Mac host resources (Info.plist, Bridge.js, PNGs, icon and audio), generated checkout links and private libraries are outside the configurable set. Universal owns its runtime independently.

## Default game selection

The normal Universal build uses the official selection offline. Its `reference/mac/bundle/` contains exactly the 70 approved Mac inputs, including the two legal files. Keep this historical selection intact when updating a game.

Since 3.0.2, Universal verifies that selection, then substitutes the reviewed [Comet Run starter](https://github.com/someone-in-texas/Comet-Run-for-TeleOS/blob/main/docs/DISTRIBUTION.md) for production. Mac and Universal carry the same offline archive and installer record. Each host builds on its own. No second checkout is needed.

TeleOS 3.0.3 includes [Game Gallery 1.2.8](gallery-saves.md). A verified subscription can be newer than the included catalog. Keep the frozen comparison files intact. Both hosts check the active manifest, [source moves](SOURCE-MOVES.md), artwork, theme and revised notice. The separate recovery archive contains exact earlier catalog manifests indexed by commit and digest. A matching local subscription determines which revision to reopen. A snapshot cannot supply the player’s acceptance of a new source. Local folder bundles cannot opt into repository moves.

The 3.0.4 desktop editions pair [Game Gallery 1.2.12](https://github.com/someone-in-texas/TeleOS-Game-Gallery/tree/1b7994e8e41a737829f1e857ecdd30cd6f380696) with the [Comet Run 5.1.0 starter](https://github.com/someone-in-texas/Comet-Run-for-TeleOS/tree/bdea7440bc73122929ba80ed659dadbc21ddc281). The catalog controls the two Discover listings. The installer index controls the online check. The offline archive supplies 115 files, including the game’s license and media notice. Check all three [before distribution](../release/README.md#check-the-independent-starter).

On first setup the host looks for the highest newer release compatible with its TeleOS version. It checks repository identity, package size, SHA-256, paths and cartridge metadata before installing. If that fails, the verified local package works offline. The game has one Home entry in `MyCartridges`. Existing projects and [pilot data](gallery-saves.md) take priority. Test both an upgrade from the former `Cartridges` layout and a clean install. Remove the game, restart, then reinstall from the Game Gallery. A restart must respect removal. Other Gallery titles remain individual downloads.

For console development, offer the [Signal Bench check](agent-console-development.md#try-signal-bench) in a separate development copy. The test cartridge and Test Pad stay out of the normal player selection. Launching a different build does not authorize any install, migration or deletion.

## Default Home appearance

The [Home selection](../contract/home.json) defines the official presentation for both editions. Standard Universal builds use the same Twilight sky, controller mark, Night Window loop and six menu sounds as the pinned Mac build. Universal carries the reviewed files in `reference/mac/home/` with the matching license and media notice. A clean checkout can build this view offline. Players keep their sound, motion and contrast preferences.

Home belongs to the host. Switching between Signal Bench and Comet Run does not change the look, and switching the look does not change a game manifest, library or save. Universal's `--plain` option selects the diagnostic background without the media. Explicit developer profiles keep that view unless given `--theme`. Neither mode obtains content from another installation.

For a new selection, review the Mac artwork and audio, notices and source revision together. `python3 teleos.py verify` checks the selection offline. `python3 teleos.py verify --integration` also compares every committed file in Universal with its hash and checks the Mac source blobs. Repeat the visual and accessibility checks on each desktop. Matching resource bytes alone cannot establish that a renderer drew the right thing.

## Define a selection

Copy a profile to a new ignored `*.local.json` at the project root. The default is the official selection. An explicit `--profile FILE` selects one complete replacement, including an ignored local override. There is no implicit merge, local auto-discovery or default inheritance. Keep only desired items, append new items or replace an item and remove unused notices. For example, to add Keys to the fork append the one resource from the minimal example. An intentionally empty pair of arrays ships no optional content.

Each resource declares a stable ID, package kind, version (or `unversioned` for a cartridge without a version), named root, relative source folder, immediate destination under Cartridges, Controllers or Shops, referenced notices and **every** allowed relative filename with SHA-256. Each notice has a license or notice file source and distinct Legal destination with a digest. Review exact bytes and rights before recording digests. Use `python3 -c "import hashlib, pathlib, sys; print(hashlib.sha256(pathlib.Path(sys.argv[1]).read_bytes()).hexdigest())" FILE` on an individual reviewed file. Keep trackable fork profiles independent of private paths.

- `fixtures` is built in. Platform reserves `mac` for the controlled export. Use `--root custom=".local/inputs/Reviewed Files"` for a resource labeled `custom`, or give another explicit clean export outside working checkouts. Never use a personal library or draft. Root options bind locations only. A profile cannot choose an absolute input or output path.
- Treat package folders as closed sets. Include only approved files and no empty extra directories, Git metadata, links, private state, caches, credentials, unrelated build output or unknown file types. An explicitly pinned web root such as `dist/` inside a cartridge is allowed. A build directory cannot serve as the input root. Components must be portable and unambiguous after case folding and normalization. The builder reads regular files once, checks paths, pins, XML, ID, version, notice references, controller collisions and simple secret indicators before writing. Human review is still necessary. Build under a trusted local account with no simultaneous editors of the inputs or output parent.
- The release validator admits a conservative subset of schema 1. It supports web cartridges with optional file-based icons and simple developer logs, standard or input-only HID XML, the exact reviewed native profiles and Gallery, and small local fixture catalogs. More complex shop listings, embedded icons, source-mapped logs or unreviewed remote shops need explicit validator work and tests. Build limits include 128 MiB per file, 512 MiB per package and 768 MiB of resources. Staging alone cannot establish media decodability, safety, rights or playability.
- A bundle can supply up to 256 controller matches in total. Vendor and category rules are distinct. A repeated rule or USB or Bluetooth identity conflicts even when one spelling uses a combining accent. A different device usage does not disambiguate the same hardware. Keep names and XML in their original spelling. Controller numbers can include signed hexadecimal values such as `0x-80`. Cartridge player counts and viewport widths use decimal digits.
- Without `--out`, the folder name is profile ID plus a manifest digest prefix. To repeat, give a fresh label beneath ignored `out/`. Existing trees are refused. Publication to the new name occurs after verification in a temporary sibling. Failed stages leave previous output and source files alone. The manifest covers every file except itself. Treat generated trees as disposable.

The reader checks each file against the 128 MiB ceiling before opening it. It reads the observed length, checks for an extra byte and verifies the approved digest. A tiny manifest needs only a small read. An input that grows or shrinks during the read stops staging.

## Preview a developer selection

For Universal, run the following commands in a trusted Universal checkout. See `docs/development.md` there for Node.js and Python requirements and `docs/resources.md` for the profile commands and source roots.

```sh
npm run build -- all --profile minimal
npm run console:smoke -- --profile minimal
```

The first command builds all target payloads with only the Keys profile. The second opens Home on the current desktop in temporary storage. It checks Add Game, plays a disposable sample and returns to an empty library.

For a custom selection, put a reviewed `NAME.local.json` at the Universal checkout root. Supply approved exports with `--root NAME=PATH` as needed. The developer console builds from those files and keeps separate storage per manifest digest. A changed profile does not give a game access to an earlier selection's library. The ordinary `--bundle` option continues to check exact approved staged manifests. Keep custom preview profiles out of installations and release checks.

## Distribution

Keep the [source license](../LICENSE), [Mac media notice](../reference/mac/2.1.0/NOTICE) and [Gallery terms](https://github.com/someone-in-texas/TeleOS-Game-Gallery/blob/b787ae33de420c4ab0c47ee071278cb2bbbc7076/NOTICE) with covered material. Check the [commercial guidance](https://github.com/someone-in-texas/TeleOS-for-Mac/blob/fc3e814f16f52e65c06a2c87944fab8f150630aa/COMMERCIAL-USE.md). Music, images and marks have separate conditions. Check the specific permission for bundled Gallery previews before distribution. Do not redistribute a game from its listing, imply official endorsement or turn media into a standalone library. No generated game assets belong in these repositories.

Keep the game’s own `LICENSE` and [media notice](https://github.com/someone-in-texas/Comet-Run-for-TeleOS/blob/main/NOTICE) in the starter package. When refreshing the offline copy, compare the game commit, version, byte count and SHA-256 in both consoles with the same entry in the installer index. Check that the Game Gallery points to that game commit. The later commit that records the index has a different ID.

Universal consumes a checksum-locked snapshot of the contract, profiles and tiny fixtures. Compare all files and update the lock after each reviewed change. No shared install or network dependency is needed for the example. Preserve all current paths, IDs, origins and discovery behavior in existing installations.
