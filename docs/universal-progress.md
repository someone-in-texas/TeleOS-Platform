# Universal development checkpoint

[Compatibility dashboard](../parity/README.md) · [Reproduce the checks](#reproduce) · [Test a native desktop](#check-the-desktop-on-a-native-machine) · [Evidence limits](#evidence-limits)

**Development status.** See the [current candidate evidence](../parity/README.md#candidate-evidence) for exact revisions, software coverage and remaining hardware checks. Use [the release rules](../release/evidence.md) for the development preview, stable and exhaustive parity. The following historical reports combine observations across builds. Run `python3 teleos.py parity --id BUILD-01` for the packaging criteria, method and previous test revisions.

## Preview status

**[Universal 3.0.4 build 102](https://github.com/someone-in-texas/TeleOS-Universal/blob/85f90f4b7cd8bdd6d6c6372ee5d46ba7f1b792d2/README.md#how-to-install) · development preview · 2 January 2027.** Start with a temporary library on Windows or Linux. [Desktop update checks](settings.md#desktop-update-checks-in-304) can identify a new release without installing it. Earlier previews need a [manual upgrade](../UPDATE.md) to see future notices. The Windows and Linux source preview and the [Boot integration](../release/desktop-updates.md) have separate update paths.

### Preview verification

The [first quick run](https://github.com/someone-in-texas/TeleOS-Universal/actions/runs/53257134145) passed. The [full desktop runs](https://github.com/someone-in-texas/TeleOS-Universal/actions/runs/53258248956) then stopped on Home. Closing a panel could leave the renderer looking for a missing key. Linux also refused a shared interpreter during a test. The [correction](https://github.com/someone-in-texas/TeleOS-Universal/commit/85f90f4b7cd8bdd6d6c6372ee5d46ba7f1b792d2) guards the hidden panel, tests launch and shutdown, verifies rejection of unsafe permissions and exercises a system interpreter. The production permission checks stayed in place.

The [repeat quick run](https://github.com/someone-in-texas/TeleOS-Universal/actions/runs/53259692771) confirmed basic setup. Only the [full rerun](https://github.com/someone-in-texas/TeleOS-Universal/actions/runs/53259905088) on the corrected revision contributes to the current [preview review](../release/review.json). Each Windows desktop passed 1,309 tests and each Linux desktop passed 1,310. Each also passed 17 disposable Git tests. The checks included fresh source setup, Comet Run, Signal Bench, the packaged console, simulated controllers and separate and combined helper sessions.

Each recipient imported the [synthetic pilot](save-checks.md) produced on each of the four desktops, including itself. All 16 routes preserved the expected bytes and identity. The Linux transfer jobs ran on Ubuntu 24.04 without launching the console.

| Virtual desktop | Tier 1 | Tier 2 |
| --- | --- | --- |
| Windows Server 2025 x64 | 119/119 | 24/27 |
| Windows 11 ARM64 | 119/119 | 24/27 |
| Ubuntu 22.04 x64 on X11 | 118/118 | 23/27 |
| Ubuntu 22.04 ARM64 on X11 | 118/118 | 23/27 |

Both X11 desktops verified the Canvas fallback and video playback. WebGL 2 was unavailable for the shader check. Windows Server does not establish Windows 11 x64 behavior. All four still need comparisons across window sizes, a native menu comparison and a complete keyboard walkthrough. Physical input, assistive technology, audio, display, graphics and power checks remain open. See the [desktop release checks](../release/desktop-updates.md) and [instructions for reporting results](https://github.com/someone-in-texas/TeleOS-Universal/blob/85f90f4b7cd8bdd6d6c6372ee5d46ba7f1b792d2/docs/testing.md).

### 3.0.3 preview

**[Universal 3.0.3 build 100](https://github.com/someone-in-texas/TeleOS-Universal/blob/4d032580d2e138004d2326fef2a7dc3cc0ad1611/README.md#how-to-install) · development preview · 1 January 2027.** Both editions include [Comet Run](bundles.md#default-game-selection) and [Game Gallery 1.2.8](gallery-saves.md). A player with an older subscription can [review a game’s new source](SOURCE-MOVES.md) and keep using the rest of the shop. Changing the update source for an installation takes another decision.

In Discover, press Up on the first shelf or first row of listing actions for shop options. The footer shows the catalog version and controller shortcuts. Enabled checks can run sooner after a TeleOS upgrade. The [TeleOS Developer Log](settings.md#teleos-developer-log) lists changes by release.

#### Build 100 verification

The [quick run](https://github.com/someone-in-texas/TeleOS-Universal/actions/runs/53174426703) established setup on four virtual desktops. Only the [full run](https://github.com/someone-in-texas/TeleOS-Universal/actions/runs/53174739051) counts toward the [preview requirements](../release/evidence.md). Each desktop passed 1,224 tests and 17 disposable Git checks. The runs exercised a clean install, the starter, the packaged console, simulated controllers, Discover and interrupted updates. All four imported and verified all four [synthetic pilots](save-checks.md), including their own, covering 16 transfer routes.

| Virtual desktop | Tier 1 | Tier 2 |
| --- | --- | --- |
| Windows Server 2025 x64 | 119/119 | 24/27 |
| Windows 11 ARM64 | 119/119 | 24/27 |
| Ubuntu 22.04 x64 on X11 | 118/118 | 23/27 |
| Ubuntu 22.04 ARM64 on X11 | 118/118 | 23/27 |

All four still need visual comparisons across window sizes, a native menu comparison and a complete keyboard walkthrough. The Linux virtual displays verified the Canvas fallback and video playback but lacked WebGL 2 for the shader check. The Linux transfer jobs used Ubuntu 24.04 without launching the desktop. Windows Server cannot establish Windows 11 x64 behavior. Physical controllers, assistive technology, display hardware, audio and power transitions need separate testing. See [how to report a result](https://github.com/someone-in-texas/TeleOS-Universal/blob/4d032580d2e138004d2326fef2a7dc3cc0ad1611/docs/testing.md).

A signed-out update from build 98 to the [public desktop branch](https://github.com/someone-in-texas/TeleOS-Universal/actions/runs/53177199682) preserved the test library byte for byte. The Apple silicon development build reopened the original 1.2.0 Gallery history and kept the old game source protected. The separate [Boot integration](https://github.com/someone-in-texas/TeleOS-Universal/actions/runs/53177549031) uses build 101. See the [release checklist](../release/source-moves.md) for the image and library upgrade checks.

[TeleOS 3.0.3 for Mac](https://github.com/someone-in-texas/TeleOS-for-Mac/releases/tag/v3.0.3) was the official Mac release at that checkpoint. The [3.0.3 release checks](../release/source-moves.md) recorded build 31 separately from the Universal source preview. The frozen 2.1 comparison remains unchanged. There are no imported per-check Mac hardware results in this review.

### 3.0.2 preview

**[Universal 3.0.2 build 98](https://github.com/someone-in-texas/TeleOS-Universal/blob/e75cb0478c695eb25700dbf858decf135e8e0505/README.md#how-to-install) · development preview.** Both editions include [Comet Run](bundles.md#default-game-selection) and the same [Game Gallery 1.2.3 catalog](gallery-saves.md). Four updated games can request a review before copying older saves. Power works in full screen and Play Stats shows which pane has focus.

#### Build 98 verification

The [full verification run](https://github.com/someone-in-texas/TeleOS-Universal/actions/runs/52660695788) exercised the documented setup, Comet Run, Discover, [Settings](settings.md), [saves](save-checks.md) and recovery from interrupted updates. Each virtual desktop exported a synthetic pilot and verified all four exports, covering all 16 transfer routes.

| Virtual desktop | Tier 1 | Tier 2 |
| --- | --- | --- |
| Windows Server 2025 x64 | 119/119 | 24/27 |
| Windows 11 ARM64 | 119/119 | 24/27 |
| Ubuntu 22.04 x64 on X11 | 118/118 | 23/27 |
| Ubuntu 22.04 ARM64 on X11 | 118/118 | 23/27 |

All four still need visual comparisons across window sizes, a native menu comparison and a complete keyboard walkthrough. The Linux virtual displays lacked WebGL for the shader test. Ubuntu 24.04 ran the transfer checks only. If the desktop fails to start there, keep the system sandbox enabled. Windows Server cannot establish Windows 11 desktop behavior.

Real controllers, displays, power transitions, accessibility tools and audio still need hands-on testing. A separate Apple silicon development run exercised the packaged console and offline game. See [how to report a result](https://github.com/someone-in-texas/TeleOS-Universal/blob/e75cb0478c695eb25700dbf858decf135e8e0505/docs/testing.md) or [the earlier build 96 results](https://github.com/someone-in-texas/TeleOS-Platform/blob/e9a25fa1862e92288ac79e7c20d7889e03098a26/docs/universal-progress.md#preview-status).

[TeleOS 3.0.2 for Mac](https://github.com/someone-in-texas/TeleOS-for-Mac/releases/tag/v3.0.2) was the Mac reference for this preview. See the [original build 29 record](https://github.com/someone-in-texas/TeleOS-Platform/blob/8776063e87ff0fcbd94a803cc00dd4789ba4591c/release/coordination.json).

## Earlier checkpoints

The [Universal source preview](https://github.com/someone-in-texas/TeleOS-Universal/blob/42bdfd8a0a76e8fd4fe48bf947888cfde21b6fc3/README.md#how-to-install) includes changes since Build 75. Closing a panel restores focus to the relevant control. A key press, click or scroll cancels a pending controller install confirmation. Moving the pointer alone keeps it open. Play Stats avoids announcing the same totals twice after a date change.

On Apple Silicon, the [Home comparisons](https://github.com/someone-in-texas/TeleOS-Universal/blob/42bdfd8a0a76e8fd4fe48bf947888cfde21b6fc3/docs/resources.md#compare-home-input-priority) at `42bdfd8` matched the pinned Mac logic on 6,776 navigation paths, 228 single presses and 2,800 input priority decisions. The comparisons use synthetic input. They cannot establish how a physical controller or a screen reader behaves.

Build 75 had reports from Apple silicon and both Linux environments. Later diagnostics included a [combined Linux x64 timeout](linux-x64.md#combined-controller-and-shop-check) and [incomplete Windows ARM64 checks](windows-checks.md#arm64-input-sessions-and-console-checks). The next step for each primary target is a [native desktop report](#check-the-desktop-on-a-native-machine).

## Latest development reports

The counts below show how many requirements each report revisits. The full test counts appear under [Reproduce](#reproduce).

| Development build | Observations | Scope |
| --- | ---: | --- |
| [75 · 9d1248f](../parity/results/macos-arm64-9d1248f.json) | 2 | Input changes in Details and Add Game |
| [75 · Linux ARM64 guest](../parity/results/linux-arm64-9d1248f.json) | 2 | Add Game and a virtual controller on ARM64 |
| [75 · Linux x64](../parity/results/linux-x64-9d1248f.json) | 2 | Add Game and a virtual controller under translation |

<details>
<summary>Earlier development reports by build and target</summary>


| Development build | Observations | Scope |
| --- | ---: | --- |
| [3 · 1f90a2e](../parity/results/macos-arm64-1f90a2e.json) | 60 | Console, games, controls, media and offline shops |
| [4 · d770832](../parity/results/macos-arm64-d770832.json) | 23 | Desktop controls, local packages and public version checks |
| [5 · 8adcf6c](../parity/results/macos-arm64-8adcf6c.json) | 13 | Library, play history and controller behavior |
| [6 · 8fbc576](../parity/results/macos-arm64-8fbc576.json) | 4 | Standalone previews and signature checks |
| [7 · a8b35a5](../parity/results/macos-arm64-a8b35a5.json) | 5 | Catalog refresh, previews and version rules |
| [8 · 4b7c656](../parity/results/macos-arm64-4b7c656.json) | 5 | Installation, shop trust and controller approvals |
| [9 · 38a8e25](../parity/results/macos-arm64-38a8e25.json) | 10 | Shop update checks, replacement and recovery |
| [10 · dcde8fe](../parity/results/macos-arm64-dcde8fe.json) | 7 | Personal projects, player settings, notices, Git and standalone previews |
| [11 · 87b4354](../parity/results/macos-arm64-87b4354.json) | 2 | Installation review, application storage and restart checks |
| [12 · b96cab3](../parity/results/macos-arm64-b96cab3.json) | 3 | Battery status, first layout and return from a simulated secondary display |
| [13 · 617b02d](../parity/results/macos-arm64-617b02d.json) | 6 | Controller import, simulated pairing, player commands and status |
| [14 · 5593e59](../parity/results/macos-arm64-5593e59.json) | 8 | Public repository imports, direct updates, recovery and retained game data |
| [15 · f53c43d](../parity/results/macos-arm64-f53c43d.json) | 11 | Public subscriptions, Gallery removal, independent permissions and pinned updates |
| [16 · fd63daf](../parity/results/macos-arm64-fd63daf.json) | 8 | Local game discovery, individual review and independent shop folders |
| [17 · 1f52167](../parity/results/macos-arm64-1f52167.json) | 9 | Repository recommendations, preview identity, wishlist continuity and direct updates |
| [18 · 8182154](../parity/results/macos-arm64-8182154.json) | 8 | Shared games and mappings, source review, recovery and reminder continuity |
| [19 · a925823](../parity/results/macos-arm64-a925823.json) | 3 | Local Mac app assembly, strict verification and isolated launch |
| [20 · 74fc553](../parity/results/macos-arm64-74fc553.json) | 8 | Game Internet access, offline play and access changes on update |
| [21 · 183e062](../parity/results/macos-arm64-183e062.json) | 11 | Cross-engine API and Comet Run comparisons, close timeout and six pilot files |
| [22 · 79e9ec7](../parity/results/macos-arm64-79e9ec7.json) | 10 | Home, accessibility, power indicators, game menus and frame intervals |
| [23 · aa32d41](../parity/results/macos-arm64-aa32d41.json) | 5 | Capture, Gallery, filters and Mac PNG exchange |
| [24 · 4dfaa14](../parity/results/macos-arm64-4dfaa14.json) | 5 | Interrupted updates, recovery and installer restarts |
| [25 · 99f0fd3](../parity/results/macos-arm64-99f0fd3.json) | 7 | Mac page scheduling, package and installation checks |
| [25 · Linux ARM64 guest](../parity/results/linux-arm64-99f0fd3.json) | 35 | Linux kernel, software display, ext4 and virtual controllers |
| [26 · 74ec7d7](../parity/results/macos-arm64-74ec7d7.json) | 5 | First installation recovery on Apple Silicon |
| [26 · Linux ARM64 guest](../parity/results/linux-arm64-74ec7d7.json) | 5 | Recovery on ext4 with virtual controllers and desktop input |
| [26 · Linux x64](../parity/results/linux-x64-74ec7d7.json) | 21 | QEMU, Signal Bench, local Git and installation |
| [27 · e2d854b](../parity/results/macos-arm64-e2d854b.json) | 6 | Shop and controller validator comparison and storage |
| [27 · Linux x64](../parity/results/linux-x64-e2d854b.json) | 8 | Storage, Comet Run and Home under CPU translation |
| [28 · 6c7fbf0](../parity/results/macos-arm64-6c7fbf0.json) | 3 | Local request ownership, media and byte ranges against the Mac reader |
| [28 · Linux x64](../parity/results/linux-x64-6c7fbf0.json) | 19 | Desktop reports under Rosetta and two separate process setup blockers |
| [29 · 403883a](../parity/results/macos-arm64-403883a.json) | 8 | Game reader, discovery, controller versions, media and isolated updates |
| [29 · Linux x64](../parity/results/linux-x64-403883a.json) | 35 | Rosetta desktop reports, virtual controllers, installation recovery and Git |
| [30 · a97aa75](../parity/results/macos-arm64-a97aa75.json) | 6 | Game actions and history, MP4 seeking, renderer cleanup and Git |
| [30 · Linux ARM64 guest](../parity/results/linux-arm64-a97aa75.json) | 20 | Both desktop reports, library behavior, Git and relocated previews |
| [30 · Linux x64](../parity/results/linux-x64-a97aa75.json) | 3 | Both relocated previews under Rosetta for Linux |
| [31 · b8db2a8](../parity/results/macos-arm64-b8db2a8.json) | 7 | Desktop reports, viewport sizes and WebKit comparison |
| [31 · Linux ARM64 guest](../parity/results/linux-arm64-b8db2a8.json) | 24 | X11 and Wayland, stored captures and a full-screen height discrepancy |
| [31 · Linux x64](../parity/results/linux-x64-b8db2a8.json) | 19 | Expanded reports, controller hints and blocked graphics under Rosetta |
| [32 · 938f77b](../parity/results/macos-arm64-938f77b.json) | 14 | Mac comparisons for library order, history, shortcuts, power and controller reports |
| [32 · Linux ARM64 guest](../parity/results/linux-arm64-938f77b.json) | 1 | X11 full-screen captures after the menu height change |
| [33 · 7766a49](../parity/results/macos-arm64-7766a49.json) | 4 | Pinned Swift checks for repository addresses, update rules and release tags |
| [33 · Linux ARM64 guest](../parity/results/linux-arm64-7766a49.json) | 2 | GTK game selection, file input and download protection on Linux |
| [34 · 667d6a3](../parity/results/macos-arm64-667d6a3.json) | 7 | Opt-in GitHub checks, public and private installation fixtures and recovery |
| [34 · Linux ARM64 guest](../parity/results/linux-arm64-667d6a3.json) | 7 | Desktop login confirmation, separate shop checks and direct replacements on ext4 |
| [35 · 1d9d0e8](../parity/results/macos-arm64-1d9d0e8.json) | 7 | Independent setup, installed game text, photo metadata and bounded resource reads |
| [35 · Linux ARM64 guest](../parity/results/linux-arm64-1d9d0e8.json) | 8 | Starter and creator walkthroughs, native file manager and AT-SPI diagnostics |
| [35 · Linux x64](../parity/results/linux-x64-1d9d0e8.json) | 3 | Installed text, extended photo metadata and controller panel selection |
| [36 · 5406c68](../parity/results/macos-arm64-5406c68.json) | 6 | Controller and shop readers, focus, display pacing and resource profiles |
| [36 · Linux ARM64 guest](../parity/results/linux-arm64-5406c68.json) | 5 | Command-line input, Home, display recovery and resource checks |
| [36 · Linux x64](../parity/results/linux-x64-5406c68.json) | 5 | Controller report syntax, Home, display recovery and example payloads |
| [37 · 409ee00](../parity/results/macos-arm64-409ee00.json) | 4 | Focus, activation, close confirmation and overlapping screenshot notices |
| [37 · Linux ARM64 guest](../parity/results/linux-arm64-409ee00.json) | 8 | Orca speech, keyboard input, native menus, log, screenshots and Gallery |
| [37 · Linux x64](../parity/results/linux-x64-409ee00.json) | 3 | Home focus, close confirmation and screenshot notices |
| [38 · 99ad80e](../parity/results/macos-arm64-99ad80e.json) | 6 | Installed XML, controller selectors, desktop capture, profile recovery and MP4 seeks |
| [38 · Linux ARM64 guest](../parity/results/linux-arm64-99ad80e.json) | 5 | Installed games, controller and window selectors, audio capture and MP4 seeks |
| [38 · Linux x64](../parity/results/linux-x64-99ad80e.json) | 4 | Local game review, both input selectors and MP4 seeks |
| [39 · ae0eb78](../parity/results/macos-arm64-ae0eb78.json) | 8 | Home layout, Stats, screen reader captures, profile recovery, photo orders, filters and installation markers |
| [39 · Linux ARM64 guest](../parity/results/linux-arm64-ae0eb78.json) | 6 | Home, Stats, overlapping captures, installation markers and recorded audio |
| [39 · Linux x64](../parity/results/linux-x64-ae0eb78.json) | 5 | Home, Stats, overlapping captures and installation markers |
| [40 · 2224617](../parity/results/macos-arm64-2224617.json) | 16 | Home covers, the Swift shop comparison, CLI checks and rendered shop actions |
| [40 · Linux ARM64 guest](../parity/results/linux-arm64-2224617.json) | 16 | Home, validation and Discover on X11 and nested Wayland |
| [40 · Linux x64](../parity/results/linux-x64-2224617.json) | 16 | Home, catalog validation and shop checks under Rosetta for Linux |
| [41 · 2cf8c9a](../parity/results/macos-arm64-2cf8c9a.json) | 8 | Shop selector, collections, listing previews, Wishlist and motion |
| [41 · Linux ARM64 guest](../parity/results/linux-arm64-2cf8c9a.json) | 8 | Discover, source checks and saved preferences on two guest desktops |
| [41 · Linux x64](../parity/results/linux-x64-2cf8c9a.json) | 8 | Catalog checks and rendered shop controls under Rosetta for Linux |
| [42 · 45bc80e](../parity/results/macos-arm64-45bc80e.json) | 10 | Home motion, status and focus, Settings, shortcuts and shop removal |
| [42 · Linux ARM64 guest](../parity/results/linux-arm64-45bc80e.json) | 10 | Rendered Home and Settings, menu priority and shop selection in the guest |
| [42 · Linux x64](../parity/results/linux-x64-45bc80e.json) | 10 | Home and Settings, input priority and simulated removal under Rosetta for Linux |
| [43 · 6124018](../parity/results/macos-arm64-6124018.json) | 25 | Interrupted launches, controller polls, portable comparisons and authoring |
| [43 · Linux ARM64 guest](../parity/results/linux-arm64-6124018.json) | 25 | Desktop flows, local projects, recorded reference cases and recovery in a guest |
| [43 · Linux x64](../parity/results/linux-x64-6124018.json) | 25 | The same comparisons under Rosetta for Linux |
| [44 · bf15e1b](../parity/results/macos-arm64-bf15e1b.json) | 7 | Local game paths, log imports and release declarations compared with Swift |
| [44 · Linux ARM64 guest](../parity/results/linux-arm64-bf15e1b.json) | 7 | Literal filenames in Chromium and recorded reader comparisons |
| [44 · Linux x64](../parity/results/linux-x64-bf15e1b.json) | 7 | The same cases under Rosetta for Linux |
| [45 · c2561c1](../parity/results/macos-arm64-c2561c1.json) | 13 | Controller packets, shortcut conflicts, play history and pinned update review |
| [45 · Linux ARM64 guest](../parity/results/linux-arm64-c2561c1.json) | 13 | Recorded comparisons, simulated inputs and a changed channel marker |
| [45 · Linux x64](../parity/results/linux-x64-c2561c1.json) | 13 | The same checks under Rosetta for Linux |
| [46 · 867b829](../parity/results/macos-arm64-867b829.json) | 8 | Personal profiles, signed ranges, shop collection rules and dynamic controls |
| [46 · Linux ARM64 guest](../parity/results/linux-arm64-867b829.json) | 8 | Recorded comparisons and file access in the guest |
| [46 · Linux x64](../parity/results/linux-x64-867b829.json) | 8 | The same cases under Rosetta for Linux |
| [47 · 1d6a413](../parity/results/macos-arm64-1d6a413.json) | 6 | Library comparisons, empty and populated profiles, unread markers and storage |
| [47 · Linux ARM64 guest](../parity/results/linux-arm64-1d6a413.json) | 6 | Three profile previews and recorded library comparisons in the guest |
| [47 · Linux x64](../parity/results/linux-x64-1d6a413.json) | 6 | The same cases under Rosetta for Linux |
| [48 · f1aa5d4](../parity/results/macos-arm64-f1aa5d4.json) | 6 | Saved catalogs, library focus, filter accuracy and linked input folders |
| [48 · Linux ARM64 guest](../parity/results/linux-arm64-f1aa5d4.json) | 6 | Refresh and recovery, focus, filter tests and input validation in the guest |
| [48 · Linux x64](../parity/results/linux-x64-f1aa5d4.json) | 6 | The same cases under Rosetta for Linux |
| [49 · 44ef155](../parity/results/macos-arm64-44ef155.json) | 7 | Two opt-in Switch readers, game input, seat recovery and output limits |
| [49 · Linux ARM64 guest](../parity/results/linux-arm64-44ef155.json) | 7 | Synthetic input and fallback in the guest. Physical checks remain blocked. |
| [49 · Linux x64](../parity/results/linux-x64-44ef155.json) | 7 | The same cases under Rosetta for Linux |
| [50 · 8a18cc8](../parity/results/macos-arm64-8a18cc8.json) | 6 | Controller identity examples and restoring a playtest badge |
| [50 · Linux ARM64 guest](../parity/results/linux-arm64-8a18cc8.json) | 6 | Offline and active marks in disposable guest libraries |
| [50 · Linux x64](../parity/results/linux-x64-8a18cc8.json) | 6 | Same cases under Rosetta for Linux |
| [51 · a6b48d1](../parity/results/macos-arm64-a6b48d1.json) | 7 | Keyboard shortcuts, player order, profile focus and battery labels |
| [51 · Linux ARM64 guest](../parity/results/linux-arm64-a6b48d1.json) | 7 | Six shortcut bindings and virtual controllers in the guest |
| [51 · Linux x64](../parity/results/linux-x64-a6b48d1.json) | 7 | The same panels and connection changes under Rosetta for Linux |
| [52 · 8068afd](../parity/results/macos-arm64-8068afd.json) | 6 | Installed versions, reminders and playtest acknowledgement |
| [52 · Linux ARM64 guest](../parity/results/linux-arm64-8068afd.json) | 6 | Updates and notification recovery in the ARM64 guest |
| [52 · Linux x64](../parity/results/linux-x64-8068afd.json) | 6 | The same checks under Rosetta for Linux |
| [53 · 668b78e](../parity/results/macos-arm64-668b78e.json) | 6 | Gallery verification, saved developer notes and Mac text comparisons |
| [53 · Linux ARM64 guest](../parity/results/linux-arm64-668b78e.json) | 6 | Gallery and offline reading in the ARM64 guest |
| [53 · Linux x64](../parity/results/linux-x64-668b78e.json) | 6 | Gallery and offline reading under Rosetta for Linux |
| [54 · c4d067d](../parity/results/macos-arm64-c4d067d.json) | 3 | Play Stats keyboard navigation and repeat build checks |
| [54 · Linux ARM64 guest](../parity/results/linux-arm64-c4d067d.json) | 3 | Play Stats and build checks in the ARM64 guest |
| [54 · Linux x64](../parity/results/linux-x64-c4d067d.json) | 3 | The same checks under Rosetta for Linux |
| [55 · 531617a](../parity/results/macos-arm64-531617a.json) | 3 | Spoken summaries and local checkout records |
| [55 · Linux ARM64 guest](../parity/results/linux-arm64-531617a.json) | 3 | Orca speech, keyboard navigation and local records in the guest |
| [55 · Linux x64](../parity/results/linux-x64-531617a.json) | 3 | Play Stats and linked builds under Rosetta for Linux |
| [56 · 317eb2f](../parity/results/macos-arm64-317eb2f.json) | 6 | Reader scale, spoken calendar cues and standalone controllers |
| [56 · Linux ARM64 guest](../parity/results/linux-arm64-317eb2f.json) | 6 | X11 ruler, Orca, development links and controller previews |
| [56 · Linux x64](../parity/results/linux-x64-317eb2f.json) | 6 | Reader and standalone controller checks under Rosetta for Linux |
| [57 · 762b6c0](../parity/results/macos-arm64-762b6c0.json) | 6 | Standalone services and time limits for playtest requests |
| [57 · Linux ARM64 guest](../parity/results/linux-arm64-762b6c0.json) | 6 | Live Home badges and relocated service builds |
| [57 · Linux x64](../parity/results/linux-x64-762b6c0.json) | 6 | Playtest badge requests and optional services under translation |
| [58 · be5d1b9](../parity/results/macos-arm64-be5d1b9.json) | 3 | Unread badges on older play records |
| [58 · Linux ARM64 guest](../parity/results/linux-arm64-be5d1b9.json) | 3 | Recorded update checks and local review |
| [58 · Linux x64](../parity/results/linux-x64-be5d1b9.json) | 3 | Recorded update checks under translation |
| [59 · a9ab4c5](../parity/results/macos-arm64-a9ab4c5.json) | 4 | Mac scroll selection and Chromium wheel events |
| [59 · Linux ARM64 guest](../parity/results/linux-arm64-a9ab4c5.json) | 4 | Visible wheel and dwell checks on X11 and nested Wayland |
| [59 · Linux x64](../parity/results/linux-x64-a9ab4c5.json) | 4 | Wheel and hover checks under translation |
| [60 · 3287bbd](../parity/results/macos-arm64-3287bbd.json) | 4 | Exclusive build assembly, official payloads and browser profiles |
| [60 · Linux ARM64 guest](../parity/results/linux-arm64-3287bbd.json) | 4 | Guest application files and storage checks |
| [60 · Linux x64](../parity/results/linux-x64-3287bbd.json) | 4 | Staging and storage under translation |
| [61 · 8ce3e09](../parity/results/macos-arm64-8ce3e09.json) | 3 | Offline reader, writer and game checks |
| [61 · Linux ARM64 guest](../parity/results/linux-arm64-8ce3e09.json) | 3 | Binary writes and isolated gameplay in the guest |
| [61 · Linux x64](../parity/results/linux-x64-8ce3e09.json) | 3 | Staging checks and gameplay under translation |
| [62 · 44e7da4](../parity/results/macos-arm64-44e7da4.json) | 4 | Cover position, accessibility and motion |
| [62 · Linux ARM64 guest](../parity/results/linux-arm64-44e7da4.json) | 4 | Shelf motion and visible pointer focus |
| [62 · Linux x64](../parity/results/linux-x64-44e7da4.json) | 4 | Shelf layout and reduced motion under translation |
| [63 · 792eaf0](../parity/results/macos-arm64-792eaf0.json) | 4 | Long shelves, titles and package paths |
| [63 · Linux ARM64 guest](../parity/results/linux-arm64-792eaf0.json) | 4 | Home layout and package selection |
| [63 · Linux x64](../parity/results/linux-x64-792eaf0.json) | 4 | Cover alignment, repeated updates and package checks |
| [64 · 19d6d58](../parity/results/macos-arm64-19d6d58.json) | 2 | Neon Glow color and the capture limit |
| [64 · Linux ARM64 guest](../parity/results/linux-arm64-19d6d58.json) | 1 | Sampled colors and opacity across bands |
| [64 · Linux x64](../parity/results/linux-x64-19d6d58.json) | 1 | Neon Glow samples under translation |
| [65 · 1c52f8f](../parity/results/macos-arm64-1c52f8f.json) | 3 | Stable launch and close messages, display handling and Gallery samples |
| [65 · Linux ARM64 guest](../parity/results/linux-arm64-1c52f8f.json) | 3 | Two virtual displays, Sway recovery and portable Gallery samples |
| [65 · Linux x64](../parity/results/linux-x64-1c52f8f.json) | 3 | Display rules, repeated messages and Gallery samples under translation |
| [66 · e62728c](../parity/results/macos-arm64-e62728c.json) | 3 | Photo sizing and display changes during capture |
| [66 · Linux ARM64 guest](../parity/results/linux-arm64-e62728c.json) | 3 | Fractional-scale photos and Sway placement |
| [66 · Linux x64](../parity/results/linux-x64-e62728c.json) | 3 | Capture geometry and display rules under translation |
| [67 · f9b5fba](../parity/results/macos-arm64-f9b5fba.json) | 5 | Log controls, reader failure and local shop review |
| [67 · Linux ARM64 guest](../parity/results/linux-arm64-f9b5fba.json) | 5 | Log focus, retry and local shop review in a guest |
| [67 · Linux x64](../parity/results/linux-x64-f9b5fba.json) | 5 | Log controls and local shop review under translation |
| [68 · efb2341](../parity/results/macos-arm64-efb2341.json) | 3 | Focus in the log retry dialog and keyboard help |
| [68 · Linux ARM64 guest](../parity/results/linux-arm64-efb2341.json) | 6 | Log controls, four players, a waiting fifth and Change Order |
| [68 · Linux x64](../parity/results/linux-x64-efb2341.json) | 5 | Log controls and controller replacement under translation |
| [69 · 262b8af](../parity/results/macos-arm64-262b8af.json) | 2 | WebKit playback comparison and profile parsing |
| [69 · Linux ARM64 guest](../parity/results/linux-arm64-262b8af.json) | 4 | Hotplug without udev, audio and profiles in a guest |
| [69 · Linux x64](../parity/results/linux-x64-262b8af.json) | 4 | Hotplug without udev, audio and profiles under translation |
| [70 · ee6cea4](../parity/results/macos-arm64-ee6cea4.json) | 2 | Web Audio in WebKit and Chromium, plus frame timing |
| [70 · Linux ARM64 guest](../parity/results/linux-arm64-ee6cea4.json) | 2 | Web Audio and frame timing in a guest |
| [70 · Linux x64](../parity/results/linux-x64-ee6cea4.json) | 2 | Web Audio and frame timing under translation |
| [71 · 919198c](../parity/results/macos-arm64-919198c.json) | 2 | Home music position and release of shop audio |
| [71 · Linux ARM64 guest](../parity/results/linux-arm64-919198c.json) | 2 | Home and shop playback in a guest |
| [71 · Linux x64](../parity/results/linux-x64-919198c.json) | 2 | Home and shop playback under translation |
| [72 · 9f2cb96](../parity/results/macos-arm64-9f2cb96.json) | 2 | Canceled log links and toolbar focus |
| [72 · Linux ARM64 guest](../parity/results/linux-arm64-9f2cb96.json) | 3 | Log links, spoken controls and simulated USB input |
| [72 · Linux x64](../parity/results/linux-x64-9f2cb96.json) | 3 | Log links, toolbar focus and simulated USB input |
| [73 · 96bc75b](../parity/results/macos-arm64-96bc75b.json) | 1 | Controller helper environment and synthetic inputs |
| [73 · Linux ARM64 guest](../parity/results/linux-arm64-96bc75b.json) | 3 | Controller discovery and reconnect without udev |
| [73 · Linux x64](../parity/results/linux-x64-96bc75b.json) | 3 | Controller discovery and reconnect without udev |
| [74 · 7a4e252](../parity/results/macos-arm64-7a4e252.json) | 2 | Home characters and rendering diagnostics |
| [74 · Linux ARM64 guest](../parity/results/linux-arm64-7a4e252.json) | 2 | Keyboard layouts and virtual display graphics |
| [74 · Linux x64](../parity/results/linux-x64-7a4e252.json) | 2 | Keyboard layouts and graphics under translation |

</details>

## Coverage across builds

On 2026-12-25 UTC, Universal `9d1248f4fd74bfecfac1ef7e471ee44ed2d4095c` ran on a Mac with Apple M5 and macOS 27.2.1, build 26B131. The process was native arm64. Node 24.24.0, Python 3.9.6, Electron 45.8.2, Chromium 156.0.8078.159 and a virtual-only SDL 3.4.22 helper were used. The official Mac application was not launched. It remains the recommended Mac edition.

On Apple Silicon, 113 of the 114 requirements have partial evidence. The [signature check](#standalone-preview-checks) failed on the unmodified runtime.

A separate [ARM64 Linux guest run](linux-arm64.md) produced 103 virtualized observations. On both X11 and nested Wayland, Orca announced Details, Gallery, the log link and the highlighted Close Game choice. The desktop accessibility tree reported focus in two documents during log review. Both X11 and Wayland ran the visible console and native file selectors. A repeat after a layout fix recovered the full X11 image under HOST-03. WebGL 2 remained blocked on its virtual display. These checks found an ext4 issue with rapid folder changes. The host now rechecks exact directory names and the file digests before activating reviewed packages.

The [emulated Linux x64 runs](linux-x64.md) cover 103 requirements. Both Linux columns combine results across builds. The eleven blocked rows concern hardware, OS integration and WebGL 2. None of the Linux results count as native verification.

[Windows development checks](windows-checks.md) cover both Windows helper architectures under Wine, including CPU emulation. An early ARM64 build timed out. After the staging changes, both selections built twice under Wine with the original time limit. The sandboxed Electron probe and storage checks exited 1. The starter game timed out. Neither Windows target has a native result.

## Reproduce

In a clean Universal checkout at this revision, follow its `README.md`, `docs/resources.md` and `docs/controllers.md`. Prepare the verified official selection under the label `official` and the optional Home and Orbit Arcade exports. Build the virtual helper and replace `BUILD_ID` with its output. Build the channel helper with `python3 -I tools/channels.py` and replace `CHANNEL_ID` with the resulting digest. Run `python3 -I tools/power.py` in Universal for `POWER_ID`. Keep each test in disposable storage. For the Mac validator comparison, prepare the pinned source export in Universal's `docs/resources.md`. Avoid personal libraries and hardware access.

```sh
npm ci --ignore-scripts
npm test
node tools/check-pads.cjs BUILD_ID
node tools/check-power.cjs POWER_ID
python3 -I tests/power_sources.py
python3 -I tests/bluez.py
python3 -I tools/bluetooth.py
node tools/check-channels.cjs CHANNEL_ID
node tests/replace-export.test.cjs --channels CHANNEL_ID
npm run checkout:smoke -- /usr/bin/git --channels CHANNEL_ID
npm run build -- all
npm run build -- all --bundle official --theme --orbit
npm run console:smoke -- --profile minimal
npm run smoke -- --built macos-arm64
npm run play:smoke -- macos-arm64
npm run play:smoke -- --bundle official macos-arm64
node tests/webkit.cjs --bundle official
node tests/mac-library.cjs
node tests/mac-profiles.cjs
node tests/mac-shops.cjs
node tests/mac-validation.cjs --bundled
node tests/mac-assets.cjs
node tests/mac-cartridges.cjs
npm run storage:smoke -- macos-arm64
npm run storage:smoke -- --bundle official macos-arm64
npm run console:smoke -- macos-arm64
npm run console:smoke -- --bundle official --theme --orbit --channels CHANNEL_ID macos-arm64
npm run console:smoke -- --bundle official --theme --orbit --snapshot --power POWER_ID --virtual-controllers BUILD_ID --channels CHANNEL_ID macos-arm64
```

Build 75 ran 993 unit tests without failures or skips. The separate native installation and exchange suite ran 50 checks, including failure and rollback cases. Both selections built application payloads for Windows, Linux and macOS on x64 and ARM64. All six optional example builds had 349 matching file digests each. The shared official manifest SHA-256 was `ddf5f36c773d292c2e1c0680989bf83773fc6cf9b517fe3bb57ef964e706355c`. The example shop stayed separate from that manifest. Verify the reference and repeat the official staging in Platform with `python3 teleos.py verify --integration`.

Apple Git 2.54.0 ran 16 checks in isolated repositories. These included exact fast-forward and recovery, preservation of ignored work, player settings and project root checks. The launcher created Harbor Lights in a fresh author workspace. The hidden console played all three rounds with a Home transition, controller disconnect and reconnect, then removed the reference and checked that the game fingerprint was unchanged. The pinned Mac readers also accepted 30 generated game, mapping and shop projects with their original IDs and names. See Universal’s `docs/authoring.md`.

Two runs used synthetic public packages and a native directory marker. A desktop review installed mapping XML and a playable game. A second run also checked controller consent in the rendered prompt, disconnection during staging, cleanup and a new connection. The Mac marker was checked separately against the pinned CartridgeKit source.

Settings checked approved shop versions with synthetic responses. After a mapping update, the desktop command selected its previous folder in a substitute file manager. Discover showed a muted game update and kept focus on the installed game when the Updates shelf disappeared. A later incompatible version left the current game and disposable progress available. These checks exercised real directory exchange on the test volume.

The hidden console used simulated responses to exercise Gallery review, four featured cards, one on-demand listing, a failed refresh and offline reopening. In the interactive build, the user must opt into public requests. Anonymous GitHub limits, real scheduled checks and changes to live public shops still need evaluation. Update history and release tags used in-memory services in the Node test suite.

## Add Game and controller focus

Build 75 corrected an action when changing input methods. From Game Details, a pointer over the file action followed by **A** on a controller could launch the game. The menu had moved to Play and acted on it in the same step. A similar issue could dismiss the Mac edition offer or open the wrong controller profile. Select now stops after moving the highlight. The next press uses the visible action. Up and Down start at the old row and skip unavailable choices.

The console check uses an SDL virtual button to switch from the file action to Play. It verifies that Details stays open, that Play has keyboard focus and that no session starts. The Add Game check measures the help text, follows Add Manually into the source list and checks both dialogs for one focused control. Two optional snapshots show these choices. Check the same steps with a physical controller and a desktop screen reader before promotion.

### Switching input in Game Details

On both Debian guests, with Switch input and simulated Bluetooth reports through Linux UHID, the pointer highlighted Show in Folder. The first A press moved the highlight to Play Game and left the menu open. The second launched Comet Run. The capture button wrote one 1408 × 792 PNG during play and one on Home after suspension. The photo reader verified the game ID, title and version on the first, and the console source without a game ID on the second. Both controllers disconnected without output or device requests.

We also reversed the warning order. The low controller message remained when host power fell to 14%. The queued host message followed it. In the translated x64 guest, early captures of the first warning and first screenshot confirmation showed a black rectangle. The second warning and the Home confirmation rendered correctly. Native display and controller checks remain open.

### Focus with Orca on Linux ARM64

In separate, instrumented Debian sessions on X11 and nested Wayland we checked the Developer Log and its toolbar at ten points. The active Electron view and browser document agreed at all ten on both displays. The accessibility tree sometimes marked the reader and a toolbar button as focused at once. F6 moved the keyboard to the toolbar. Shift+F6 returned it to the document. Where Orca's reading cursor was ahead of keyboard focus, the first Enter focused the link. The toolbar also resumed the game. We kept both views separate and left the accessibility discrepancy open for a native check.

In an earlier X11 attempt Orca aborted on exit. We reproduced a failure to decode the window library's bundled icon and rebuilt the MIME database in that disposable guest. Its PNG loaded and the keyboard sequence then completed through shutdown. Audio output went to a null sink.

## Keyboard layouts and graphics checks

Build 74 follows the typed character on Home. Previously on US Dvorak, pressing L could open Power. With the same physical key held constant in a synthetic comparison, the pinned Mac window and Universal agreed on 104 characters across six menu contexts. On X11, L opened Developer Log and P opened Power on both US Dvorak and US QWERTY. The two layouts produced identical captures of each action within each Linux guest. Check physical keyboards, composition and shortcuts separately.

The desktop check now names the last part of Home, game or Gallery it reached. If Electron reports an unexpected graphics process exit, the collector records a fixed warning and leaves WEB-09 blocked even if the process recovered. In separate tests on Ubuntu 24.04 user space, both architectures initialized Mesa EGL 1.5 after adding the desktop loaders. Chromium still reported WebGL disabled on the virtual display. Both starter and official reports confirmed MP4 pixels after three seeks.

### Paired controller service

In a disposable Linux guest on each architecture, a private bus supplied simulated BlueZ replies to the real controller helper. Two eligible paired Classic controllers appeared. Universal ignored an unpaired gamepad, mouse, headphones and devices without a supported class. A changed selection and a refused request left connections untouched. A subsequent connect and disconnect reached only the chosen controller. Leaving the panel canceled a delayed request. Repeat with physical devices, actual Bluetooth permissions and a real BlueZ service.

### Host battery indicator

In a separate session on each guest CPU architecture, the production Linux power helper read simulated power supply attributes from the guest's otherwise empty supply directory. We watched the unmodified console through ten captures per architecture. Its icon turned amber at 15% and red at 14%. The warning had cleared after four seconds. Moving back to 15% and returning to 14% did not repeat the warning. Dropping to 13% did. Connecting external power and returning to 14% reset it. Plugged in and charging used different symbols. An invalid discharging percentage hid the indicator. These are simulated readings. Suspend, resume and real batteries still need physical machines.

### Bluetooth input through the Linux kernel

On both guest CPUs we connected a software Pro Controller, then a software HORIPAD, then another Pro Controller through Linux UHID. Each used the 170-byte Bluetooth descriptor. The devices helper and controller hub received stick and button changes, updated from three bars to one and discarded the command reply. The guest recorded no output or device requests during any of those six reader connections. A physical radio, manufacturer driver and real input latency remain untested.

### Controller changes in the console

We also ran the official console on each guest with the power and controller helpers, Switch input and the Home theme. A simulated 14% host warning was followed by the Player 1 warning. X on the virtual Pro Controller opened Game Details. A launched Comet Run 4.0.1 and Home suspended it. After removal, a virtual HORIPAD took the same seat. The low warning cleared on recovery. A resumed the game and Home suspended it again. Neither helper connection sent output or made a device request.

## Linux controller readers without udev

Build 73 changes how the devices helper watches for controllers on Linux systems without udev. Both Debian guest environments used a simulated USB controller and the Test Pad XML. Each produced ten events across two connections. Removing the controller cleared the first player's seat. Reconnecting restored input. The same test sequence took about 10 seconds to detect a reconnect with the previous polling behavior. With the new setting the test saw it in less than a second in each guest. These times include scripted waits. Physical devices, permissions and timing need separate checks.

### Ubuntu compatibility checks

Both desktop reports also ran on Ubuntu 24.04 LTS user space with glibc 2.39 and a Debian ARM64 kernel. One run used ARM64 instructions in a virtual machine. The other translated x64 instructions on the same host architecture. The starter and official selections reported 64 and 68 observations respectively. All four runs verified MP4 pixels after three seeks. WebGL 2 was unavailable in both probes and both games on the virtual displays, leaving WEB-09 blocked. Repeat on native Ubuntu systems with working display drivers.

## Developer Log links and USB input

Build 72 lets a page handle a log link and cancel navigation. Both a pointer click and a controller selection reached the page. A second click from inside the handler could not start the game. Ordinary links continued to work.

On Linux ARM64, Orca announced the Signal Bench link and the reader controls on X11 and Wayland. After returning from the controls with Shift+F6, Reload no longer kept keyboard focus. The accessibility service still reported focus on two documents. In Browse mode the first Enter focused the link and the next followed it. A trip to Home, Resume and a second pulse confirmed the game was still running.

Both guest kernels also ran a simulated USB controller with the example Test Pad XML. The devices helper checked USB identity and descriptor. Unplugging cleared the occupied Signal Bench seat. Reconnecting restored input. Capture saved a screenshot and Home suspended play. A separate run paired that input with a matching system gamepad and an unrelated second player. The direct sample replaced the duplicate, Player 2 stayed in place and the held fallback button required a release. The simulated devices do not establish physical driver names, permissions or response times.

## Home and shop music

Build 71 follows the actual players in the muted Home window. The speaker button paused NightWindow. Restoring the volume resumed that player at its previous position. A trip to the Gallery and an example shop also preserved the Home position. The music checks required just one active loop, a progressing player for each selected track and release of the shop sources after use. These runs cannot establish actual sound, mix or fade quality.

A separate Mac development check caught a deliberate rewind. Another used a different folder name for the same approved bundle. The selected catalog determines which game, shop tracks and controller readers the check expects.

The desktop collector can identify the last stage of a failed process, including frame timing and high resolution resize. The elapsed time marks the start of that stage. Keep failures alongside successful runs. The 60 second game limit and 90 second console limit still apply.

## Web Audio on Home and Resume

A managed game can use an AudioContext state change to recover from a pause. In a development test on Home that recovery handler kept trying to restart a context the host had stopped. Build 70 exposes a host interruption as `interrupted`. An explicit pause by the game still produces `suspended` after return.

An isolated WebKit view and the Universal game renderer exercised five contexts. The game paused one before Home, a second in the suspend handler and a third while on Home. It closed a fourth. Only the fifth continued after Resume. The recovery handler made no retries. The engines can settle a pause promise at different times. Check output devices, system focus changes and audible results on each desktop.

A separate development run of Comet Run on Apple Silicon overlapped other builds. One of 120 intervals in each motion setting exceeded 34 ms. The maxima were 116.6 ms in normal motion and 166.7 ms in reduced motion. Two repeats of those same bytes without the competing builds peaked at 16.8 ms across 480 intervals. The comparison does not isolate a cause. The linked reports give the final build's measurements for each host.

## Controller discovery and playback

Build 69 selects SDL file monitoring on Linux when the device reader starts without a `/run/udev` directory. It leaves discovery to SDL on ordinary desktops. No change to system services or permissions is required.

Both Linux CPU builds started the device service in a disposable guest with no device manager and no connected gamepads. The service received all seven arrivals and all seven removals as software controllers appeared and disappeared. A separate Signal Bench run showed four players. Removing the second preserved the other seats. A fresh press after reconnect reached the second position. The screenshots before, during and after that disconnect matched across both architectures, with and without udev. Repeat with physical devices and test latency and Bluetooth recovery separately.

The playback check uses the same nine silent players in a standalone WebKit view and in the game renderer. The game can pause music during its Home handler. A clip whose source changes stays stopped even when a game assigns the same URL during focus. Play requests on Home rejected with `NotAllowedError`. Two original tracks resumed. One had received a redundant pause while the host already held it. Sound quality and speaker output need a separate listening test.

We also investigated an intermittent controller profile test timeout on macOS using Node 22.12.0. The reader was still waiting for input. Synchronous comparisons now give Python and Swift a complete temporary file on standard input, with the original time and output limits. All 144 repeated profile comparisons across Node 22.12.0 and 24.24.0 produced identical output. The runtime and Swift profile readers both accepted 1,027 cases and rejected 1,124. The bundle tool required exact spelling, so it rejected eight additional inputs with padded attributes.

## Retry focus and Linux controller connections

Build 68 keeps Tab and Shift+Tab inside the Developer Log retry dialog. Focus moves between Try Again and Play or Resume, even with a shortcut selected on Home. Help now explains F6. On Debian ARM64 we also tried the fix in two development copies with a forced reader failure. On both X11 and nested Wayland, Orca requested speech for Try Again and Resume, and the game continued after choosing Resume. Check spoken feedback on real desktops.

In separate Linux sessions we used the SDL device reader with software controllers connected through the guest kernel and udev. Both CPU builds showed four held buttons in Signal Bench. Disconnecting player two left the other three in place. Reconnecting and pressing again filled only the vacant position. The three screenshots of the four active players, open seat and returning player matched across architectures. On ARM64 we also connected a fifth controller. A held button did not count as a fresh press when the seat opened. In Change Order, X moved player four to the first position. We checked the new position after resuming play.

The same Linux device reader sent ten rumble requests to software receivers on each architecture. The kernel reported the expected strengths for all ten. Nine returned to zero and one device disconnected mid-effect. The four menu requests specified 13, 18, 24 and 21 ms. The checks cannot establish physical duration, strength, latency or Bluetooth behavior. In an ARM64 test without a device manager, the console missed a new controller after startup.

## Developer Log recovery and local shop workers

In Build 67, F6 switches between the Developer Log and its controls. Tab reaches Reload and Play or Resume. If the log fails, Try Again opens a new reader. A suspended game stays paused. The console check forced a failure, reopened the log with a separate temporary session and ignored a late failure from the first reader.

Two additional checks used Orca on Debian ARM64 with X11 and nested Wayland. These were development copies with the keyboard and recovery changes under test. Orca requested the button names and the suspended game continued after Resume. In Browse mode an arrow could move the reading cursor. Using Tab reached Resume with the game selected on Home. A separate case with a Home shortcut selected exposed a focus problem. The reader and toolbar could also both report focus. Check the announced control before pressing Enter. Repeat with a physical keyboard, screen reader and audio output on each desktop.

Opening a local shop starts a worker to validate the catalog and its media. That worker now loads the shop view without loading the update and subscription services. We timed the old and new workers on the same local catalog, alternating which ran first. After two warm-up pairs, 24 pairs covered adding, reopening and rechecking the catalog. The returned data matched. Both workers rejected changed artwork and a canceled request.

| Host and Node version | Mean before | Mean after | Faster pairs |
| --- | ---: | ---: | ---: |
| Apple M5, 24.24.0 | 30.0 ms | 24.1 ms | 24/24 |
| Apple M5, 22.12.0 | 38.7 ms | 31.3 ms | 24/24 |
| Linux ARM64 guest, 24.24.0 | 21.9 ms | 18.0 ms | 24/24 |
| Linux x64 under translation, 24.24.0 | 80.5 ms | 71.8 ms | 23/24 |

These measurements cover a single worker request in a development comparison. Larger shops, network delays, full application startup and physical Linux and Windows PCs need separate measurements.

## Developer Log photos and window placement

Build 66 addresses two problems from the [mixed display scale checks](#mixed-display-scales). With a 1087 × 612 window, Chromium rounded up the toolbar and the log page separately. Their combined photo had one extra row at 125%, 150% and 175%. Universal removes one row of toolbar padding only when the measured scale and both rectangles explain the difference. A display change during measurement cancels the capture.

A separate ARM64 Linux guest saved ten photos under Sway, two at each scale. Home and the Developer Log matched in every pair, with no transparent pixels.

| Scale | Both photos |
| --- | --- |
| 100% | 1087 × 612 |
| 125% | 1359 × 765 |
| 150% | 1631 × 918 |
| 175% | 1903 × 1071 |
| 200% | 2174 × 1224 |

On Sway, Universal also requests new placement when a smaller screen forces a focused Home or log window to shrink. At 150% and 200% the title bar stayed visible. The log kept keyboard focus on the link after a move to 200%. Enter started Signal Bench, moving back suspended it and Resume continued through Pulse 2. Removing the active full-screen display and reconnecting it reached Pulse 4 at both scales. Removing an unused display left the 1600 × 900 game in place. Equal-size display replacement, physical monitor changes and sound routing still need hardware checks.

## Mixed display scales

Build 65 treats the compositor as the authority on Wayland. When Home reports a smaller work area, Universal checks it against the desktop list and can ask to shrink an oversized window. A compositor can still decide its position. Use the desktop’s move command if the title bar is hard to reach.

A separate Debian ARM64 guest ran a visible Signal Bench session on nested Weston and Sway desktops. On Weston, the console fit on the 200% display. After suspending and resuming, the counter reached Pulse 2 and the saved game image measured 2560 × 1440.

On Sway, removing the display in use during full-screen play previously left only 42 pixels of the restored window on screen. Universal now asks Sway for fresh placement if the full-screen work area is gone and the window still has focus. Both the 150% and 200% runs returned to a visible 1087 × 612 content area on the remaining display. Focus changes suspended play. Resume continued the counter through Pulse 3 and a reconnect through Pulse 4. When the unused output went away, the window stayed in place and the game kept playing.

Sway can still leave the title bar partly beyond the edge after the first move between screens. An equal-size remaining display is also ambiguous. Check these cases on real hardware and verify audio routing. In a fixed window at 125%, 150% and 175%, Developer Log photos included an extra row where the toolbar and page met. The paired Home and Log dimensions agreed at 100% and 200%.

## Stable launch messages

In an isolated Mac measurement, presenting each of four unchanged views 40 times caused 200 DOM changes on Home, 120 while starting Signal Bench, 160 while closing it and 120 during shutdown. The same measurement with the fix produced zero changes. The desktop checks also confirmed that “Starting” and “Closing” still identify the game and show the appropriate controls. Spoken output needs separate testing.

## Compare Gallery samples

Run `node tests/photo-samples.cjs` in the Universal checkout. The [generator](https://github.com/someone-in-texas/TeleOS-Universal/blob/1c52f8fb61ff7460d3fcfb637f712ff986aa73af/tests/photo-samples.cjs) prints image dimensions and SHA-256 digests for four opaque and four translucent images. It renders the original and eight effects, checking that the input is unchanged each time. Compare the `opaque` and `translucent` arrays across hosts.

Using Node 24.24.0, all 72 image digests from Linux ARM64 and translated Linux x64 matched the Apple Silicon results. The inputs cover only these eight images. This check compares pixel buffers before display scaling and color conversion.

## Neon Glow on thin lines

Build 64 keeps the bright edge at full resolution. Moving a line one pixel can change the shape of its halo. The [filter tests](https://github.com/someone-in-texas/TeleOS-Universal/blob/19d6d58725612ce3738a1cb8e94ea8f8a9c0dd7d/tests/photo-filters.test.cjs) compare stripes in both orientations at 11 sizes. A separate translucent pattern crosses 256-row boundaries and ends with a partial band. The guest checks used the recorded colors.

On the Mac, the [PhotoStore comparison](#compare-captures-and-filters) reduced the mean opaque difference for Neon Glow from 0.2158 to 0.0821 and the peak from 26 to 13. The translucent results stayed the same. The new limits apply only to those fixtures. Thin edges and partial opacity still showed differences in other synthetic images.

An 8,000 × 6,000 synthetic input exercised the filter at the 48 million pixel limit. The source digest stayed the same. All 24 million fully opaque input pixels stayed opaque in the result. The direct render took 5.8 seconds on this Mac. That sample excluded PNG encoding, disk access and display time.

## Long shelves

Build 63 uses the measured positions of covers at both ends of the shelf. With 128 games, selecting Add Game changed the center of the first visible slot by less than half a CSS pixel. A short title stayed visible beside a genre of 40 wide characters. A second presentation with the same seats, battery, message and update counts made no changes to Home.

On the Mac, a separate test with 500 games at 13 window sizes found a maximum shift of 0.14 pixels, down from nearly 14. The pointer reached all 104 cover centers tested. Forty identical updates in a synthetic view went from 1,040 DOM changes to zero. Neither test measured a live clock tick or speech output.

Package reads still check each path component and verify the open file. A separate comparison on all three development targets gave the same 21 accepted inputs and 115 rejections as before, including links at intermediate depths. Neither the file rules nor the approval steps changed.

## Home shelf

Build 62 moves one row of covers under a fixed mask. The accessibility tree still presents the buttons as toolbar items. Two requests for the same view left the shelf and live announcements unchanged. With motion reduced, the row moved directly to its destination.

In a separate measurement on the Mac, refreshing the same 250 synthetic games ten times went from 17,020 shelf changes in the DOM to zero. Ten successive steps went from 17,077 changes to 87. Two runs measured a median of 13.7 and 14.7 ms per step for script and layout before the change and 1.4 and 1.0 ms afterward. These samples exclude display latency. Across four window sizes and four positions with 18 games, cover bounds, names and pointer targets matched Build 61. Of 4,700,032 sampled pixels, 1,734 changed, by at most two levels in any channel. Both sides of that comparison used Universal.

All 16 pointer observations from the [wheel checks](#wheel-navigation) repeated in a moved preview on X11 and nested Wayland in the ARM64 guest. A separate test with 500 synthetic games found a cumulative offset of up to 14 pixels near the end of the shelf. A genre with 40 wide characters could also leave the Home title without room to display.

## Direct bundle reads and writes

Build 61 pins [the Platform reader](../contract/safety.py) at `ae2c07b9ca81d16adc36f6a95504235d320e2532`. It compares the opened descriptor with the inspected file, including the link count when a single link is required. The reader accepts short reads until it reaches the expected length and checks for growth with one extra byte. It rejects a premature end. The build writes to a new file exclusively, handles partial writes and closes the descriptor even on failure. The profile format and file limits are unchanged.

All 3,606 files listed in the twelve build indexes matched Build 60 byte for byte, including notices. Only the contract revision changed inside each index. The Windows ARM64 tests under Wine are [diagnostics](windows-checks.md#windows-arm64-staging-and-runtime). They do not count toward the native targets.

## Application staging and profile checks

Build 60 assembles the application, resources, build index and notices in one private folder. It creates shared directories once, checks the resource selection against the plan and reads back every file before publishing the folder. Existing builds still need to match a fresh plan. A separate Apple Silicon comparison of `c4bf966da5bc960e3a41d2a643cfa7041ce7a777` with `a9ab4c50a43ee53adbebb324eb868dc984acd8fc` matched all 3,618 files, including the indexes, across the starter and themed official builds for six targets.

A browser profile refusal now distinguishes symbolic links, special files and unexpected link counts without giving the file name or game ID. The original data stays in place. This makes a future failure easier to diagnose. The cause of the intermittent refusal in Build 56 is still open.

## Wheel navigation

In a visible ARM64 guest window, three wheel ticks spaced 70 ms apart moved one cover in Build 57. A pause between ticks let each move a cover. Build 59 uses [Chromium’s momentum flag](https://github.com/chromium/chromium/blob/156.0.8078.159/third_party/blink/renderer/core/events/wheel_event.cc#L95-L106) to ignore inertia while preserving successive deliberate movements. The console still limits a burst to one step when events provide no phase or momentum information.

The [selection comparison](https://github.com/someone-in-texas/TeleOS-Universal/blob/a9ab4c50a43ee53adbebb324eb868dc984acd8fc/tests/mac-wheel.cjs) used the pinned Mac method, synthetic event fields and a receiver in place of a window. Both editions agreed on 968 steps each for Home, Gallery and Discover. In Chromium, scrolls of 24 and 26 units combined into one step. A further 50 units produced a second step. Two interleaved momentum events had no effect.

In a moved standalone preview on ARM64 Linux, all 16 focus checks agreed on X11 and nested Wayland. Three quick ticks advanced three covers and the reverse gesture returned three. Crossing a cover did not select it. Dwelling did. The cursor stayed still while the shelf moved without taking focus back from the keyboard. These tests used synthetic mouse signals and the accessibility tree. Physical wheels, trackpads and controllers remain open.

## Unread badges on older records

Build 58 compares a cartridge’s update date with the local day of play when a Universal record has a play time but no revision. The first approved revision becomes the reference for a later same-day edit unless the game already has a manual mark or a newer date. Browsing and reviewing a proposal leave the record alone. The test also refused a write and checked that all affected records returned to their original state.

The [comparison with GameUpdates](https://github.com/someone-in-texas/TeleOS-Universal/blob/be5d1b9f87cfdd65e17304b381acb2f55f4629f8/tests/mac-unread.cjs) used ten revisions, seven last-played states and eleven checks per pair. These include a February 29 boundary, a replaced entry file and changes at and above the two MiB digest limit. In a development copy, 1,636 of 7,700 results differed before the change. All agreed afterward. The Mac side used private synthetic preferences held in memory. The Universal check also matched the recorded decisions in five time zones. No installed profile was read or imported.

## Managed installs and playtest badges

Build 57 verifies the [optional channel and battery helpers](https://github.com/someone-in-texas/TeleOS-Universal/blob/762b6c063f2fd8d9548a094a3fffe404ace7c1da/docs/previews.md) when creating and starting a standalone preview. A normal launch leaves both off. The isolated console checks used disposable shops and synthetic power changes. They did not read a computer’s battery or open a physical controller.

A second process sending a playtest badge now waits for the reply before starting Chromium. In a locally signed Apple Silicon preview, 30 trials left no extra temporary browser profile. A separate check covered a reply after 4.35 seconds and a missing reply at the five-second deadline. Both preserved the existing test data. In each Linux guest, 60 trials across two moved previews included 48 replies from a simulated active console. The profiles left over in Build 56 did not recur.

The ARM64 guest also ran an interactive preview on X11. While Signal Bench was suspended, the command set the blue dot and the accessibility tree described the title as “Suspended, Updated”. The game continued from the previous test pulse on Resume. A second request while playing kept the window focused and the counter running. Quitting and reopening kept the dot and 7,789 ms of recorded play. Starting a new game cleared the dot and restarted the pulse counter. After closing the window a display query reported a missing window. The console exited normally.

## Developer Log and standalone controllers

Build 56 measured the reader’s effective width, pixel ratio and 55% scroll step. In a visible X11 window in the ARM64 Debian guest, a 100-pixel test ruler grew to 150, 200 and 300 pixels at widths of 2160, 2880 and 4500. The test returned to 1×, closed a dialog, navigated back, reloaded and checked the running game after reopening the log. Orca on X11 and nested Wayland also read the calendar instructions without running together the weekday abbreviations and key symbols.

The [standalone controller check](https://github.com/someone-in-texas/TeleOS-Universal/blob/317eb2f9d0381481d74c2c6b231f2b45029618a5/docs/previews.md#include-a-controller-build) used a separate helper for each target. The checker ran simulated controllers inside a disposable library. A hardware build needs an explicit launch option. Hardware helpers stayed idle. Local build records now work with a named bundle and no target argument. They stay out of the archives.

An ARM64 guest playing the relocated starter passed the console check. Its separate unread request test found an empty temporary profile after a reply from a simulated running console. Four of 24 active requests left this folder on a diagnostic repeat. Their replies, play history and synthetic save were correct. In the translated x64 guest, all 24 requests left a clean temporary directory. Its GPU process exited with code 5 during the official run. The console still reached the end of the test. This result gives no WebGL or hardware credit.

One Apple Silicon starter run stopped at the browser profile file check in `src/console/storage.cjs`. Both reports validated on an unchanged retry. The initial failure did not record the file type or link count. Repeated checks of disposable profiles have not established a cause. Preserve the original state and investigate any repeat before promotion.

## Spoken play times and development links

Build 55 leaves abbreviated time on the calendar and uses full units for speech. On Apple Silicon the eight-game ranking image matched the previous capture. In the ARM64 Debian guest, Orca announced “5 hours 51 minutes, 8 games” for the complete day and “1 hour 4 minutes, 1 game” after filtering. It read the game name, time and percentage on X11 and nested Wayland. The weekday headings and shortcut legend still ran together in the opening announcement.

The optional development link records the local target, build digest, intended cartridge folder and available Git revision. A revision is a hint and says nothing about uncommitted changes. The launcher computes the intended values independently and reads the record only for comparison. A copied record cannot redirect a player’s library. Portable files carry no checkout link. The [development guide](https://github.com/someone-in-texas/TeleOS-Universal/blob/531617a0e1001e775e6187907ff9fd6ce634eec4/docs/development.md#link-a-development-build-to-this-checkout) covers the minimal profile used here. At this revision a named bundle still needs the local target before the bundle option.

## Play Stats and repeat builds

Build 54 matches the pinned calendar’s light tint over the Home wallpaper. The Home controls stay out of view. The calendar uses one tab stop and arrow keys still move the date. The hidden desktop checks moved through period buttons and eight ranked games. An earlier test found that a refresh moved keyboard focus from the chosen game to the calendar. Activating the game after a refresh now opens its history.

In the ARM64 Linux guest, Orca and AT-SPI reached the first and last games, the filter and a retired game on X11 and nested Wayland. Orca announced times and percentages. Both sessions returned to Signal Bench. The summary joined a duration and count without a space. Follow up with a spoken summary and native screen readers.

The builder derives the expected bytes from the inputs again before reusing an existing directory. A fresh copy and a repeat on Apple Silicon produced identical files before and after the change on both selections for all six targets. In a local sample of 12 repeats per selection, median staging time fell from 470 to 301 ms for the starter and from 821 to 565 ms for the official selection. These measurements cover Python staging under load on one Mac. Windows timings require separate tests.

## Gallery verification and developer notes

Build 53 shows an Official emblem and an accessible name for the verified Gallery. A saved catalog after a failed refresh has no emblem. Removing and adding the Gallery again restores it only after verification. Game trust stays off until a separate approval.

Discover can open a saved developer excerpt without starting a game or contacting the repository. The hidden check read two pages, including a wide final line, returned focus to Dev log and checked that About did not repeat the excerpt. The offline checks also covered precedence over a local game's log.

On Apple Silicon, `node tests/mac-excerpts.cjs` compared 102 complete synthetic HTML documents with the pinned Mac reader. Earlier versions disagreed on 47 of these inputs. All 102 matched after aligning the treatment of Unicode controls, the 4,000-character limit and the 16,000-byte ceiling. Linux used the recorded cases. The comparison does not cover arbitrary fragments or malformed markup. Some older saved previews may need a fresh review.

## Catalog refresh and library focus

Build 48 tested an interrupted catalog check, a successful refresh with changed content, a service failure and a successful check of the last accepted version. After the failure Discover displayed **Showing saved catalog**, kept the shelf available and hid the Official badge. The next successful check restored the badge and displayed the elapsed time. The host retained the same game trust setting. Separate tests covered cancellation before and after a failure, a failed scheduled refresh and a new subscription to the same source.

On the empty profile and two profiles with games, the tester pressed Down in All Games and checked the second row for focus. Right changed the sort order and moved focus to the first row. The empty library selected Add Game.

The offline public input test created a real directory link and confirmed that validation left its destination empty. A separate test simulated reparse attributes. Repeat the directory link case on native Windows with NTFS.

## Library and developer profiles

The pinned Swift readers and Universal agreed on seven folder scans and 245 shelf arrangements. The cases include direct manifests, invalid folders, duplicate IDs, hidden files and names with non-ASCII characters. The comparison uses synthetic folders and timestamps. The unread marker includes a hash of the entry file up to and including 2 MiB. Larger files still receive a full integrity check on launch.

Build 47 exercised three [developer profiles](bundles.md#preview-a-developer-selection). The Keys example started empty, opened Add Game with Return and ran a disposable personal game. Removing its reference restored the empty shelf. A second profile used two games with the same local names for their entry page and cover. A third combined Signal Bench, the unchanged Comet Run, three controller profiles, the reviewed shop and the Home theme. These two checks verified navigation and asset selection without executing custom games.

Profile storage is separate from the ordinary console. A test kept distinct file markers for the same game ID across different manifests. Changing the profile starts a separate library. No installed data was opened or moved.

## Profiles and dynamic controls

Build 46 compared 2,151 personal controller declarations with the pinned Swift reader. Both readers accepted 1,027 and rejected 1,124. Signed report bounds, including negative hexadecimal values, now work in the catalog compiler. The readers agreed on 2,314 mappings and 4,187 synthetic report decodes and refusals. These checks did not use physical controllers.

The shared bundle tool accepted 1,019 of the personal declarations. The eight additional personal imports used attribute padding. Release resources still require exact spelling. Each accepted catalog entry matched the personal reader on its XML digest, fields and game-facing label. Canonically equivalent controller matches conflict even when two XML files use different accent encodings.

The offline comparison suite also replays the 509 shop declarations described under Build 40. The pinned reader accepted a catalog with zero collections and rejected a supplied collection with no members. Authors should continue to provide at least one populated collection.

WebKit and Chromium agreed on both dynamic control traces. Changing a button's CSS class alone left it enabled in full screen. Applying `data-teleos-windowed` disabled it. Removing the class alone could also leave stale state. A fresh insertion refreshed the restriction. The host checked file requests separately. Native file dialogs and physical display transitions still need a desktop review.

## Controller rounding and update review

Build 45 compared every advertised Pro Controller level at full precision. On Node 22.12.0 the previous calculation differed from the Mac reader in the last bit of 21 levels. On Node 24.24.0 the same calculation already matched. The difference changed 15 synthetic output packets at the boundaries between steps. With the corrected table, the readers agreed at all 100 levels, all 98 internal midpoints and the representable values just above and below each midpoint. The hidden game also sent two boundary values through Chromium, the bridge and the host. Physical motor response remains untested.

The offline comparisons in `node --test tests/recorded.test.cjs` now include controller reports and packets, host power, shortcuts and Play Stats. Both Node 22.12 and 24.24 ran the full suite on Apple Silicon. The recorded comparisons also ran under four locales with the test environment set to Kathmandu time. The live reference checks use the pinned Swift readers.

A disposable library contained one game and 63 controller packages. A full update review used one grouped marker scan. After the review, the test placed a pinned channel marker on the last mapping and restored the original XML. Both approval and a second group review stopped without a network request. The unaffected game was still eligible for individual review. Each system used its own compiled helper.

## Literal filenames and release metadata

Build 44 compared the release metadata used for games and controller profiles. Out of 3,837 declarations, the first run found two differences. Both pointed to a local file named `%20.html`. After the fix, the pinned Mac reader and Universal agreed on all 560 valid and 3,274 invalid synthetic declarations. Both also accepted the Comet Run, Orbit Relay and Orbit Pad manifests and returned matching fields. A separate local cartridge comparison covered 167 packages, including filenames with percent signs.

The offline suite replays the synthetic comparisons on each target. The three optional manifests ran separately on Apple Silicon. In Chromium, `/A%20B.txt` returned the file named `A B.txt`, while `/A%2520B.txt` returned `A%20B.txt`. The reader opened the source and compiled logs at `/100%25.html`. Shop listings and public exports still apply their existing path rules.

## Interrupted launches and portable comparisons

In build 43 the hidden console canceled two launches. Home and Back each destroyed the game view and left the first play unrecorded. Losing focus during a third launch kept the document suspended until Resume. After a local edit and fresh review, resuming the old document left the unread indicator in place.

Separate tests held the browser reply open. Returning Home released the caller immediately. A simulated 30-second timeout prevented a late file guard from opening a game. Opening a second Developer Log link canceled the previous request. Its late error could no longer dismiss the new page.

Each build 43 result file includes twelve observations from the official desktop report and thirteen from separate checks. Read the method on each row. The desktop report used synthetic inputs. It checked that a short tap reached one buffered poll while the live stick read 0.65. It checked neutral input after expanding the player count and a left stick inversion in an imported profile. A simulated game update showed its required version and left the original playable.

The Mac checks ran the pinned Swift readers directly. The Linux guests ran the same generated inputs against the recorded results in Universal's `reference/mac/checks.json`. All three ran the offline test suite. The comparisons covered controller decisions, repository and version rules, 163 local manifests and 152 asset responses. The tests also exercised simulated approval, installation recovery and authoring in disposable folders. The helpers verified 79 pinned inputs locally. The starter and expanded builds contained 251 and 340 files including the notice index. A physical controller, real account access, signed software and a native Linux desktop remain separate checks.

## Home and Settings

Build 42 checked that an update count in the Home header opened the right list and returned to the corresponding Settings row. Long messages stayed clear of the status controls. Five layouts showed the first and fourth controller indicators and the minute clock. The motion checks counted 54 stars and a Discover shimmer. On the optional Twilight background the test measured the light and ring timing. Reduced motion kept the status visible without decorative movement.

The volume buttons, arrows and speaker control changed or restored the expected level. Side presses kept confirmation dialogs on Cancel. Keyboard recording rejected a missing modifier, a duplicate shortcut and the reserved Quit command. The individual and full resets updated the hints. Separate [X11 and Wayland runs](linux-arm64.md#settings-across-a-restart) checked persistence after quitting the console.

Manage Shops now shows the source and trust choices for the selected shop. A pending removal became invalid when the selection changed, including when the tester returned to the same shop before confirming.

## Compare captures and filters

Follow the section “Compare the Gallery with Mac PhotoStore” in Universal’s `docs/console.md` to prepare the two reviewed Swift source files. On macOS with the developer tools, run `node tests/mac-photos.cjs`. The program builds only the pinned photo code and its test driver. It creates four opaque and four translucent inputs in sRGB and a disposable catalog. The two implementations agreed on all 137 photo IDs in each of six orders. The test also checked a title with combining accents and family emoji, saved times, original images, nested copies and rejection of an invalid image.

The following errors are absolute differences per RGB channel on a 0–255 scale. Each filter used 1,028,802 opaque pixels. The sample covers synthetic images on one Apple Silicon machine. Neon Glow and Instant had the largest differences. Display profiles still need testing on other hardware.

| Filter | Mean difference | Maximum |
| --- | ---: | ---: |
| Sepia | 0.0779 | 2 |
| B&W | 0.0142 | 1 |
| Wireframe | 0.0121 | 1 |
| Neon Glow | 0.0821 | 13 |
| Pixel | 0.1109 | 1 |
| Twilight | 0.0086 | 1 |
| Halftone | 0.0092 | 2 |
| Instant | 1.067 | 11 |

In Build 48, the Instant color table reduced the mean opaque error from 2.3414 to 1.067. Matching the alternating halo samples in Neon Glow reduced the largest visible error on translucent images from 25.8 to 2.98. Both comparisons use the same synthetic images as the earlier measurements.

The translucent sample used 207,854 pixels per filter. For each color channel the test compared its visible contribution over black and white. Opacity differed by at most one step out of 255. The remaining differences matter near sharp edges and in the Instant tone curve.

| Filter | Mean difference | Maximum | Largest opacity difference |
| --- | ---: | ---: | ---: |
| Sepia | 0.1329 | 1 | 0 |
| B&W | 0.1202 | 1 | 0 |
| Wireframe | 0.1064 | 1 | 0 |
| Neon Glow | 0.0888 | 2.98 | 1 |
| Pixel | 0.1828 | 1.4 | 1 |
| Twilight | 0.1224 | 1 | 0 |
| Halftone | 0.1055 | 2 | 0 |
| Instant | 0.5471 | 5 | 0 |

The hidden desktop captured Home, games, panels and the Developer Log with its toolbar. A canceled capture wrote no photo. A saved shot displayed a thumbnail on a separate click-through surface and cleared the canvas on dismissal. The desktop opened the MyPhotos folder through a substitute file manager. Verify shutter sound, receipt placement on real displays and file manager behavior on each target.

## Check the desktop on a native machine

In Universal, preview the steps with `npm run desktop:check -- --plan windows-arm64`. Substitute the target you intend to test. On the matching desktop use a clean checkout and follow Universal's `docs/targets.md`. Run with `--native` in place of `--plan`. Repeat with `--bundle official` for the reviewed game. Check the resulting local files in Platform using `python3 teleos.py results FILE`.

On macOS ARM64 the starter produced 64 valid partial observations and the official selection produced 68. These runs used temporary storage. Neither command changes this inventory. Native Windows and Linux checks still need their own hardware.

Builds 32 and 33 used a separate export of the pinned Mac sources for these comparisons. Follow Universal’s `docs/resources.md` to stage those sources. Run the following commands on a Mac with Swift and a matching Node architecture. These checks compile the comparison code in disposable directories. They use synthetic data and never open a controller or a player library.

```sh
node tests/mac-history.cjs
node tests/mac-shortcuts.cjs
node tests/mac-input.cjs
node tests/mac-power.cjs
node tests/mac-switch.cjs
node tests/mac-identity.cjs
```

The results matched for eight game orders, 70 calendar grids, 210 play summaries, 10,944 shortcut assignments, 3,010 input traces, 300 seat changes, 64 player masks, 847 host readings and 256 Switch battery bytes. Each Switch profile agreed on 1,801 reports and 1,411 output decisions. The earlier comparisons exposed a combining accent rejection and a single-precision stick threshold. A grouped test also found that the Home calendar could keep an old time zone. The corrected cases are covered in Universal.

Repository readers agreed on 1,028 address cases and 156 branch names after a correction to whitespace handling. The tests also matched 120 update trailer messages, 137 version inputs, 14,400 order comparisons and 2,466 tag comparisons. They used no remote account or live tags.

In the separate build 22 console run, Chromium exposed a focused cover with updated, suspended and new states. Panels kept the shelf out of the accessibility tree. Simulated contrast settings preserved focus outlines. A secondary click built a menu for the clicked cover. The test invoked its actions without opening a visible popup. Screen readers and native menu interaction still need testing.

Comet Run reported a 16.7 ms median in both 120-interval offscreen samples. The 95th percentile was 16.7 ms in both normal and reduced motion. The browser reported Metal. With an emulated 2× scale and a simulated 20 Hz limit, the image measured 2918 × 1642 in motion and 3840 × 2160 on pause. The exercise measures how the game adapts. It cannot establish visible frame pacing, controller latency or physical GPU performance.

A separate comparison served the same cartridge pages and binary fixtures with the pinned Swift reader and Universal. It checked 152 requests, including 18 accepted ranges and 58 range errors. Files called `html` or `js` without an extension use the binary fallback. Chromium uses the WAVE alias `audio/wav` and adds restrictions on frames and worker requests.

## Compare game behavior in WebKit and Chromium

Build 21 used the original public bridge in a standalone WebKit 22625.2.8.11.9 view with a memory-only store. Two synthetic pages produced the same traces in WebKit and Universal. The tests covered API shape, dynamic controller buttons, malformed selectors, fullscreen controls and tap retention through 80 ms. A Universal reload during suspension observed the updated controller and current window mode before the first cartridge script.

Comet Run 4.0.1 loaded from the same verified package in each engine. An accelerated pilot cleared 14 courses, earned 42 stars and bought all 12 upgrades. Both engines produced the same final scores and 9,875 lane and score samples. The trace SHA-256 was `657ef45126cccde1dbb3d78ef2c15457f8b2c0296be824b8ef968723e17a3110`. The pilot calls the game's simulation with steering and boost inputs. The check does not measure drawing 14 courses in real time.

Three Universal processes shared a new test store. Flight progress, bests and ghosts survived a restart alongside damaged, future and earlier 12-course examples. A sixth pilot continued independently. The browser's quota warning appeared on a failed save while all six stored strings remained unchanged. A separate paused close handler triggered one fallback after about 1.5 seconds. A synchronous write finished during teardown on this run. Completion of a final write after an interruption remains uncertain.

Build 25 compared both scheduling modes using two more pages. A worker from a local script, a blob worker and a promise remained active during suspension. Managed timers and frames waited for resume. Cooperative callbacks ran while suspended. Both engines agreed on cancellations, callback order and a nested frame. The detached WebKit view needed synthetic frame delivery for these two tests. Its timers and workers were real. Chromium used offscreen frames.

No Mac installation or player records were used. The standalone WebKit check covers page behavior only. Repeat these scenarios on the official reference host and on each native Universal target.

## Game Internet access

Universal asks at each fresh launch of a game declaring `network="https"`. A player can cancel, play offline or allow access until close. The Mac declaration and default offline behavior are unchanged. Universal adds explicit consent, a public hostname check and restrictions including port 443, local workers, credential filtering and blocked redirects. These differences may affect compatibility.

The browser loaded an in-memory HTTPS response with name resolution disabled. The native test rejected a WSS attempt before a connection and kept the developer log offline. Synthetic DNS and request tests covered the connection policy. Real servers, proxy behavior, WebSocket sessions and multiplayer still require validation. The hidden desktop also exercised offline play after installation and access changes during updates. A trusted shop and virtual controller could approve installation without granting Internet access.

## Shared projects and first updates

An external game saved a turn in its local project and reopened that turn in a newly installed copy. The project kept its old files and a draft that never entered the copy. A separate test began with a local shop game and a controller mapping in the disposable library. A reviewed update retained the original directories, including a change to the game credits accepted at install time. The replacement kept the player’s mute choice and needed new permission for daily checks.

The native helper tried all nine marker pairs for each of three operations. A shop pin could never enter the direct update path. A late exchange error and a failed settings write restored the original registration and files. Real power loss, native Windows rename recovery, live GitHub transfers and the system file manager remain unverified.

Build 24 interrupted a game update and a mapping update in separate Node processes at five steps each. Before the new receipt was saved, the host withheld the item until it could verify and restore the registered version. After that write the new version stayed active. The saved turn survived all ten cases. In Settings → Updates → Review Interrupted Update, cancel left both folders intact. Restoring a shared copy kept its original channel. The helper also checked 54 marker and folder combinations for interrupted moves using temporary directories on macOS. See Universal’s `docs/updates.md` for the limits of automatic detection.

Build 39 tested labels in five Home window sizes. The title now shrinks to fit before it truncates at 59 percent. Two overlapping captures excluded the screen reader thumbnail. The ranked games list retained its position between Month and All Time and reset on a game filter change, matching the pinned Mac statistics view with synthetic sessions.

A disappearing LevelDB manifest had caused a startup failure in build 38. Startup now rechecks a removed file while still rejecting links and replacements. The channel helper reads groups of folders for the initial list. Installation still rechecks the individual selection. Launch and resume sounds reached the Linux ARM64 audio monitor in [a second test](linux-arm64.md#audio-after-the-launch-fix).

Build 38 compared 163 manifests. The pinned Swift reader and the installed Universal reader agreed on 79 sets of fields and 84 rejections. This closes the five differences seen in build 35. Installed selectors share the 8 MiB manifest budget. Catalog and release declarations retain a 1,024-byte limit per selector. A local game exercised both controller and window selectors at 4,097 bytes each.

The starter console initially refused a disposable browser profile during relaunch. A fresh repeat and both desktop checks completed. The combined controller check also completed with the screenshot fix. The video check now waits for a presented frame and a completed seek before it samples pixels. On the Linux ARM64 guest, captures from a PulseAudio null sink contained Home music, the shutter cue and shop music. Launch and resume were silent with sounds enabled in that build.

Build 37 checked focus on Cancel, Close Game and the title bar dismiss control. Enter and Space followed the focused button. A photo marker disappeared during two overlapping Home captures and returned after both completed. In the first combined Mac run the controller test missed a screenshot. A repeat at the same commit passed.

Build 40 compared 509 disposable shop catalogs with the pinned Swift reader. Both accepted 254 and rejected 255. The accepted summaries matched, including collection order, merged sources, identity constraints, presentation, artwork declarations and membership digests. The comparison exposed differences in grapheme counting, Unicode whitespace, lowercase Greek sigma and repeated spellings. Universal preserves the original bytes for paths and checksums. These tests parse declarations offline.

The same build checked the Home shelf at five window sizes. The selected cover measured 275 reference units, its neighbor measured 264 and the centers were 301 units apart after rounding. A separate hidden SwiftUI render at 1152 × 648 used the same art and a disposable model. These measurements cover the tested layout and leave physical display comparisons open.

Build 36 compared the standalone Swift and Universal command-line readers. They agreed on 11 shop summaries, 38 controller cases and 40 rejections. Both accepted Unicode whitespace between pairs, a plus sign before one hex digit and `-0`. Both rejected negative nonzero bytes. These forms apply only to the command-line report argument. USB and Bluetooth still supply byte arrays.

Build 35 compared 131 cartridge manifests. Both readers agreed on 55 sets of fields and rejected the same 71 invalid packages. At that revision the installed Universal reader accepted simple inline labels, display CDATA, empty extension markers and a controller panel selector up to 4,096 bytes. The local game check mounted a single button at that limit. Mac accepted five more inputs with an attributed extension, attributed inline markup, nested configuration, CDATA in a version or a 4,097-byte selector. Universal rejected these at the time. Build 38 addresses them for installed games. A separate asset comparison covered 152 requests. Project review now retains more image, audio and video formats without including hidden files or unrelated folders. The response type alone cannot establish playback.

Build 26 stopped separate processes during the first installation of a game and a mapping. Both recovered from all four interruption points on macOS and in the ARM64 Linux guest. Settings → Updates → Review Interrupted Installation starts on Cancel. The review rejected edits, extra links, mismatched receipts and stale actions. Confirming the original files finished offline. Independent folder imports kept their original source and progress.

## Repository recommendations

A synthetic public shop omitted package and numeric repository IDs. The desktop checked one recommendation at a time, kept a wishlist entry and the original shelf position, and rejected a branch change. A failed settings write preserved the previous identity and preview. Only the resolved pinned listing joined the source list for daily checks.

The game without a pin received a direct repository receipt. Two hidden console runs covered desktop approval and a trusted game on a virtual controller. A changed commit stopped a transfer. The next eligible revision appeared on the Updates shelf and installed under the same version label. After removal of the shop, the game retained its test progress and the original source remained available in Settings. Live public transfers and physical input remain open.

## Game discovery and shop folders

Build 41 measured the Discover controls at four window sizes. The notification labels fit, the last collection scrolled into view and a pointer click selected it. A thumbnail changed the focused listing’s picture. The preview wrapped in both directions. The About reader showed the package source. Contrast and forced color checks kept the current action visible.

On the original Gallery artwork, the hidden renderer counted 27 fades and six drifts. The console setting, simulated operating system motion preference and high contrast each suppressed all 33 animations. In separate [Linux ARM64 guest sessions](linux-arm64.md#build-41), bookmarks and notification choices survived a restart. The shelf’s refresh control opened checks for the selected source. No listing or game download was required.

The desktop review used a substitute picker for a collection of games. In a separate test, Refresh found two projects in Universal’s own MyCartridges folder. The player canceled one, launched the other and removed its library reference. Both files remained available. The host searches its own library and explicitly selected folders only.

The hidden console also imported a mapping from a synthetic public shop and copied a game from the shop’s reviewed revision. Trust allowed controller confirmation for the game. The mapping needed a desktop decision. The game launched after removing the shop.

A prior disposable console run stopped at a storage guard. A controlled test reproduced that error by removing a temporary browser directory during a check. Build 16 accepts a retired directory and still rejects a replacement, a link or loss of the profile root. The earlier error did not identify the exact guard.

## Public shop subscriptions

Both builds added a synthetic public shop from a typed address. The initial check read only its catalog and artwork. After a listing review the desktop build with the native channel helper installed Painter. Removing the shop left the game playable. Another shop with the same listing could not take over its updates. Re-adding the original source restored the route. After a reviewed update and a second removal, the game still read its previous progress.

The official test build replayed the shipped Gallery files through the reader. The sample build used a synthetic free catalog. Removing the Gallery survived reopening. Adding it manually kept the verified badge with game trust, controller permissions and daily checks off. A simulated clock exercised two eligible shops and up to four previews per Home visit. Real public transport and physical controllers remain unverified.

## Direct repository imports

The hidden Home editor submitted synthetic GitHub addresses by keyboard and pointer. A source review preceded any metadata request. The test rejected a branch URL, stale clicks and an interrupted review. Repeating a confirmation left one installation. The test imported a game and a controller profile. Only the mapping XML went into the controller folder.

The game declared a different upstream. Settings checked the original repository and applied a new commit at the same version. The updated entry page read a value written by its predecessor. A substitute file manager found the previous page in recovery. The native helper also rejected an exchange between a shop copy and a direct import. GitHub responses were simulated. No account, real package or existing library participated.

### Account access

Build 34 added optional GitHub CLI access to direct game and controller imports and checks. Access starts off at each launch. A native dialog defaults to Cancel. A reviewed source can be public or private. The helper checks the active login again before a transfer. Shops stay anonymous. See [the guest exercise](linux-arm64.md#session-access-on-the-desktop) for keyboard steps and the cancellation checks.

Synthetic private installs preserved the original route, visibility and previous copy after reopening. With access off, the installed game still played and public checks skipped its private address. Fixtures exercised a revoked approval and a changed repository. This leaves real accounts, credential stores and service behavior unverified. Universal asks again at launch instead of remembering account access across sessions.

## Update reminders and playtest requests

Build 52 shows the installed game or controller version beside the offer. A muted offer stays visible in Settings without contributing to the Home count. The daily option for installed packages covers the sources the user approved. Automatic shop checks still have their own approval.

A Node 22.12 run timed out waiting for an active console to confirm a playtest badge. Dropping the first directory notification reproduced the error. The command now signals the same request up to four more times within its five-second wait. The console claims the request before changing history. Even an interrupted response prevents another write for that request. A timeout still calls for checking the badge before trying again.

On Apple Silicon, 320 calls from separate processes ran eight at a time on Node 22.12 and 24.24. Each call marked one test ID exactly once. The cases covered normal delivery, duplicates, dropped notifications and a late listener. No request files remained. The test used disposable data and a local filesystem.

## Keyboard and controller panels

Build 51 checks that all six keyboard bindings and the full reset fit without scrolling. The shortcuts show Command on macOS and Ctrl on Windows and Linux. Clear and reset stay next to the matching binding. On the Mac, the editor, Controller Types, Change Order and Player were also checked with synthetic content at five window sizes from 850 × 510 to 1440 × 810.

In Change Order, a controller joining or leaving cancels the current move. A change in charge alone keeps the selection. When the last player leaves, the keyboard and mouse can reach Back. This follows the connection handler in [Console.swift](https://github.com/someone-in-texas/TeleOS-for-Mac/blob/fc3e814f16f52e65c06a2c87944fab8f150630aa/Sources/TeleOS/Home/Console.swift#L240-L258).

A Controller Types screenshot initially showed the previous import dialog. The check now waits for focus, desktop hints and paint before taking the snapshot. Virtual reports separately exercised player lights, vibration labels, a one-bar warning and the change to charging. Real controller, Bluetooth and screen reader checks remain open.

## Controller identities and playtest badges

Build 50 adds two commands for creators. From a Universal checkout, `npm run cartridge:unread -- example.bench` restores the blue update dot for a game in the starter library. Add `--bundle official` and use `teleos.comet-run` for Comet Run. In a custom preview use its `--profile` selection. The command only acts on an existing library. A running console writes its own change. With the console closed, the command takes the same library lock. A missing cartridge or library returns status 64. The checks used disposable histories.

The optional `npm run controller:list -- DEVICES_BUILD_ID` command prints mapping examples. Use it on a development machine only with permission to read the connected devices. The tests called the formatter with a virtual gamepad, checked the XML against both profile kinds and confirmed the public command refused the virtual helper. The hardware-enabled helper compiled separately. Its output still needs testing with real controllers on each OS. SDL does not distinguish the two Bluetooth transports in this list.

The [standalone preview checks](#standalone-preview-checks) found a Linux cleanup issue after the initial build. A command could leave an unused browser profile in the disposable home. Removing the directory at application exit still left an empty folder when Chromium finished starting. Universal `98048372cf555fc1ec8b6aa59b7490625c3ad24b` handles the request before browser startup. Both moved Linux previews on both architectures passed with the stricter cleanup check. The locally signed Mac preview also passed the disposable-home check. The raw Mac archives still fail signature verification.

## Switch input checks

Build 49 added an optional input reader for each of the bundled Nintendo Switch Pro and Wireless HORIPAD profiles. The hidden check used two synthetic devices. Both reached unchanged Comet Run 4.0.1 through the native helper with the expected ID, button, sticks and Switch layout. Disconnecting each device cleared the seat. The host displayed three bars. The game received no address, raw report, actuator or rumble capabilities.

Tests changed individual descriptor bytes, sent partial input and replies, reused the same path index across readers and restored an OS alias after a disconnect. The input reader sends no commands. The separate Swift comparison in `tests/mac-switch.cjs` covered 1,801 synthetic reports for each model. The output exercises below still use simulation.

The devices helper compiled for all six targets. The Windows builds used cross-compilation. No physical Bluetooth connection, radio setting, calibration read, light, vibration or sleep command was tested. On each native OS, confirm device permissions, delivery of reports without an initialization request, fallback timing and behavior when SDL groups different Bluetooth transports.

## Controller connections

The hidden console used a simulated pairing service and a settings stand-in. It checked desktop transitions, a double click, a stale action, player labels, a long device name and protected photo capture. Two simulated Switch links checked manual lights and sleep through the player panel. Only device removal ended the second connection.

Four C service tests used an in-memory BlueZ substitute on Apple Silicon. The optional Bluetooth helper compiled for all six targets. Its native device paths were never run. The Windows adapter leaves connection changes to Bluetooth Settings. The SDL helper has no device identity match for real paired seat labels. Actual discovery, permission prompts, connection changes, the 16-minute idle check and native desktop handoff remain open.

## Display and power checks

A hidden view using the interactive compositor started at the requested 1.5× zoom. The first script read 640 × 360 CSS pixels. A separate offscreen game kept its document through two display sizes and suspension while TV scaling changed. The offscreen surface can span the parent window before the first layout. Display additions, removal, wake and dialog cancellation were simulated.

An opt-in native reader returned a battery level without including it in the report. The hidden warning used synthetic data. A separate check compared 41,036 synthetic supply and warning results with the pinned Mac source. Four Linux reader tests ran against synthetic files on macOS. Only the Apple Silicon reader ran against a real OS power service.

## Standalone preview checks

Use the instructions in Universal's `docs/previews.md` at build 10. Supply the original ZIPs, extract each verified preview into a new empty folder and move it before checking. Use the inventory digest from the trusted build log. Run the smoke command only on a matching native desktop.

```sh
python3 -I tools/portable.py all --directory RUNTIME_ZIPS
python3 -I tools/portable.py all --directory RUNTIME_ZIPS --bundle official --theme
python3 -I tools/check_preview.py EXTRACTED_FOLDER INVENTORY_SHA256 --smoke
```

Both selections reproduced all six archives byte for byte on the same toolchain. The diagnostic previews included 208 payload files and the official test selections included 281. The generated notice index pointed to each included package’s notices. Both selections carried the disabled contributor default and excluded local settings. All 12 extractions matched the expected runtime contents and application files. Only the Apple Silicon previews ran. Both hidden console checks preserved their packaged files and removed the test home after process exit.

Build 30 regenerated both unsigned selections for all six targets. Each archive and its embedded inventory matched the recorded digests. The Linux versions ran from moved directories on [ARM64 in a virtual machine](linux-arm64.md#build-30) and [x64 under CPU translation](linux-x64.md#build-30). Windows binaries did not run.

**BUILD-01 failed.** On macOS, `codesign --verify --deep --strict Electron.app` exited 1 for both previews and the original development runtime. Its ad hoc signature expected a missing resource seal. These unsigned previews cannot satisfy release verification. No signing identity, system exception or installation change was used. Native installation, signing, rollback after a crash and the other desktops remain open.

### Local Mac development app

Build 19 also assembled a separate Universal app from the locked original runtime ZIPs. It checked all 14 executable headers and used ad hoc signatures on the new app and its nested code. Keep the failed portable check above separate. This path has no publisher identity or notarization.

```sh
python3 -I tools/mac_preview.py macos-arm64 --directory RUNTIME_ZIPS --smoke
python3 -I tools/mac_preview.py macos-arm64 --directory RUNTIME_ZIPS --bundle official --theme --smoke
```

Both test consoles ran natively in disposable homes. The starter app verified 239 files in its resource manifest and the official selection verified 312. The original production manifest stayed intact. Each app passed strict recursive verification before and after launch. A changed notice in a separate disposable copy caused verification to fail. Restoring the bytes made it pass again.

The same Mac built Intel apps with `macos-x64` and no `--smoke`. All four repeated builds matched their respective app inventory digests. Intel execution, clean-machine tests and release verification remain open. See Universal’s `docs/previews.md`.

## Installation in development

Build 35 also checked the player and creator commands from a new, independent Universal checkout. A developer created and validated a game in a path with spaces before installing any npm packages. With cached npm packages and Electron, `npm ci --ignore-scripts`, `npm run console:smoke` and `npm test` completed without the optional resource exports. The starter console left the project unchanged and created no interactive player profile. The player guide and agent instructions send game authors directly to the selected project.

Universal’s `docs/installation.md` describes an offline developer check. Run `node --test "tests/system-*.test.cjs"` in Universal to repeat all 31 tests on a matching desktop. The checks passed with Node 22.12.0 and 24.24.0. The development image reader also detected edits to regular files, the inventory and the directory membership after an initial read. Disposable keys, archives and a substitute native policy exercised approval, preservation of the previous selection, verification failure and delayed restart. A fixed Node script held and released a synthetic library in a separate process. No package supplied executable code to the test.

An installer child also exited without cleanup on both sides of the selection change. After a new process verified both versions and confirmed the previous installer had stopped, an explicit request kept the committed selection. Both versions remained available for inspection. A live owner, a changed image or an uncertain launch blocked further work. This test used development images and a simulated desktop policy.

## Evidence limits

The latest run covered all eight library orders, a session crossing midnight into leap day, an imported 11-byte controller mapping and the two bundled Switch profiles. The virtual helper cannot operate physical devices. Bluetooth input reports and output packets were simulated in memory. Hardware requirements with partial observations still need real controllers and native drivers on each target.

- The hidden window exercised the game, log and Home renderer. Dialog answers, focus changes, controllers, battery levels and some display changes were simulated. The test used a synthetic pilot in Comet Run 4.0.1, disposable local projects and the reviewed example shop. No other console or existing progress was involved.
- On macOS ARM64, WebGL pixels and local media checks ran with the compositor enabled. The sample measured offscreen scheduling. The backend came from Chromium. Independent hardware and display checks remain open. Audio output was muted. Hardware latency, speakers, screen readers, further desktop file pickers and visual equivalence remain open.
- The desktop check registered a disposable local shop, rejected edits during review, installed a game and a controller mapping and exercised the game after removing the subscription. Settings used simulated public metadata and clipboard responses. The interactive build can check approved public sources. Live package downloads, authentication, Git checkout updates, crash recovery and the native file manager still need separate review. Keep the release review pending.
- Run the same selection natively on each of the four primary desktops and both voluntary Mac targets. Use independent synthetic data on the official reference host for comparison. Review device evidence separately. See the [remaining slices](next/01-universal-parity.md) and [evidence rules](parity.md).
