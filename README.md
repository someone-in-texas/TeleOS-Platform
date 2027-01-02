# TeleOS Platform

[TeleOS website](https://teleos.games/) · [TeleOS for Mac](https://github.com/someone-in-texas/TeleOS-for-Mac) · [TeleOS Universal](https://github.com/someone-in-texas/TeleOS-Universal)

TeleOS turns a computer into a living-room game console. **Platform** is where contributors define what a game can expect on every edition, from the first button press to loading a save on another computer.

## Want to play or make a game?

Choose the edition for the computer you’ll play on. Each one includes a guide for making your first game.

| Your computer | Play | Create |
| --- | --- | --- |
| Mac | [Install TeleOS for Mac](https://github.com/someone-in-texas/TeleOS-for-Mac#how-to-install) | [Make your first game](https://github.com/someone-in-texas/TeleOS-for-Mac#make-your-first-game) |
| Windows or Linux PC | [Try TeleOS Universal](https://github.com/someone-in-texas/TeleOS-Universal#how-to-install) | [Make a game with Universal](https://github.com/someone-in-texas/TeleOS-Universal#make-your-first-game) |

**TeleOS for Mac** is the recommended Mac edition. **Universal** is a development preview for x64 and ARM64 PCs.

Use the [installation guide](INSTALL.md) for first-time setup or the [update and recovery guide](UPDATE.md) to preserve an existing library.

For a quick playtest or a longer review, use the [optional game-testing guide](docs/agent-game-testing.md). Both editions include a local copy. One console checkout is enough. Players and game creators can skip Platform, the website, the Game Gallery repository and the other edition. Visit [teleos.games](https://teleos.games/) for guides or [browse the games](https://teleos.games/game-gallery/).

[Comet Run](https://github.com/someone-in-texas/Comet-Run-for-TeleOS) comes with both editions. [TeleOS 3.0.4](docs/bundles.md#default-game-selection) includes Game Gallery 1.2.12 and installs Comet Run 5.1.0 or a newer compatible release in `MyCartridges`, where players can manage it like other games.

## Customizing TeleOS or contributing?

See [what’s changed](CHANGELOG.md) and review the [current compatibility checks](parity/README.md#candidate-evidence).

| I want to… | Start here |
| --- | --- |
| Change a menu, add an OS feature or fix a controller | The relevant [Mac](https://github.com/someone-in-texas/TeleOS-for-Mac) or [Universal](https://github.com/someone-in-texas/TeleOS-Universal) source and its contributor instructions |
| Move a listed game to a new repository or folder | [Source Moves specification 1](docs/SOURCE-MOVES.md) |
| Change how both editions handle a game or save | [Shared contracts](contract/), [Universal Saves](docs/SAVE-SPEC.md) and [Settings](docs/settings.md) |
| Build a custom selection of games or profiles | [Bundle guide](docs/bundles.md) |
| Reproduce a compatibility problem | [Dashboard](parity/README.md), [test evidence](docs/parity.md) and [preview status](docs/universal-progress.md#preview-status) |
| Decide whether a Boot change needs a new ISO | [Boot review and offline comparison](release/boot-images.md) |
| Improve the website or player guides | [TeleOS Website](https://github.com/someone-in-texas/TeleOS-Website) and the [site comparison guide](docs/website.md) |

## Working on TeleOS core

Start with [helping develop TeleOS](docs/agent-console-development.md) and the [working agreement](AGENTS.md). TeleOS for Mac defines the reference behavior. The [pin](reference/pin.json) identifies the reviewed public source and release. Connect other checkouts only for the work that needs them using the [workspace guide](docs/workspace.md).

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
