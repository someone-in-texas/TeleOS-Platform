# TeleOS Platform

**Development tools for contributors working on the TeleOS console itself.** Platform tracks how the Mac and Universal editions handle the same games, controllers and shops.

## Want to play or make a game?

Start with [TeleOS](https://teleos.games/) or go straight to your edition.

- **On macOS**, [TeleOS for Mac](https://github.com/someone-in-texas/TeleOS-for-Mac#how-to-install) is the official, recommended edition. Its [first game guide](https://github.com/someone-in-texas/TeleOS-for-Mac#make-your-first-game) starts from the same checkout.
- **On Windows or Linux**, [TeleOS Universal](https://github.com/someone-in-texas/TeleOS-Universal#how-to-install) is a **development preview**. You can try it from source with the included Signal Bench game. Both x64 and ARM64 still need testing on physical PCs.

Players, game creators and agents helping them can skip this repository. Use the chosen edition and, for game development, the game's own folder. You don't need a second console checkout or copies of Platform, the website or the Game Gallery.

## Working on TeleOS core

Start with the [compatibility dashboard](parity/README.md) to find a behavior or the [workspace guide](docs/workspace.md) to connect a checkout. The [preview status](docs/universal-progress.md#preview-status) separates recent changes from results on specific machines. TeleOS for Mac defines the current behavior. The [pin](reference/pin.json) records the reviewed public revision and its release separately.

Use Git and Python 3.9+ with the standard library. Run commands at the repository root. On Windows substitute `py -3` for `python3`.

```sh
python3 teleos.py parity
python3 teleos.py parity --id WEB-01
python3 teleos.py doctor
python3 teleos.py doctor --share
python3 teleos.py release
python3 teleos.py site
python3 teleos.py bundle stage --profile fork
python3 teleos.py verify
```

These operations work offline. For local integration copy [workspace.example.json](workspace.example.json) to `workspace.local.json`, remove entries you do not use and adjust paths. The [workspace guide](docs/workspace.md) explains identity checks, optional working copies and isolation.

`verify` checks the pin, dashboard, release record, local links and exclusions, runs `python3 -m unittest discover -s tests` and exercises the diagnostic if Node.js 22.12+ is available. With committed Mac, Gallery and Universal checkouts configured, run `python3 teleos.py verify --integration` to add source and contract comparison, repeat official staging in disposable storage and test the committed Mac bridge with Node. Neither mode contacts the website.

The [Settings action map](docs/settings.md) describes the two-pane screen under review and the shared input cases. The dashboard continues to describe the pinned Mac release.

For Universal Saves development, read [specification 1](docs/SAVE-SPEC.md), the [transfer guide](docs/save-data.md), the [verification matrix](docs/save-checks.md) and the [Gallery compatibility notes](docs/gallery-saves.md). Use Node.js 24 for the save conformance suite. Keep earlier generations and their fixtures working as the spec evolves.

See the [source snapshots](reference/README.md), [gaps](reference/gaps.md) and [test evidence rules](docs/parity.md). With official public references configured, run `python3 teleos.py reference --gallery` to verify committed bytes and evidence paths.

[Bundle guide](docs/bundles.md) covers fresh output names, forks, local overrides and the official Mac selection. The [compatibility suite](docs/compatibility-suite.md) adds an optional Node.js diagnostic.

See [release coordination](release/README.md) for the recorded releases, target evidence and public readiness review. The separate [website report](docs/website.md) is always advisory.

See [foundation verification](docs/foundation-verification.md) and the [Universal development checkpoint](docs/universal-progress.md) for reproducible tests, partial evidence and remaining hardware checks. The [implementation prompt](docs/next/01-universal-parity.md) sequences the Universal parity work and defines the evidence needed for each slice.
