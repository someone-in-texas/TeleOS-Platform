# TeleOS Platform changes

## TeleOS 3.0.4 for Mac and the Universal development preview · 2 January 2027

- [Mac build 32](https://github.com/someone-in-texas/TeleOS-for-Mac/releases/tag/v3.0.4) and [Universal build 102](https://github.com/someone-in-texas/TeleOS-Universal/releases/tag/v3.0.4) separate [console and package checks](docs/settings.md#desktop-update-checks-in-304). Eligible copies check for TeleOS by default. A new player can enable checks for games and controllers, wait until the next upgrade or decline. Existing choices take precedence. Checks never install updates.
- The [installation guide](INSTALL.md) and [update guide](UPDATE.md) explain how to identify the right edition and protect an existing library. Universal’s normal Windows and Linux launch prepares its helper for approved sources. Its first tagged development preview includes [manual update instructions](https://teleos.games/update-help/#universal).
- Fresh desktop installations include [Game Gallery 1.2.12 and Comet Run 5.1.0](docs/bundles.md#default-game-selection). Previously installed games keep their own versions.
- See the [desktop release checks](release/desktop-updates.md) and [Universal results](docs/universal-progress.md#preview-verification). The [Boot image review](release/boot-images.md) separates testing a new image from delivering a compatible console patch. Boot stays on 3.0.3 build 7.

## TeleOS 3.0.3 for Mac and the Universal and Boot previews · 1 January 2027

[Mac build 31](https://github.com/someone-in-texas/TeleOS-for-Mac/releases/tag/v3.0.3) and [Universal preview build 100](https://github.com/someone-in-texas/TeleOS-Universal/blob/4d032580d2e138004d2326fef2a7dc3cc0ad1611/README.md) include these changes. [Boot preview build 7](https://github.com/someone-in-texas/TeleOS-Boot/blob/6b7584932164444a33f97f2d278147dbd331ef29/docs/updates.md#moving-to-boot-303) runs Universal build 101. Build a new image and try the upgrade on a copy of your VM library. Keep the old image and original volume together.

- [Source Moves 1](docs/SOURCE-MOVES.md) lets a shop explain a repository or folder change. Players decide whether to follow the listing and can review an eligible installed copy separately.
- [Game Gallery 1.2.8](docs/gallery-saves.md) restores the review path for the original Comet Run listing. Keep your subscription, refresh the Gallery and choose **Review New Source**. Other games stay available.
- In Discover, press **Up** from the first shelf to reach the top buttons. Use **X** for Wishlist and **Y** for Refresh. The shelf shows the catalog version. Enabled shop checks can run sooner after a TeleOS version upgrade.
- In **Settings → Help & About**, the [TeleOS Developer Log](docs/settings.md#teleos-developer-log) shows one release at a time, with short notes and optional details.
- See the [3.0.3 release checks](release/source-moves.md) and [desktop results](docs/universal-progress.md#preview-status) for coverage and limits.

## TeleOS 3.0.2 for Mac and the Universal development preview · 30 December 2026

- [Mac build 29](https://github.com/someone-in-texas/TeleOS-for-Mac/releases/tag/v3.0.2) and [Universal preview build 98](https://github.com/someone-in-texas/TeleOS-Universal/blob/e75cb0478c695eb25700dbf858decf135e8e0505/README.md) show the shutdown screen when you close the window or quit. From a cover on Home, press **Up**, then **A** for Power, even in full screen. The controller prompt starts on **Cancel** and explains that TeleOS will try to disconnect supported controllers.
- In Play Stats, press **A** on a date to reach the totals. Use **Left** and **Right** for Day, Month and All Time. Press **Down** to browse games or **B** to return to the date.
- Four [Game Gallery updates](docs/gallery-saves.md) use a [cartridge-defined save transfer](docs/save-migration.md). Review the source, destination and conflicts before copying progress. Originals stay in place. Later changes can go into Save History without replacing the active save.
- The [optional game testing guide](docs/agent-game-testing.md) covers short iterations and full playtests. Check where each direction moves the selection and whether a held button can dismiss a new prompt. [Contributor guidance](docs/agent-console-development.md#keep-game-rules-in-cartridges) explains how to keep game rules in cartridges.
- Universal passed every critical software check on [four virtual desktops](docs/universal-progress.md#preview-status), including all 16 save transfer routes. Physical device checks remain open.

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
