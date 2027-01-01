# Linux ARM64 guest observations

**Virtualized ARM64.** The latest run used a Debian 13 guest on Apple Silicon. The guest executed ARM64 instructions directly. The [dashboard](../parity/README.md) labels these results **V**.

The virtual display could play and seek the test MP4. WebGL 2 was unavailable. A physical Linux ARM64 machine is still needed for graphics, sound, controllers, sleep and display changes. See the [evidence rules](parity.md) and the [x64 translation results](linux-x64.md).

## 3.0.3 build 100

An offline Debian 13.8 ARM64 guest on an Apple M5 ran Universal `4d032580d2e138004d2326fef2a7dc3cc0ad1611` with the X11 virtual display. The complete run passed 1,224 automated tests, 17 disposable Git checks and the packaged console test. It exercised the shared source fixtures, GitHub request limits, player decisions with synthetic controllers, the Developer Log and separate game updates with native channel markers.

Of 141 observations, 140 passed. The virtual display lacked WebGL 2, leaving `WEB-09.shader` blocked. This development result awaits [evidence review](../release/evidence.md). It covers neither real controllers nor hardware graphics.

## Build 75

[Build 75](../parity/results/linux-arm64-9d1248f.json) at `9d1248f4fd74bfecfac1ef7e471ee44ed2d4095c` passed 993 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 260 starter and 349 official application files matched the cross-builds.

The [Add Game and controller focus checks](universal-progress.md#add-game-and-controller-focus) confirmed the visible hints and initial actions in both Add Game menus. Switching from the desktop file action to a virtual controller moved focus to Play without launching a game. The GPU process exited with code 5 during the starter desktop check. The collector still completed and the console with virtual controllers and power reached shutdown in 84.9 seconds. WebGL 2 remains unverified on hardware.

## Repeat the checks

Use a clean Universal checkout at the revision above. In that checkout, follow `docs/targets.md` for the toolchain and `docs/resources.md` for the optional official inputs. Use a regular account with a working desktop session. Keep Electron's sandbox enabled.

```sh
npm ci --ignore-scripts
npm test
npm run targets
npm run build -- linux-arm64
npm run desktop:check -- --virtualized linux-arm64
```

After staging the official resources, run both commands below.

```sh
npm run build -- linux-arm64 --bundle official --theme --orbit
npm run desktop:check -- --virtualized linux-arm64 --bundle official
```

Choose the execution mode for the actual machine. Use `--native` on a physical ARM64 Linux desktop, `--virtualized` in a guest with the host's instruction set and `--emulated` under CPU translation. Review blocked checks in each report even when the command succeeds.

## Earlier runs

On 2026-12-24, Universal build 25 at `99f0fd3fcdc7a481fcf867898cba80b4426d68c9` ran the starter and reviewed official selection on an ARM64 Linux guest. See the [observations](../parity/results/linux-arm64-99f0fd3.json) and [evidence rules](parity.md). The V marker means the code ran inside a virtual machine. It earns no native release credit.

## Environment

- The host was an Apple M5 running macOS 27.2.1. [Apple Virtualization](https://developer.apple.com/documentation/virtualization/vzlinuxbootloader) booted the [Debian ARM64 cloud kernel](https://packages.debian.org/trixie/linux-image-cloud-arm64) with four virtual CPUs and 6 GiB of memory. The kernel and user programs ran ARM64 instructions without CPU translation.
- The test image used [Debian 13](https://www.debian.org/releases/trixie/) packages from the 13.8 stable index dated 2026-11-21. The archive and release signatures matched the [Debian keys](https://ftp-master.debian.org/keys.html). The compressed ARM64 package index SHA-256 was `5b9a010e6730e4019e90fcb81c92ad59f061955890d691b7d111637d3f8d3dab`. The test checked each selected package against that index.
- Linux 6.12.117, glibc 2.41, Node 24.24.0, npm 11.21.3, Python 3.13.5, Git 2.47.3, GCC 14.2.0 and CMake 3.31.6. The guest had its own shallow Git checkout at the stated revision. Both the checkout and the package tests used an ext4 volume backed by guest memory.
- The session used [Xvfb](https://manpages.debian.org/trixie/xvfb/Xvfb.1.en.html) at 1600 × 1000 with 24-bit color and a private D-Bus session. Only loopback was present. There were no shared folders, physical devices, GPU, system bus or speakers. The guest received the reviewed inputs, locked npm archives, Linux Electron distribution and SDL source before boot. An unprivileged user installed dependencies offline inside the guest. Electron's sandbox stayed enabled.

The collector exercised a hidden probe, game, three storage processes and Home per selection. The 713 tests passed. The starter and official reports contained 11 and 13 observations. Comet Run 4.0.1 reached 42 stars over 14 courses with 12 upgrades and 9,875 matching replay samples. The video test verified pixels after three seeks. WebGL 2 was unavailable. The display used software compositing. Warnings about missing system bus and audio devices matched the guest configuration.

For the additional checks, follow Universal's `docs/controllers.md`, `docs/console.md` and `docs/updates.md`. Use the IDs printed by your own builds of the **virtual** SDL helper and the power and channel helpers. The desktop checks used synthetic approvals and local files. Public catalog and update responses came from fixtures.

Both SDL 3.4.22 helpers compiled for ARM64. Only the virtual build ran. Its driver table contained the virtual joystick driver alone. It exercised seats, input reports, consent, reconnect and rumble requests. The power reader returned no internal battery. The Bluetooth helper compiled. Its BlueZ tests used a substitute service. The channel helper exercised extended attributes and folder exchanges. The 40 replacement checks included ten abrupt process exits. Fourteen Git checks used only disposable repositories. No production installer, pairing, driver changes or device output ran.

[Build 26](../parity/results/linux-arm64-74ec7d7.json) repeated both selections in a new guest with 723 unit checks, 48 installation and replacement checks and 14 Git checks. Eight new process exits covered the first activation of a game or controller. The desktop exercised a fresh review of both packages after a failed settings write. The virtual controllers exercised their normal installation path. The graphics restriction persisted. A separate diagnostic found Mesa 25.0.7 using llvmpipe on the virtual X display. Chromium still reported WebGL 2 as blocked.

## Build 30

[Build 30](../parity/results/linux-arm64-a97aa75.json) used Universal `a97aa7552820983c6e164d7b22f0ebc56cbc09b0`. Both desktop reports and both console variants passed. The larger console run used the virtual controllers, power and channel helpers and exported test snapshots. The smaller run used desktop controls and the channel helper. All 744 unit, 48 installation and 16 Git checks passed. New Git cases checked required files at a candidate revision before advancing the disposable checkout.

The game checks played the full red, green and blue clip, then sought to three observed media times. WebGL 2 remained unavailable. At the preceding runtime commit `085276e`, separate runs interrupted the video check and an open synthetic game. Each reported the expected assertion and exited with status 1.

The first attempt to check both [standalone previews](universal-progress.md#standalone-preview-checks) in one 6 GiB guest exhausted the memory backing its temporary volume while extracting the second archive. That run failed. A fresh 10 GiB guest ran both on ext4. Each archive matched the host digest before extraction. The checker verified every file in a moved folder whose name included spaces and Unicode, started the included console, then confirmed the temporary home had closed and been removed. The checker detected an extra file after each test and accepted the original contents again after removal. These were unsigned development builds.

A separate Wayland check used Weston with its headless backend and software rendering. The X display was unset for Electron. The probe and Signal Bench passed. The hidden console check failed when the 1152 × 685 Home image did not match the 1152 × 648 Developer Log image. The compositor had no input seat. This failure is separate from the X11 results above.

## Build 31

[Build 31](../parity/results/linux-arm64-b8db2a8.json) at `b8db2a8540ca2d703f61635f469c5ce2607f16c3` completed the 753 unit, 48 installation and 16 Git checks. The expanded starter report returned 35 virtualized observations and the official selection returned 37. Each also returned one blocked graphics check. The MP4 checks passed. WebGL 2 was unavailable. The hidden views now exclude the native frame and check their viewport against the content size.

### Visible console

The following experiments used 10 GiB guests with synthetic keyboard input. Openbox managed a 1600 × 1000 X11 desktop. A separate session used Weston 14.0.2 with software rendering and a 1536 × 864 output nested inside Xvfb. Electron connected directly to Wayland in that session with the X display unset. PulseAudio 17.0 had one virtual stereo output. No host display, audio input, folders or controllers were connected to either guest.

Start the reviewed selection with `npm run console -- --bundle official --theme` on an isolated test desktop. Use a fresh development checkout. This command keeps test state between launches.

1. Launch Comet Run. On X11 begin First Light with a synthetic pilot. Take a photo with Ctrl+Shift+S. Minimize with Ctrl+M during the flight. Reactivate the window. Home should show the suspended game. Ctrl+Return should return to the same flight.
2. Enter full screen with F11, then open Home with Ctrl+H. Take another photo and leave full screen. Use Ctrl+Q. On X11 press Return on Cancel, resume and verify the in-progress course. Go back to Home, quit again, choose Close Game & Quit, then relaunch. Press V to inspect both photos. On Wayland the game photo was taken on the title screen and Home was opened before entering full screen.
3. On X11 resize the window, close it and relaunch. Check the restored geometry.

On X11, one second of 48 kHz signed 16-bit stereo at each step yielded an RMS amplitude of 2356.7 in flight, zero while minimized, 520.8 at Home after reactivation and 2533.7 after resume. These are raw sample units at the virtual sink. No listening test ran. Cancel preserved the flight. Both the original 1408 × 819 window and a custom 1000 × 610 window survived relaunch.

The reopened grid on each desktop showed both images, newest first. PNG metadata attributed the game to Comet Run 4.0.1 and the shelf to TeleOS Home. X11 captured the game at 1408 × 792 and Home at 1600 × 973. The window manager reported 1600 × 1000 in full screen, leaving a **27-pixel discrepancy**. That run left HOST-03 blocked. Wayland captured the game at 1304 × 734 and Home at the full 1536 × 864.

Earlier trials found a stale game view and lost keyboard focus on X11 restore, a window that grew by one menu bar per launch and a Wayland receipt that suspended play. The corrected X11 window retained focus on an unrelated active window in a separate background restore test. Wayland now presents notices inside the window, away from a moving pointer. Check touch, simultaneous clicks, native menus and real display changes separately.

## Build 32

[Build 32](../parity/results/linux-arm64-938f77b.json) at `938f77bdae8c47084cd73e1883956f897c233933` ran 757 unit tests, 48 installation and replacement checks and 16 Git checks. The starter and official reports returned 36 and 38 observations respectively. WebGL 2 remained blocked in each.

### Full-screen captures

A repeat at `86f33eed52a6f5b2230f5c8e7697c3e694d6be23` reproduced the 27-pixel error in both the game and Home. The window changed size before its menu bar disappeared. The second change reached the content view. Universal now listens to that event and lays out the child views again.

Use the same X11 setup as build 31. Launch Comet Run, press F11 and confirm the full-screen flag through the window manager. Capture the game with Ctrl+Shift+S. Go Home with Ctrl+H and take a second photo. Leave full screen, resume the game with Ctrl+Enter, repeat the full-screen cycle and close the console. Both resulting PNGs measured 1600 × 1000. One identified Comet Run 4.0.1, the other Home. This still leaves physical displays, scale changes, external speakers and independent Mac comparison open.

## Build 33

[Build 33](../parity/results/linux-arm64-7766a49.json) at `7766a497de00c03137189e7c1201855a3cc1a490` exercised the native GTK dialogs. An earlier X11 trial selected a valid file but focus returned to the parent just after the dialog completed. Universal now waits up to 250 ms for the parent to regain focus and rechecks the desktop state before using the result.

Use the two display setups from build 31 with `npm run console -- --bundle official --theme linux-arm64`. Make a disposable copy of the Signal Bench fixture outside the checkout in a folder containing spaces. Record the checksums of every file.

1. On Weston, press Ctrl+O, choose **Add Manually** and select the local option. Use Ctrl+L to enter the path to `cartridge.xml` and Alt+O to open it. The review identified Signal Bench and selected **Cancel**. Pressing Enter kept the library unchanged. Repeat the selection, approve the addition and quit. Exactly one local registration remained and all checksums matched.
2. On Openbox, use a separate test game containing a file input and a download link backed by a text Blob. Have it show the selected name and text, then prepend `echo ` to the selected text for export. Use a clean folder with one file named `Lake test.txt` containing `evening tide` without a newline.
3. Use the pointer to open the manifest, approve the game and select the input file inside it. Both the name and text reached the game. Save to `Result Log.txt` and verify the 17 output bytes. Try a second export to the existing input name. The host refused the transfer. The two files still contained the expected data after quit and the test game’s files matched the original checksums.

The guest had no external filesystem access. Repeat with physical keyboards, accessibility tools and other desktop file pickers before relying on those paths.

## Build 34

[Build 34](../parity/results/linux-arm64-667d6a3.json) at `667d6a33a21bb63b45a48f04d7f16487ca4e842a` passed 787 unit, 50 installation and 16 Git checks. The public and private repository fixtures used simulated GitHub responses on ext4. The desktop reports returned 35 and 37 virtualized observations, respectively, plus one blocked graphics check each.

### Session access on the desktop

Use the Openbox session above with the official bundle, the theme and the channel helper. Follow Universal’s account access instructions in `docs/updates.md`. In this isolated experiment, a substitute CLI and an empty configuration folder had paths containing spaces. The program accepted only the expected command and environment, counted calls and either waited or returned a synthetic value. No account, external filesystem or network was available.

1. Open **Settings → Updates → GitHub CLI access**. Press Enter at the native dialog. Cancel had focus and the program received no call.
2. Approve a delayed reply and press **Cancel login check**. A later approval switched access on. Automatic checks remained off. Turn access off, approve again and restart. Access returned to Off. Only the three deliberate approvals reached the program.
3. In a fresh run, approve access once. Under **Add Game → Add Manually → From GitHub**, enter a sample address. The review explained use of the active login. Under **Manage Shops → Add Shop from GitHub**, the review specified a public repository. Both selected Cancel. Dismissing both left the call count at one.
4. Check the saved preferences and console log for the fixture value and paths. Neither contained them. Inspect the exact command and environment separately in Universal’s `tests/github-cli.test.cjs`.

## Build 35

[Build 35](../parity/results/linux-arm64-1d9d0e8.json) at `1d9d0e8bd0ae18415911a5a7781e04dcc4c6453c` passed 794 unit, 50 installation and 16 Git checks. The two desktop checks produced 36 and 38 observations. Both completed the local game check with a 4,096-byte controller panel selector. The renderer inserted a single button. The virtual controller, power and update checks ran with the optional resources. The physical device helper was compiled only.

### Player and creator steps

Use a new, unprivileged Universal checkout with its locked dependencies and no optional exports. On X11 with Openbox, run `npm run console`.

1. Start Signal Bench and press Enter twice. At Pulse 2, press **Ctrl+Enter**. Home showed **Suspended**. Resume and press Enter once. The game reached Pulse 3. Quit and confirm.
2. Follow the game authoring guide to create and check Harbor Lights in a new personal directory. Keep a digest of each file. Start the console again and choose **Add Game → Add Manually → Choose Local**.
3. In the GTK chooser use **Ctrl+L** to type the path to the new game’s `cartridge.xml`. Activate **Open**. In this session the Open accelerator was **Alt+O**. The approval sheet opened with **Cancel** focused. Choose **Add to Library**.
4. Verify that the new cover is selected, start the game and use an arrow key and Enter. The puzzle recorded one turn. After quitting, all project digests still matched. The worktree remained clean.

### Desktop accessibility diagnostic

On the X11 setup, an AT-SPI 2.56.2 listener saw the active frame but no named controls even with the session’s screen reader preference on. A separate experiment added Chromium’s `--force-renderer-accessibility` to the Electron launch. The listener then saw the new game’s name and player count, Play Game, the Home music setting and a selected photo with its capture time. Escape restored cover focus from each panel. This checks desktop events only. Spoken announcements still need review.

Both **Shift+F10** and right-click opened the cover menu. Down and Enter opened Game Details. **Show in Folder** selected `cartridge.xml` in Thunar 4.20.2. **Ctrl+Shift+S** captured Home. In Gallery, **Show MyPhotos in file manager** opened the folder containing the PNG. The guest had no access to a personal desktop, library or display.

## Build 36

[Build 36](../parity/results/linux-arm64-5406c68.json) at `5406c68fb366e83e3414ac045c6e193db4aeb45e` repeated the offline run. The 804 unit checks, 50 installation and exchange checks and 16 Git checks passed. Both SDL helpers compiled. The synthetic input, power and channel check reached shutdown in 67.7 seconds. The separate channel run reached it in 19.1 seconds. These elapsed times begin when the console check starts and include the actions leading up to shutdown. They do not measure game startup.

The starter and official desktop checks produced 36 and 38 valid observations. Both kept WEB-09 blocked. The console tests used hidden surfaces. The validator accepted signed zero and the single-digit positive forms used by the pinned Mac command. Actual controller input, a physical display and audible sound remain open.

## Build 37

[Build 37](../parity/results/linux-arm64-409ee00.json) at `409ee00d82a4ba9fe68fe7c778ad0c3adfff2f8c` passed 807 unit, 50 installation and 16 Git checks. The two hidden desktop runs produced 36 and 38 valid observations, both with WEB-09 blocked. Both SDL helpers compiled. The combined check with snapshots, virtual controllers, power and channels reached shutdown after 65.6 seconds. A second run with channels reached shutdown after 21.1 seconds.

### Focus and screen reader checks

A disposable Debian 13.8 ARM64 guest ran Orca 48.1 and Speech Dispatcher with output routed to a null sink. The checks compared Orca’s requested speech with desktop focus, screenshots and the resulting game state. Speaker output, braille and a physical session still need review.

Start the screen reader before opening Universal. Use the starter selection and a fresh profile. The X11 run used `npm run console`. The Wayland run used a nested Weston compositor and `node tools/run.cjs --console linux-arm64` with the X11 display removed from the app environment. Both runs used the session preference for automatic detection.

1. Focus Signal Bench and press **I**. Orca announced Play Game. **Escape** returned focus to the same cover.
2. Press **Ctrl+Shift+S**. Orca announced “Screenshot saved.” **V** opened Gallery and announced the photo. **Escape** returned to Home.
3. Press **Enter** to play, then **Enter** to send a test pulse. **Ctrl+Enter** suspended the game. **Backspace** focused Cancel. **Escape** preserved the session.
4. Press **L** for the Developer Log and **Tab**. Orca announced “Start the check link.” The accessibility tree reported focus in both the log and its separate toolbar. **Escape** returned to the suspended cover.
5. Resume and send another pulse. The counter read 2. Suspend again and press **Backspace**, **Down**, **Enter**. Both the highlight and speech identified Close Game. The cover lost its Suspended label.

A separate X11 run used the desktop accessibility actions and simulated input. All six native menus opened. The selected game’s context menu opened with **Shift+F10**. Show in Folder selected `cartridge.xml` in Thunar. The Launch menu gained Resume Game after suspension and returned to the same session. Cancel dismissed the Power dialog.

## Build 38

[Build 38](../parity/results/linux-arm64-99ad80e.json) at `99ad80eb9453db81120965d835df534225933aba` passed 813 unit, 50 installation and 16 Git checks. The starter and official desktop checks produced 36 and 38 observations. Both verified MP4 pixels after three seeks and kept WEB-09 blocked on WebGL 2. The combined console check reached shutdown at 65.3 seconds. A separate channels run reached it at 19.2 seconds.

A local game included inline text and a CDATA version. Two input selectors each occupied 4,097 bytes. One mounted a single controller button. The other temporarily disabled the game’s own button during simulated full screen. Forgetting the game left both files intact.

### Audio capture

A separate X11 run used Signal Bench with the official theme and Orbit Arcade. Route PulseAudio to a fresh null sink and record its monitor with `parec`. Keep the demo silent during play. Compare the time immediately after each action with silence during settled play. The 20 recordings included Home, mute, launch, a screenshot, suspension, resume, volume changes, restart, Discover and the sound switch.

Home music, the screenshot cue and shop audio reached the sink. Both launch and resume were silent with sounds on. The test observed samples from a virtual device. Speaker routing, latency and perceived quality require physical testing.

## Build 39

[Build 39](../parity/results/linux-arm64-ae0eb78.json) at `ae0eb780dd5e94f8c69fc8e307e5ccb4ea06b107` passed 827 unit, 50 installation and 16 Git checks under X11. The desktop checks produced 36 and 38 observations. The official console ran both with the channels helper alone and with virtual controllers, power and channels together. The five window sizes included an 860 × 708 case where an earlier font calculation clipped wide letters. A second capture request kept the inline thumbnail hidden when the first request ended.

### Audio after the launch fix

With the same null sink and demo as build 38, the test captured 20 intervals. With Home music off and sound effects on, launch, resume, shutter and return to Home all produced samples. The silent demo returned to zero. Turning effects off silenced those actions. Turning Home music back on restored the loop after a restart. Muting and unmuting the selected shop silenced and restored its music. A physical route, headset switch and perceived latency still need a listener.

## Build 40

[Build 40](../parity/results/linux-arm64-2224617.json) at `222461712ada6d7ce108ef0271a6fb9c82be9505` passed 837 unit, 50 installation and 16 Git checks on X11. The starter and official desktop checks produced 44 and 48 observations. Both recorded the WebGL 2 block. The combined check exercised simulated controllers, power and channels. Five command-line errors returned 64, including a missing package and an unsupported catalog format.

### Discover on X11 and Wayland

Two separate sessions ran the visible console with the official bundle and Orbit Arcade under X11 and nested Weston. Only loopback was available. Each used a fresh library. Synthetic keys moved to the fifth game, changed shelves and returned to Sustain. Orbit Relay showed About and both preview images. The previous and next keys wrapped in both directions.

I inspected 20 frames per session and checked saved preferences between launches. Both sessions reopened on Orbit Arcade with its reminder and mute saved and notifications off. Wishlist retained Sustain and Orbit Pad. Visiting each listing cleared the reminder. Removing the controller bookmark left Sustain in place. These checks used a virtual keyboard. They do not establish physical controller or display behavior.

## Build 41

[Build 41](../parity/results/linux-arm64-2cf8c9a.json) at `2cf8c9a2df372a6591d5a229ec712200f8916778` passed 850 unit, 50 installation and 16 Git checks in the isolated guest. Both desktop reports validated with 44 and 48 observations. WebGL 2 remains blocked on the virtual display.

I also ran the visible application with fresh libraries in X11 and nested Weston, with only loopback networking. Each session captured 25 frames with a recorded digest. An earlier run had clipped the unread control in X11 and the notification label on Wayland. Both full labels fit in the revised selector.

Backspace on the Gallery shelf opened its checks. Escape returned to the shelf. Moving to a different collection and back restored Sustain. The fourth thumbnail, Check Preview action, second page of About for Orbit Relay and wraparound previews were all reachable. The Home reminder, muted Orbit Arcade and saved wishlist survived a restart. Both saved items opened. Removing Sustain left Orbit Pad, and visiting the shop cleared its reminder. No physical pad, speaker or display was tested here.

## Build 42

[Build 42](../parity/results/linux-arm64-45bc80e.json) at `45bc80e05baafa86ed15c543d32b40ce39a70143` passed 857 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 52 and 56 observations. The virtual controller, power and channels check reached shutdown in 66.1 seconds. WebGL 2 remains blocked in this environment.

### Settings across a restart

The last interface commit before the expanded checks, `177c92eb905b034d7a288081e901f84c59e988e4`, ran in separate X11 and nested Wayland sessions. Each used an empty library and the optional official theme, Gallery and Orbit example. Only loopback networking was available. Each session captured 24 frames with verified digests.

Synthetic keys opened Settings. Home music stopped at five, cycled to Off and rose to three. Right on Menu sounds kept that row selected. Manage Shops showed the Gallery source and its trust state. Down selected Orbit Arcade. The final Settings row scrolled into view and opened the console log.

The shortcut editor identified a conflict with Home and reserved Ctrl+Q for Quit. After restart the console opened full screen. The music level, Menu sounds, Menu haptics, TV scaling and Reduce motion choices persisted. Ctrl+D opened Controllers and an individual reset restored Ctrl+K. The final state stored a music level of four with motion reduction and full-screen startup off. The shortcut override was absent. Check keyboard layouts and physical display changes on a native desktop.

## Build 43

[Build 43](../parity/results/linux-arm64-6124018.json) at `61240186034f00c61ffc847191ef1f2f49e60561` passed 870 unit tests, 50 installation checks and 16 Git checks. The starter and official desktop reports contained 64 and 68 observations respectively. Both marked WebGL 2 blocked on Xvfb. The combined simulated controller, power and channels run reached shutdown in 81.1 seconds. The separate channels run reached it in 27.0 seconds.

The guest checked the offline inputs, created a game, controller and shop in a disposable workspace and refused a second creation at each path. The payloads matched the same revision built on Apple Silicon. The [development checkpoint](universal-progress.md) separates the desktop checks from the portable tests and the direct Swift comparisons. The 103 virtualized results accumulated across builds leave eleven requirements blocked. All 114 still need native verification.

## Build 44

[Build 44](../parity/results/linux-arm64-bf15e1b.json) at `bf15e1b02337378bc73f73826e0de1ecf050b64b` passed 874 unit tests, 50 installation checks and 16 Git checks. The starter and official desktop reports contained 64 and 68 observations. Both marked WebGL 2 blocked on the virtual display. The two builds matched the application files and notice indexes checked on Apple Silicon.

Chromium opened a game with a percent sign in its entry name. The guest read distinct files for a space and the literal characters `%20`. See the [reader comparisons](universal-progress.md#literal-filenames-and-release-metadata). The combined virtual controller, power and channel check reached shutdown in 74.6 seconds. A second run with channels alone reached shutdown in 27.9 seconds.

## Build 45

[Build 45](../parity/results/linux-arm64-c2561c1.json) at `c2561c1b0fc16c51a37e503b2a172e20a3d68bc0` passed 881 unit tests, 50 installation checks and 16 Git checks. The starter and official desktop checks recorded 64 and 68 observations. WebGL 2 remained unavailable on the virtual display. All 251 starter files and 340 official files matched the corresponding Linux output built on Apple Silicon.

The [controller and review checks](universal-progress.md#controller-rounding-and-update-review) included two motor step boundaries sent through the game bridge. A separate 64-item update review used the compiled channel helper. Marking the last controller folder as pinned and putting the same XML back invalidated approval before any network request. The combined controller, power and channel check reached shutdown in 72.5 seconds. The run with channels alone reached shutdown in 24.9 seconds.

## Build 46

[Build 46](../parity/results/linux-arm64-867b829.json) at `867b829b9ca6a491b5cf00648fe304322429b098` passed 886 unit tests, 50 installation checks and 16 Git checks. The starter and official desktop checks produced 64 and 68 observations. All 251 starter and 340 official file digests matched those built on Apple Silicon for this target. WebGL 2 remained unavailable on the virtual display.

The [comparison suite](universal-progress.md#profiles-and-dynamic-controls) replayed 2,151 personal controller declarations and 509 shop catalogs. Chromium repeated the dynamic button cases with Signal Bench and Comet Run. Input reports and file choices were synthetic.

## Build 47

[Build 47](../parity/results/linux-arm64-1d6a413.json) at `1d6a413a5e27d0469f87dd77713bc15f90b29a35` passed 895 unit tests, 50 installation checks and 16 Git checks. The starter and official desktop checks produced 64 and 68 observations. All 252 starter and 341 official file digests matched those built on Apple Silicon for this target. WebGL 2 remained unavailable on the virtual display.

Three [profile previews](universal-progress.md#library-and-developer-profiles) used separate temporary homes. The empty shelf returned to Add Game after a personal game was removed. Two other profiles each contained two games. The comparison suite replayed seven library scans and 245 shelf arrangements from the pinned Mac readers.

## Build 48

[Build 48](../parity/results/linux-arm64-f1aa5d4.json) at `f1aa5d4677185caec14358efa02500131bfaaa3e` passed 901 unit tests, 50 installation checks and 16 Git checks. The starter and official desktop reports contained 64 and 68 observations. The 253 starter and 342 official file digests matched the cross-builds. WebGL 2 remained unavailable on the virtual display.

The [catalog and library checks](universal-progress.md#catalog-refresh-and-library-focus) exercised saved catalogs after a simulated failure, badge recovery on the next successful check and keyboard focus after a change of order on three profiles. The filter checks used synthetic colors and line patterns. Only the Mac run compared rendered pixels against Core Image.

## Build 49

[Build 49](../parity/results/linux-arm64-44ef155.json) at `44ef1554304bbc2d05d7a1631720372d43d62daa` passed 907 unit tests, 50 installation checks and 16 Git checks. The starter and official desktop reports contained 64 and 68 observations. All 254 starter and 343 official file digests matched the cross-builds. WebGL 2 remained unavailable on the virtual display.

The [controller check](universal-progress.md#switch-input-checks) drove two synthetic Switch devices through the virtual helper into unchanged Comet Run. Both reported the expected buttons and axes with no actuator. The OS devices helper built separately. Physical checks remain blocked.

## Build 50

[Build 50](../parity/results/linux-arm64-8a18cc8.json) at `8a18cc83963ba295d48b2b8e2d5f69cbe85b60f4` passed 922 unit tests, 50 installation checks and 16 Git checks. Both desktop reports ran, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds. The controller list used synthetic data. Real controller checks and WebGL 2 remain open.

After the [badge command cleanup](universal-progress.md#controller-identities-and-playtest-badges), the guest extracted and moved two new standalone previews built at `98048372cf555fc1ec8b6aa59b7490625c3ad24b`. Each ran twelve command cases, including a missing library, invalid inputs, a successful offline mark and six responses from a simulated lock owner. No command profile, pending request or save change remained. The package check rejected an unexpected file and succeeded after its removal.

## Build 51

[Build 51](../parity/results/linux-arm64-a6b48d1.json) at `a6b48d1da5057bb530c27a432a57f9cbf4a0b7ef` passed 926 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [keyboard and controller checks](universal-progress.md#keyboard-and-controller-panels) covered shortcut spacing, focus on an imported profile, a virtual promotion to Player 1 and recovery when a controller joins or leaves. Battery and vibration labels used synthetic reports. Physical devices and WebGL 2 remain open.

## Build 52

[Build 52](../parity/results/linux-arm64-8068afd.json) at `8068afd44038ddc7c7d186de6907e607002a09ed` passed 931 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [update and playtest checks](universal-progress.md#update-reminders-and-playtest-requests) covered the installed and offered versions, a muted reminder and a lost notification from a temporary library. Physical hardware and WebGL 2 remain open.

## Build 53

[Build 53](../parity/results/linux-arm64-668b78e.json) at `668b78e7836e059031e67326d6b25b70824a2acd` passed 934 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [Gallery checks](universal-progress.md#gallery-verification-and-developer-notes) covered a saved developer excerpt over two pages, a failed refresh and a new Gallery subscription. Physical hardware and WebGL 2 remain open.

## Build 54

[Build 54](../parity/results/linux-arm64-c4d067d.json) at `c4d067d4491f6a173dafc7e8c19656cbc20ccbc8` passed 934 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [Play Stats and repeat builds](universal-progress.md#play-stats-and-repeat-builds) covered the active rank after a refresh, a removed game, changed notices and a modified index. Physical hardware and WebGL 2 remain open.

## Build 55

[Build 55](../parity/results/linux-arm64-531617a.json) at `531617a0e1001e775e6187907ff9fd6ce634eec4` passed 937 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [speech and development link checks](universal-progress.md#spoken-play-times-and-development-links) covered Play Stats, a linked minimal selection and a portable build without a checkout record. Orca read full play times on X11 and nested Wayland. Physical devices and WebGL 2 remain open.

## Build 56

[Build 56](../parity/results/linux-arm64-317eb2f.json) at `317eb2f9d0381481d74c2c6b231f2b45029618a5` passed 941 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [reader and controller checks](universal-progress.md#developer-log-and-standalone-controllers) covered measured scroll and zoom, spoken calendar controls, local build records and relocated controller previews. Device builds stayed idle. Physical hardware and WebGL 2 remain open. Four of 24 playtest requests in a separate diagnostic left an empty temporary browser profile.

## Build 57

[Build 57](../parity/results/linux-arm64-762b6c0.json) at `762b6c063f2fd8d9548a094a3fffe404ace7c1da` passed 945 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [standalone service checks](universal-progress.md#managed-installs-and-playtest-badges) covered simulated replies to a second console process, moved previews and separate managed install and battery helper selections. Actual battery changes, controllers and WebGL 2 still need native checks. The two moved previews passed the service checks. The device helper was not started.

## Build 58

[Build 58](../parity/results/linux-arm64-be5d1b9.json) at `be5d1b9f87cfdd65e17304b381acb2f55f4629f8` passed 949 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [revision checks](universal-progress.md#unread-badges-on-older-records) compared 7,700 update decisions with recorded results from the public Mac source. Physical controls, software graphics limits and real screen readers need native review.

## Build 59

[Build 59](../parity/results/linux-arm64-a9ab4c5.json) at `a9ab4c50a43ee53adbebb324eb868dc984acd8fc` passed 954 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [wheel navigation checks](universal-progress.md#wheel-navigation) covered separate scroll steps, momentum and axis changes on Home, in Gallery and in Discover. Check a physical mouse and trackpad on the target desktop.

## Build 60

[Build 60](../parity/results/linux-arm64-3287bbd.json) at `3287bbdac3805cfb52246e3f2334de77fc7e81d4` passed 956 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [application staging checks](universal-progress.md#application-staging-and-profile-checks) covered a fresh build and reuse of reviewed files. Storage checks used temporary profiles. Physical controllers and display behavior still need desktop checks.

## Build 61

[Build 61](../parity/results/linux-arm64-8ce3e09.json) at `8ce3e0987d5266464c104a948763172b45bf6e37` passed 957 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [bundle file checks](universal-progress.md#direct-bundle-reads-and-writes) covered short binary writes, existing files and closing descriptors after failures. The two application file lists matched the cross-builds. The profile schema stayed at version 1.

## Build 62

[Build 62](../parity/results/linux-arm64-44e7da4.json) at `44e7da438c351cd0b7ac94a2bf3a2eb0feb12404` passed 957 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [Home shelf](universal-progress.md#home-shelf) checked motion and focus on Home. Presenting the same view twice caused no shelf mutations. A single row moved in normal motion and stayed still with reduced motion. A separate run with all three optional helpers together completed after reaching Shutdown at 44.1 seconds.

## Build 63

[Build 63](../parity/results/linux-arm64-792eaf0.json) at `792eaf0ac9541643719320c1b6f8710e1ae3c81a` passed 958 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [Home checks](universal-progress.md#long-shelves) tested a shelf of 128 games, a long genre and repeated updates to the Home header. Add Game reached the last slot, the first visible slot stayed aligned within half a pixel and the second identical presentation made no changes to the Home elements.

## Build 64

[Build 64](../parity/results/linux-arm64-19d6d58.json) at `19d6d58725612ce3738a1cb8e94ea8f8a9c0dd7d` passed 961 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [Neon Glow checks](universal-progress.md#neon-glow-on-thin-lines) covered translucent bands, a partial final row and vertical and horizontal samples from a Mac comparison. This guest used the recorded expectations. Display output and color profiles still need comparison on hardware.

## Build 65

[Build 65](../parity/results/linux-arm64-1c52f8f.json) at `1c52f8fb61ff7460d3fcfb637f712ff986aa73af` passed 969 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [display, accessibility and color checks](universal-progress.md#mixed-display-scales) kept repeated launch and close messages stable in Chromium. The 72 portable image digests matched the Apple Silicon results. The desktop collector used Xvfb.

## Build 66

[Build 66](../parity/results/linux-arm64-e62728c.json) at `e62728ce086b36ec3e35c6668303fd9ba1aa8d43` passed 973 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [window placement and Developer Log photos](universal-progress.md#developer-log-photos-and-window-placement) checked the toolbar and page sizes at fractional scales and applied the display rules in Xvfb.

## Build 67

[Build 67](../parity/results/linux-arm64-f9b5fba.json) at `f9b5fba6e3f46a25964144b2ffec2a0cf2654028` passed 979 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 257 starter and 346 official application files matched the cross-builds.

The [Developer Log recovery and local shop workers](universal-progress.md#developer-log-recovery-and-local-shop-workers) exercised keyboard focus between the log and toolbar, a failed read with a suspended game, and reopening a local shop.

## Build 68

[Build 68](../parity/results/linux-arm64-efb2341.json) at `efb2341bcdf015cdb732773f2231880bd5301d96` passed 980 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 257 starter and 346 official application files matched the cross-builds.

The [Developer Log and controller checks](universal-progress.md#retry-focus-and-linux-controller-connections) covered Tab and Shift+Tab in the retry dialog. Separate X11 sessions used SDL and software controllers with the kernel input and force feedback interfaces. Real devices remain unverified. A graphics process exited unexpectedly during the combined controller check. Chromium continued and the console finished. Review the graphics warning separately.

## Build 69

[Build 69](../parity/results/linux-arm64-262b8af.json) at `262b8af62c4f4194bcc8d177b987e2a733fb4f03` passed 983 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 257 starter and 346 official application files matched the cross-builds.

The [controller discovery and playback checks](universal-progress.md#controller-discovery-and-playback) used generated profile inputs and silent audio players. Separate tests ran the SDL device reader in a minimal guest without a device manager.

## Build 70

[Build 70](../parity/results/linux-arm64-ee6cea4.json) at `ee6cea417fe31d6221da50c7a218de7625dae21b` passed 983 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 257 starter and 346 official application files matched the cross-builds.

The [Web Audio and frame timing checks](universal-progress.md#web-audio-on-home-and-resume) used a managed game and the unchanged Comet Run cartridge. The sound check used silent players and the guest had a virtual display.

## Build 71

[Build 71](../parity/results/linux-arm64-919198c.json) at `919198cbc1dfc958679622c6f1c9b1e07e7987f3` passed 984 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 259 starter and 348 official application files matched the cross-builds.

The [Home and shop music checks](universal-progress.md#home-and-shop-music) followed the actual loop players with the speaker output muted. Separate runs covered the theme and two shops. On the first attempt, the linked console check with virtual controllers began shutdown after 87.9 seconds and reached the 90-second limit before exit. Other test and packaging jobs ran at the same time. The same guest image passed on retry with the original time limit. Shutdown began after 78.7 seconds.

## Build 72

[Build 72](../parity/results/linux-arm64-9f2cb96.json) at `9f2cb96733994a48db6c0cf007ae55866ba384c5` passed 985 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 259 starter and 348 official application files matched the cross-builds.

The [Developer Log and USB checks](universal-progress.md#developer-log-links-and-usb-input) covered canceled links and focus in the log toolbar. Separate guest sessions used the devices helper with a simulated USB controller.

## Build 73

[Build 73](../parity/results/linux-arm64-96bc75b.json) at `96bc75b545c7164e239b4228f759bd5db95acc6b` passed 985 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 259 starter and 348 official application files matched the cross-builds.

The [Linux controller discovery checks](universal-progress.md#linux-controller-readers-without-udev) included a separate session with simulated USB reports on a system without udev. A fresh press after reconnect appeared in the first Signal Bench seat.

## Build 74

[Build 74](../parity/results/linux-arm64-7a4e252.json) at `7a4e25271da357a13fcfbc4ff4c85e8717906723` passed 990 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 260 starter and 349 official application files matched the cross-builds.

The [keyboard and graphics checks](universal-progress.md#keyboard-layouts-and-graphics-checks) covered Developer Log and Power on two keyboard layouts. On the virtual display, MP4 seek checks passed while WebGL 2 remained unavailable.

## A failure found on ext4

At `df96b85`, four install and update tests failed on ext4 after a successful run on the earlier in-memory filesystem. Rapid file additions sometimes preserved the directory size, timestamps and link count. A same-length edit could preserve every recorded attribute of a file. All five repeated suites reproduced at least one failure. None touched a player's files.

At `9d5c7f6`, five repetitions of the expanded 55-test subset passed. The file additions still left metadata unchanged in 126 of 128 trials. The host now compares exact folder membership and checks file contents again before publication. Subsequent checks covered external game assets, local shop media and the development installer. This protects against the observed changes. It cannot make a whole folder immutable or simulate a physical power loss.

Run on physical ARM64 Linux before assessing performance, real desktop menus and file portals, Wayland, permissions, GPU acceleration, audio output, hotplug, Bluetooth, suspend and power. Repeat independently on Windows ARM64. The four primary targets still require native evidence.
