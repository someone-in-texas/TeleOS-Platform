# TeleOS Platform changes

## TeleOS 3.0.1 for Mac and the Universal development preview · 29 December 2026

- [Mac build 27](https://github.com/someone-in-texas/TeleOS-for-Mac/releases/tag/v3.0.1) and [Universal preview build 96](https://github.com/someone-in-texas/TeleOS-Universal/tree/d186f664f7f6072b14ad9746290ffa98a8674098) install [Comet Run 5.0.0](https://github.com/someone-in-texas/Comet-Run-for-TeleOS) in `MyCartridges`. A compatible newer release can ship independently. Both installers keep the same [offline copy](docs/bundles.md#default-game-selection).
- The Home icon, controller mappings and [six pilot slots](docs/gallery-saves.md) carry over. Remove the game from the library or reinstall it through the Game Gallery.
- Open a supported game with older saves to [bring progress into Save Data](docs/save-data.md#older-games-and-rollback). A clean first import shows a checkmark and keeps the originals. When progress needs review, the window explains which files need attention and starts on Cancel.
- Universal now asks for the same [contributor confirmation](docs/agent-console-development.md) as Mac. New checkouts start with contributor mode off.
- Universal build 96 passed every critical software check on the four [Windows and Linux virtual desktops](docs/universal-progress.md#preview-status), including all 16 save transfers. The [dashboard](parity/README.md#candidate-evidence) lists the remaining hardware checks.

## TeleOS 3.0 for Mac and the Universal development preview · 27 December 2026

- [Mac 3.0.0](https://github.com/someone-in-texas/TeleOS-for-Mac/releases/tag/v3.0.0) ships with Comet Run 4.1.0. [All five games in the Gallery](docs/gallery-saves.md) support Universal Saves v1.

- **Build 91** passed every critical software check on Windows and Linux virtual machines for x64 and ARM64. See the [test results and hardware limitations](docs/universal-progress.md#preview-status).
- **Home** uses a [shared selection of artwork and sound](docs/bundles.md#default-home-appearance). The integration check compares both editions to the reviewed Mac files, including their notices.
- **Universal Saves v1** documents portable files, optional game data, recovery and compatibility with older games. [Start with the save contract](docs/SAVE-SPEC.md).
- **Compatibility evidence** separates the published Mac reference from new development observations. The [dashboard](parity/README.md#candidate-evidence) identifies the tested desktop, earlier attempts, reported failures and accepted results.
- **Release checks** now distinguish a development preview, stable builds and a coordinated release. [Compare the criteria](release/README.md) before reviewing a candidate. A successful test run does not publish anything.
- **Website checks** distinguish private development, public development previews and published releases. They are advisory and work with a committed site snapshot.

Platform is useful for changes to TeleOS itself. To play or build games, [choose an edition](README.md).
