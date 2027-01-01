# Linux x64 observations under CPU emulation

**Emulated x64.** The latest run used Rosetta for Linux to translate Debian x64 programs inside an ARM64 guest on Apple Silicon. The [dashboard](../parity/README.md) labels these results **E**. Earlier QEMU runs used a separate x64 guest. Timings from either setup include translation.

The virtual display could play and seek the test MP4. WebGL 2 was unavailable. A physical Linux x64 machine is still needed for graphics, sound, controllers, sleep and display changes. See the [evidence rules](parity.md) and the [ARM64 guest results](linux-arm64.md).

## 3.0.3 build 100

An offline Debian 13.8 ARM64 guest on an Apple M5 ran Universal `4d032580d2e138004d2326fef2a7dc3cc0ad1611` under Rosetta for Linux on a virtual X11 display. The x64 suite passed 1,224 tests. A focused run passed 79 checks of the Gallery, game sources and replacement transactions. The x64 channel helper passed 17 disposable Git checks and 50 replacement checks.

Three runs with another emulated guest active reached the desktop game timeout, once during frame timing and twice during replay. Each run retained the 60-second game limit. These desktop attempts produced no completed reports. The same four-CPU guest ran alone with the original deadline and completed the desktop check. It recorded 67 emulated observations. The MP4 check verified pixels after three seeks. The virtual display lacked WebGL 2, leaving `WEB-09` blocked.

On the previous revision (`ce3a8d89f551bd775b233152acc8c2cf2c80666c`), the official bundle recorded 67 emulated observations. The video check verified MP4 frames at three seek positions. The display lacked WebGL 2, leaving `WEB-09` blocked. On an earlier revision (`e28979890ee34c5fa8078637151019b86e003fec`), concurrent guest workloads reached the game timeout. That desktop check passed in isolation.

Repeat on a native x64 processor. Keep the [Boot](https://github.com/someone-in-texas/TeleOS-Boot) guest checks separate from desktop release evidence.

## Build 75

[Build 75](../parity/results/linux-x64-9d1248f.json) at `9d1248f4fd74bfecfac1ef7e471ee44ed2d4095c` passed 993 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 260 starter and 349 official application files matched the cross-builds.

The [Add Game and controller focus checks](universal-progress.md#add-game-and-controller-focus) confirmed the visible hints and initial actions in both Add Game menus. Switching from the desktop file action to a virtual controller moved focus to Play without launching a game. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open. The controller and channel runs reached shutdown at 55.5 and 55.7 seconds respectively.

## Combined controller and shop check

In a later check at Universal `5815cb4fae572b4c91a218bf4d17775b5c7fad6a`, the translated guest used a linked build with all three helpers. It reached Virtual controllers at 27.0 seconds and Public shops at 77.7 seconds. The 90-second limit stopped the run before shutdown. There was no completed result for this combination. The two separate checks in Build 75 cover different conditions.

To repeat it in a disposable checkout, prepare the official selection, Home theme, Orbit and the helper IDs using Universal’s development guides. Substitute the IDs from the same target below. The virtual controller helper runs without access to physical controllers.

```sh
npm run console:smoke -- --linked --bundle official --theme --orbit --virtual-controllers VIRTUAL_ID --power POWER_ID --channels CHANNEL_ID
```

## Repeat the checks

Use a clean Universal checkout at the [Build 75](#build-75) revision. In that checkout, follow `docs/targets.md` for the toolchain and `docs/resources.md` for the optional official inputs. Use a regular account with a working desktop session. Keep Electron's sandbox enabled.

```sh
npm ci --ignore-scripts
npm test
npm run targets
npm run build -- linux-x64
npm run desktop:check -- --emulated linux-x64
```

After staging the official resources, run both commands below.

```sh
npm run build -- linux-x64 --bundle official --theme --orbit
npm run desktop:check -- --emulated linux-x64 --bundle official
```

Choose the execution mode for the actual machine. Use `--native` on a physical x64 Linux desktop, `--virtualized` in a guest with the host's instruction set and `--emulated` under CPU translation. Review blocked checks in each report even when the command succeeds.

## Earlier runs

On 2026-12-24 UTC, [build 26](../parity/results/linux-x64-74ec7d7.json) ran on Debian 13.8 for x86-64. The processor was emulated. This run can reveal Linux integration problems. It cannot measure supported hardware or satisfy any native release gate.

## Environment

- An Apple M5 with macOS 27.2.1 ran the [ARM64 guest](linux-arm64.md) with 10 GiB of memory. Inside it, unprivileged QEMU 10.0.13 used TCG to run four x86-64 CPUs with 6 GiB of memory. Both guests were disposable and offline. They had no shared directories, physical controllers, GPU or user profile.
- The inner guest booted the Debian amd64 cloud kernel 6.12.117. The archive metadata and package digests were checked against the signed Debian index. The test used an ext4 volume, a private D-Bus session and Xvfb. Linux reported x86_64. Node 24.24.0 reported Linux x64. Electron 45.8.2 was an x86-64 ELF binary with Chromium 156.0.8078.159.
- Use a clean Universal checkout of the stated revision and the reviewed inputs from its `docs/resources.md`. Prepare the runtime, locked npm cache and development tools before disconnecting. Run as a regular user. Leave Electron sandboxing on. Keep all game data in disposable profiles. The commands below group separate guest boots by revision.

## Build 26

At `74ec7d73e713bf1e88dcd5355a4ff9fa065bcb20`, the starter completed the probe, Signal Bench play and three storage launches. Checks included isolation, controller reports, suspension, close, a local video with three seeks, IndexedDB and DOM storage. Video was decoded in software and WebGL 2 was unavailable.

```sh
npm ci --offline --ignore-scripts
npm run smoke -- --built linux-x64
npm run play:smoke -- linux-x64
npm run storage:smoke -- linux-x64
```

On a fresh boot, the optional selection built. All 723 unit tests, 48 installation and recovery tests and 14 local Git tests completed. The power and channel helpers ran. The BlueZ test used simulated replies. Replace the helper IDs below with the digests from that checkout.

```sh
npm run build -- linux-x64 --bundle official --theme --orbit
npm test
python3 -I tools/power.py
node tools/check-power.cjs POWER_ID
python3 -I tests/bluez.py
python3 -I tools/channels.py
node tools/check-channels.cjs CHANNEL_ID
node tests/replace-export.test.cjs --channels CHANNEL_ID
npm run checkout:smoke -- /usr/bin/git --channels CHANNEL_ID
```

Three other commands reached time limits. The full Comet Run play check and starter console check stopped before a complete report. The storage run finished writing and reading pilots, then timed out while filling the quota in the last process. These results remain in the original report.

```sh
npm run play:smoke -- --bundle official linux-x64
npm run console:smoke -- linux-x64
npm run storage:smoke -- --bundle official linux-x64
```

## Build 27

At [`e2d854b08f906e1ed84a2779d45bac9112c57f8a`](../parity/results/linux-x64-e2d854b.json), the storage check filled the same quota in smaller batches. All four unit cases passed. Two more runs under QEMU finished the first two phases with protected slots intact but reached the final process limit. The offline Gallery and synthetic USB report checks passed.

```sh
node --test tests/comet-quota.test.cjs
npm run storage:smoke -- --bundle official linux-x64
npm run shop:check -- --gallery
npm run controller:check -- vendor/contract/fixtures/Pad --report "01 07 08 ff"
```

A second method ran the same x86-64 Debian binaries on an ARM64 Debian 13.8 guest through Rosetta for Linux. This separate guest had four vCPUs and 6 GiB of memory. Its only virtiofs mount was the read-only Apple translator. The kernel reported 6.12.117 for ARM64. Translated Node and Electron ran as x64. Both types of observation count as emulated.

```sh
npm run smoke -- --built linux-x64
npm run storage:smoke -- --bundle official linux-x64
npm run play:smoke -- --bundle official linux-x64
npm run console:smoke -- linux-x64
```

These four commands completed within the standard limits. The final Comet Run process reopened six pilots and showed its storage warning. The 9,875 lane and score samples matched the [Mac trace](universal-progress.md). The starter console navigated Home, checked accessibility and resumed a suspended game. WebGL 2 was unavailable. Audio had no physical output. Native Linux x64 testing still needs a real desktop, its graphics stack and devices.

## Build 28

[Build 28](../parity/results/linux-x64-6c7fbf0.json) at `6c7fbf0cb5c15ad17fd5594a7fb1f7a36f4ce41c` added an explicit mode for CPU emulation. On the Rosetta guest, the full 731-test suite and both desktop reports completed. Platform validated their 11 and 13 observations. WebGL 2 remained blocked.

```sh
npm run desktop:check -- --emulated linux-x64
npm run desktop:check -- --emulated linux-x64 --bundle official
```

The separate virtual controller helper verified input reports. The longer console run with optional screenshots, the updated Home theme, Orbit Arcade, virtual controllers, power and channel helpers reached its time limit after a GPU process exit. The installation and Git checks also exposed a difference from QEMU. On this guest, starting either Node or Git with an empty temporary home created `.cache/rosetta`. The installation child required an empty fixture and the Git review required an empty scratch directory. Both stopped before the intended checks.

## Build 29

[Build 29](../parity/results/linux-x64-403883a.json) at `403883a58ed1dbb86fd9ff996cf5ebc9ad56a968` kept program homes separate from empty test folders. The Rosetta guest ran 736 unit tests, 48 installation checks including 18 interrupted installs and updates, and 14 local Git checks. None skipped. Both desktop and virtual controller runs finished within the existing time limits with optional screenshot export off. The x64 build for real controllers compiled and passed its file checks. Only the virtual controller helper ran.

Repeat the build and helper commands from build 26 and both desktop checks from build 28. Use the returned build identifiers in these commands.

```sh
python3 -I tools/pads.py virtual
node tools/check-pads.cjs VIRTUAL_ID
python3 -I tools/pads.py devices
npm run console:smoke -- --bundle official --theme --orbit --virtual-controllers VIRTUAL_ID --power POWER_ID --channels CHANNEL_ID linux-x64
npm run console:smoke -- --bundle official --theme --orbit --channels CHANNEL_ID linux-x64
```

The first desktop sequence completed the starter report. During the official selection, the second MP4 seek returned an unexpected color. The process trapped during shutdown. On a fresh boot at the same revision, both reports completed with 11 and 13 observations. Video reliability remains open. There was no physical sound device or GPU, power reported no visible battery and WebGL 2 was unavailable. These results do not establish native support.

## Build 30

Both [Linux x64 previews](../parity/results/linux-x64-a97aa75.json) from `a97aa7552820983c6e164d7b22f0ebc56cbc09b0` completed the [standalone checks](universal-progress.md#standalone-preview-checks) under Rosetta for Linux in a 10 GiB guest. The host supplied the original gzip archives and inventory digests. Each package ran in a new, moved folder with Unicode and spaces in the name. The checker confirmed cleanup, detected an extra file and reverified the original after its removal. Neither preview carries a publisher signature.

A separate earlier run used runtime commit `085276e`. Both games played the generated MP4 in sequence and sought to three measured color positions. Separate copies deliberately failed a video assertion and stopped while an additional game was open. Both returned status 1 without a signal. The earlier shutdown trap did not recur in these runs. Keep real Linux graphics, sound, recording reliability and abnormal shutdown on the hardware test list.

## Build 31

[Build 31](../parity/results/linux-x64-b8db2a8.json) at `b8db2a8540ca2d703f61635f469c5ce2607f16c3` used the translated amd64 desktop from build 29. It ran all 753 unit, 48 installation and 16 Git checks. Both SDL helpers compiled. Only the virtual one ran. The console completed with virtual controllers, power and channels, then with desktop input and channels.

Both desktop reports validated. The starter produced 35 emulated observations and the official selection produced 37. Each separately reported WEB-09 blocked. The MP4 checks succeeded, including three seeks. The guest had no usable WebGL 2 context. Chromium also logged a GPU process exit with code 5 during the starter console check. The guest completed with status zero. The kernel logged two virtio-fs request failures while shutting down after that status. The driver and physical graphics checks remain open.

## Build 35

[Build 35](../parity/results/linux-x64-1d9d0e8.json) at `1d9d0e8bd0ae18415911a5a7781e04dcc4c6453c` ran the same translated checks on an ARM64 guest kernel. All 794 unit, 50 installation and 16 Git checks passed. Both SDL helpers compiled. The virtual gamepads exercised input, rumble and reconnection. No physical device was involved.

The combined check with virtual controllers, power and channels timed out at the 90-second limit. Its failure made the overall run exit with status 1. The separate check with the official bundle, theme, Orbit Arcade and channels completed. The two independent desktop checks also completed, yielding valid reports with 36 and 38 observations including a separate WEB-09 block in each. These observations cover the tested game and photo readers and the local controller panel. They give no credit for the timed-out check.

## Build 36

[Build 36](../parity/results/linux-x64-5406c68.json) at `5406c68fb366e83e3414ac045c6e193db4aeb45e` passed 804 unit, 50 installation and 16 Git checks under Rosetta for Linux. Both SDL helpers compiled. The virtual controllers exercised input, rumble and reconnection. With the official bundle, theme and Orbit Arcade, the check that combined controllers, power and channels reached shutdown after 76.1 seconds. The separate check with channels reached it after 63 seconds. Both completed within the existing limit.

The first starter desktop check stopped on its third MP4 seek. The canvas read blue when the test expected green. The process returned status 1 without issuing a report. A separate run of both desktop checks at the same commit produced 36 and 38 observations. The video discrepancy remains open. Neither report awards WEB-09 credit. The virtual display also blocked WebGL 2.

## Build 37

[Build 37](../parity/results/linux-x64-409ee00.json) at `409ee00d82a4ba9fe68fe7c778ad0c3adfff2f8c` passed 807 unit, 50 installation and 16 Git checks under Rosetta for Linux. Both SDL helpers compiled. The combined check with virtual controllers, power and channels entered the public shops step at 78.0 seconds and exceeded the 90-second limit. The channels check on its own reached shutdown at 80.8 seconds.

The first starter desktop check completed. The official game check timed out without a desktop report. The overall run returned status 1. A fresh run of both desktop checks at the same revision produced 36 and 38 observations, including a separate WebGL 2 block in each. The linked observations use this repeat. Neither run establishes native performance or controller support.

## Build 38

[Build 38](../parity/results/linux-x64-99ad80e.json) at `99ad80eb9453db81120965d835df534225933aba` completed 813 unit, 50 installation and 16 Git checks under Rosetta for Linux. A local game with inline title markup, a CDATA version and two 4,097-byte selectors passed review, launch, full-screen control checks and removal. The separate channels run reached shutdown at 78.0 seconds. The combined virtual controller, power and channels check entered public shops at 83.8 seconds and exceeded the 90-second limit. That failure left the run at status 1.

The starter and official desktop checks both completed with 36 and 38 observations. The video checks verified three seeks in each run. Chromium logged GPU process exits with code 5. WebGL 2 remained blocked in both checks.

## Build 39

[Build 39](../parity/results/linux-x64-ae0eb78.json) at `ae0eb780dd5e94f8c69fc8e307e5ccb4ea06b107` ran on the translated x86-64 guest. With default concurrency, two runs stopped on the synthetic Bluetooth discovery test. Closing the panel immediately gave the child 400 ms to start Node, process the message and exit. The helper reached the forced shutdown limit. There was no radio or paired hardware.

The same revision passed all 827 tests with `node --test --test-concurrency=2 "tests/*.test.cjs"`. All 50 installation and 16 Git checks passed. The combined virtual controller, power and channels check reached shutdown at 81.3 seconds, inside the 90-second limit. The separate channels check and both desktop checks completed, with 36 and 38 desktop observations. Each desktop result blocked WEB-09 for unavailable WebGL 2. The translated timing is sensitive to workload.

## Build 40

[Build 40](../parity/results/linux-x64-2224617.json) at `222461712ada6d7ce108ef0271a6fb9c82be9505` passed all 837 unit tests with default concurrency, 50 installation checks and 16 Git checks on the translated guest. The Bluetooth test waited for the synthetic process to read its first message before exercising graceful shutdown. A separate simulated clock checked the forced shutdown at 400 ms. No Bluetooth radio was used.

The Gallery, example, local fixture and a generated shop passed offline validation. An unknown option, a missing argument, two paths, format 2 and a missing folder each returned 64. Both desktop checks completed with 44 and 48 observations. They still blocked WebGL 2.

The first combined virtual controller, power and channels run reached public shops at 76.5 seconds and exceeded the 90-second guard. The channels-only run reached shutdown at 51.7 seconds. A separate boot repeated just the combined console check with freshly built helpers and no concurrent Mac desktop test. It reached public shops at 72.4 seconds and shutdown at 84.7 seconds. The process timed out before returning its final report. The guard remains unchanged. These runs do not establish a native Linux timing.

## Build 41

[Build 41](../parity/results/linux-x64-2cf8c9a.json) at `2cf8c9a2df372a6591d5a229ec712200f8916778` passed 850 unit tests, 50 installation checks and 16 Git checks in the translated guest. The offline command accepted four shop inputs and rejected five invalid invocations or manifests with status 64. The desktop reports validated with 44 and 48 observations. WebGL 2 is still blocked in this environment.

The combined power, virtual controller and channels run reached public shops after 81.6 seconds and exceeded the 90-second limit. The channels-only run reached shutdown at 80.7 seconds. A fresh boot reran the combined check alone on the same revision. It reached shutdown at 75.8 seconds and exited successfully with the original limit. The guest used synthetic controllers and reported no host battery. These timings cannot predict native performance.

## Build 42

[Build 42](../parity/results/linux-x64-45bc80e.json) at `45bc80e05baafa86ed15c543d32b40ce39a70143` passed 857 unit tests, 50 installation checks and 16 Git checks in the translated Debian guest. The combined virtual controller, power and channels run reached shutdown in 76.2 seconds and the channels-only run in 54.3 seconds.

The starter desktop check completed. The official game step exceeded its 60-second guard while the host was compiling Swift comparisons. A second boot repeated the desktop commands in reverse order, at the same revision, with unchanged limits. Both the 56- and 52-observation reports validated. WebGL 2 remains blocked on the virtual display.

## Build 43

[Build 43](../parity/results/linux-x64-6124018.json) at `61240186034f00c61ffc847191ef1f2f49e60561` passed 870 unit tests, 50 installation checks and 16 Git checks in the translated Debian guest. The two builds matched the file digests and notice indexes checked on the Mac. The guest created and validated a game, controller and shop and rejected attempts to create a second project at each path.

The combined virtual controller, power and channel check exceeded its 90-second limit after reaching Public Shops in 77.9 seconds. The channels-only run reached shutdown at 72.8 seconds. The starter and official desktop reports validated with 64 and 68 observations. WebGL 2 remained blocked in both.

A fresh guest repeated the combined check on the same revision with the original limit and no concurrent comparison run. It reached Public Shops in 66.6 seconds and shutdown in 78.3 seconds. The final report passed. These measurements apply to the translated test workload only.

## Build 44

[Build 44](../parity/results/linux-x64-bf15e1b.json) at `bf15e1b02337378bc73f73826e0de1ecf050b64b` passed 874 unit tests, 50 installation checks and 16 Git checks. The starter and official desktop reports contained 64 and 68 observations. Both marked WebGL 2 blocked on the virtual display. The two builds matched the application files and notice indexes checked on Apple Silicon.

The translated guest ran the official desktop check before the starter. Chromium distinguished a filename containing `%20` from one containing a space. Both the source and compiled log opened and reloaded with a literal percent sign in the path.

A separate timing experiment instrumented a disposable copy to count controller and game update checks. The channels-only run logged a graphics process exit and reached Public Shops at 78.4 seconds. It exceeded the existing 90-second guard. The instrumented run provided no desktop result.

## Build 45

[Build 45](../parity/results/linux-x64-c2561c1.json) at `c2561c1b0fc16c51a37e503b2a172e20a3d68bc0` passed 881 unit tests, 50 installation checks and 16 Git checks. The starter and official desktop checks recorded 64 and 68 observations. WebGL 2 remained unavailable on the virtual display. All 251 starter files and 340 official files matched the corresponding Linux output built on Apple Silicon.

The [controller and review checks](universal-progress.md#controller-rounding-and-update-review) included two motor step boundaries sent through the game bridge. A separate 64-item update review used the compiled channel helper. Marking the last controller folder as pinned and putting the same XML back invalidated approval before any network request. The combined controller, power and channel check reached shutdown in 82.8 seconds. The run with channels alone reached shutdown in 57.8 seconds.

## Build 46

[Build 46](../parity/results/linux-x64-867b829.json) at `867b829b9ca6a491b5cf00648fe304322429b098` passed 886 unit tests, 50 installation checks and 16 Git checks. The starter and official desktop checks produced 64 and 68 observations. All 251 starter and 340 official file digests matched those built on Apple Silicon for this target. WebGL 2 remained unavailable on the virtual display.

The [comparison suite](universal-progress.md#profiles-and-dynamic-controls) replayed 2,151 personal controller declarations and 509 shop catalogs. Chromium repeated the dynamic button cases with Signal Bench and Comet Run. Input reports and file choices were synthetic.

The optional combined console run reached Shutdown after 84.2 seconds and printed its summary. The process still exceeded the 90-second deadline and was killed. A separate channels-only run and both desktop checks completed. A fresh guest repeated the combined run at the same revision with virtual controllers, USB reports, power and channel helpers. It reached Shutdown at 82.6 seconds and exited successfully within the original limit. The power reading was hidden. The kernel logged two virtio-fs errors after the successful guest result during teardown.

## Build 47

[Build 47](../parity/results/linux-x64-1d6a413.json) at `1d6a413a5e27d0469f87dd77713bc15f90b29a35` passed 895 unit tests, 50 installation checks and 16 Git checks. The starter and official desktop checks produced 64 and 68 observations. All 252 starter and 341 official file digests matched those built on Apple Silicon for this target. WebGL 2 remained unavailable on the virtual display.

Three [profile previews](universal-progress.md#library-and-developer-profiles) used separate temporary homes. The empty shelf returned to Add Game after a personal game was removed. Two other profiles each contained two games. The comparison suite replayed seven library scans and 245 shelf arrangements from the pinned Mac readers.

The first combined console check reached Shutdown at 86.5 seconds and exceeded the 90-second limit before printing its summary. The separate channels run and both desktop checks finished. A fresh guest repeated the combined run at the same revision and reached Shutdown at 80.2 seconds. It checked the virtual controllers, USB reports, hidden battery indicator, channel markers and Comet Run, printed its summary and exited within the original limit.

## Build 48

[Build 48](../parity/results/linux-x64-f1aa5d4.json) at `f1aa5d4677185caec14358efa02500131bfaaa3e` passed 901 unit tests, 50 installation checks and 16 Git checks. The starter and official desktop reports contained 64 and 68 observations. The 253 starter and 342 official file digests matched the cross-builds. WebGL 2 remained unavailable on the virtual display.

The [catalog and library checks](universal-progress.md#catalog-refresh-and-library-focus) exercised saved catalogs after a simulated failure, badge recovery on the next successful check and keyboard focus after a change of order on three profiles. The filter checks used synthetic colors and line patterns. Only the Mac run compared rendered pixels against Core Image.

Both optional console checks completed on the first run. The virtual filesystem logged two queue errors after the guest reported completion.

## Build 49

[Build 49](../parity/results/linux-x64-44ef155.json) at `44ef1554304bbc2d05d7a1631720372d43d62daa` passed 907 unit tests, 50 installation checks and 16 Git checks. The starter and official desktop reports contained 64 and 68 observations. All 254 starter and 343 official file digests matched the cross-builds. WebGL 2 remained unavailable on the virtual display.

The [controller check](universal-progress.md#switch-input-checks) drove two synthetic Switch devices through the virtual helper into unchanged Comet Run. Both reported the expected buttons and axes with no actuator. The OS devices helper built separately. Physical checks remain blocked.

Both optional console checks finished. During the following desktop checks the starter completed, then the official game launch exceeded the 60-second limit. Both complete desktop reports came from a fresh guest at the same revision with the original limits. The virtual filesystem reported two queue errors after completion.

## Build 50

[Build 50](../parity/results/linux-x64-8a18cc8.json) at `8a18cc83963ba295d48b2b8e2d5f69cbe85b60f4` passed 922 unit tests, 50 installation checks and 16 Git checks. Both desktop reports ran, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds. The controller list used synthetic data. Real controller checks and WebGL 2 remain open.

After the [badge command cleanup](universal-progress.md#controller-identities-and-playtest-badges), the guest extracted and moved two new standalone previews built at `98048372cf555fc1ec8b6aa59b7490625c3ad24b`. Each ran twelve command cases, including a missing library, invalid inputs, a successful offline mark and six responses from a simulated lock owner. No command profile, pending request or save change remained. The package check rejected an unexpected file and succeeded after its removal.

Both optional console checks and both desktop sequences completed under the original time limits. The virtual filesystem logged two queue errors after the guest reported success.

## Build 51

[Build 51](../parity/results/linux-x64-a6b48d1.json) at `a6b48d1da5057bb530c27a432a57f9cbf4a0b7ef` passed 926 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [keyboard and controller checks](universal-progress.md#keyboard-and-controller-panels) covered shortcut spacing, focus on an imported profile, a virtual promotion to Player 1 and recovery when a controller joins or leaves. Battery and vibration labels used synthetic reports. Physical devices and WebGL 2 remain open.

## Build 52

[Build 52](../parity/results/linux-x64-8068afd.json) at `8068afd44038ddc7c7d186de6907e607002a09ed` passed 931 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [update and playtest checks](universal-progress.md#update-reminders-and-playtest-requests) covered the installed and offered versions, a muted reminder and a lost notification from a temporary library. Physical hardware and WebGL 2 remain open. The combined virtual controller, power and channel check exceeded its 90-second deadline three times. One run reached Shutdown, the others Catalog and Public shops. The independent channel run passed. A separate virtual controller and power run passed within the same limit. The combined case remains unresolved.

## Build 53

[Build 53](../parity/results/linux-x64-668b78e.json) at `668b78e7836e059031e67326d6b25b70824a2acd` passed 934 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [Gallery checks](universal-progress.md#gallery-verification-and-developer-notes) covered a saved developer excerpt over two pages, a failed refresh and a new Gallery subscription. Physical hardware and WebGL 2 remain open. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open.

## Build 54

[Build 54](../parity/results/linux-x64-c4d067d.json) at `c4d067d4491f6a173dafc7e8c19656cbc20ccbc8` passed 934 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [Play Stats and repeat builds](universal-progress.md#play-stats-and-repeat-builds) covered the active rank after a refresh, a removed game, changed notices and a modified index. Physical hardware and WebGL 2 remain open. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open.

## Build 55

[Build 55](../parity/results/linux-x64-531617a.json) at `531617a0e1001e775e6187907ff9fd6ce634eec4` passed 937 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [speech and development link checks](universal-progress.md#spoken-play-times-and-development-links) covered Play Stats, a linked minimal selection and a portable build without a checkout record. The translated guest reached shutdown at 64.5 seconds for virtual controllers and power, then 70.9 seconds for channels. The combined timeout from Build 52 remains open. Physical devices and WebGL 2 remain open.

## Build 56

[Build 56](../parity/results/linux-x64-317eb2f.json) at `317eb2f9d0381481d74c2c6b231f2b45029618a5` passed 941 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [reader and controller checks](universal-progress.md#developer-log-and-standalone-controllers) covered measured scroll and zoom, spoken calendar controls, local build records and relocated controller previews. Device builds stayed idle. Physical hardware and WebGL 2 remain open. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open. All 24 requests in the relocated previews left a clean temporary directory. A GPU process exited with code 5 during the official check.

## Build 57

[Build 57](../parity/results/linux-x64-762b6c0.json) at `762b6c063f2fd8d9548a094a3fffe404ace7c1da` passed 945 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [standalone service checks](universal-progress.md#managed-installs-and-playtest-badges) covered simulated replies to a second console process, moved previews and separate managed install and battery helper selections. Actual battery changes, controllers and WebGL 2 still need native checks. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open. The first standalone starter smoke test ran out of time at 90 seconds during a concurrent Mac test. The same two archives passed both moved preview checks and 24 separate badge requests on a repeat with no competing builds. The physical device build was verified without starting it.

## Build 58

[Build 58](../parity/results/linux-x64-be5d1b9.json) at `be5d1b9f87cfdd65e17304b381acb2f55f4629f8` passed 949 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [revision checks](universal-progress.md#unread-badges-on-older-records) compared 7,700 update decisions with recorded results from the public Mac source. Physical controls, software graphics limits and real screen readers need native review. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open.

## Build 59

[Build 59](../parity/results/linux-x64-a9ab4c5.json) at `a9ab4c50a43ee53adbebb324eb868dc984acd8fc` passed 954 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [wheel navigation checks](universal-progress.md#wheel-navigation) covered separate scroll steps, momentum and axis changes on Home, in Gallery and in Discover. Check a physical mouse and trackpad on the target desktop. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open.

## Build 60

[Build 60](../parity/results/linux-x64-3287bbd.json) at `3287bbdac3805cfb52246e3f2334de77fc7e81d4` passed 956 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [application staging checks](universal-progress.md#application-staging-and-profile-checks) covered a fresh build and reuse of reviewed files. Storage checks used temporary profiles. Physical controllers and display behavior still need desktop checks. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open. In the first run the channel check reached Shutdown at 84.1 seconds and hit the 90-second limit before returning a result. The two independent desktop checks still finished. A fresh run of the same guest image reached Shutdown at 60.8 and 59.3 seconds respectively and returned both results. The limit stayed the same.

## Build 61

[Build 61](../parity/results/linux-x64-8ce3e09.json) at `8ce3e0987d5266464c104a948763172b45bf6e37` passed 957 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [bundle file checks](universal-progress.md#direct-bundle-reads-and-writes) covered short binary writes, existing files and closing descriptors after failures. The two application file lists matched the cross-builds. The profile schema stayed at version 1. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open.

## Build 62

[Build 62](../parity/results/linux-x64-44e7da4.json) at `44e7da438c351cd0b7ac94a2bf3a2eb0feb12404` passed 957 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [Home shelf](universal-progress.md#home-shelf) checked motion and focus on Home. Presenting the same view twice caused no shelf mutations. A single row moved in normal motion and stayed still with reduced motion. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open. A separate combined run at this revision reached Shutdown at 82.7 seconds and completed. An identical repeat timed out after entering Public shops at 76.2 seconds.

## Build 63

[Build 63](../parity/results/linux-x64-792eaf0.json) at `792eaf0ac9541643719320c1b6f8710e1ae3c81a` passed 958 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [Home checks](universal-progress.md#long-shelves) tested a shelf of 128 games, a long genre and repeated updates to the Home header. Add Game reached the last slot, the first visible slot stayed aligned within half a pixel and the second identical presentation made no changes to the Home elements. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open.

## Build 64

[Build 64](../parity/results/linux-x64-19d6d58.json) at `19d6d58725612ce3738a1cb8e94ea8f8a9c0dd7d` passed 961 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [Neon Glow checks](universal-progress.md#neon-glow-on-thin-lines) covered translucent bands, a partial final row and vertical and horizontal samples from a Mac comparison. This guest used the recorded expectations. Display output and color profiles still need comparison on hardware. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open.

## Build 65

[Build 65](../parity/results/linux-x64-1c52f8f.json) at `1c52f8fb61ff7460d3fcfb637f712ff986aa73af` passed 969 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [display, accessibility and color checks](universal-progress.md#mixed-display-scales) kept repeated launch and close messages stable in Chromium. The 72 portable image digests matched the Apple Silicon results. The desktop collector used Xvfb. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open. The first run finished both console checks, then exceeded the 60 second limit in the official game step of the desktop collector. It did not produce a complete official result. A fresh guest repeated the unchanged build within the original limits.

## Build 66

[Build 66](../parity/results/linux-x64-e62728c.json) at `e62728ce086b36ec3e35c6668303fd9ba1aa8d43` passed 973 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 256 starter and 345 official application files matched the cross-builds.

The [window placement and Developer Log photos](universal-progress.md#developer-log-photos-and-window-placement) checked the toolbar and page sizes at fractional scales and applied the display rules in Xvfb. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open.

## Build 67

[Build 67](../parity/results/linux-x64-f9b5fba.json) at `f9b5fba6e3f46a25964144b2ffec2a0cf2654028` passed 979 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 257 starter and 346 official application files matched the cross-builds.

The [Developer Log recovery and local shop workers](universal-progress.md#developer-log-recovery-and-local-shop-workers) exercised keyboard focus between the log and toolbar, a failed read with a suspended game, and reopening a local shop. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open.

## Build 68

[Build 68](../parity/results/linux-x64-efb2341.json) at `efb2341bcdf015cdb732773f2231880bd5301d96` passed 980 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 257 starter and 346 official application files matched the cross-builds.

The [Developer Log and controller checks](universal-progress.md#retry-focus-and-linux-controller-connections) covered Tab and Shift+Tab in the retry dialog. Separate X11 sessions used SDL and software controllers with the kernel input and force feedback interfaces. Real devices remain unverified. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open.

## Build 69

[Build 69](../parity/results/linux-x64-262b8af.json) at `262b8af62c4f4194bcc8d177b987e2a733fb4f03` passed 983 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 257 starter and 346 official application files matched the cross-builds.

The [controller discovery and playback checks](universal-progress.md#controller-discovery-and-playback) used generated profile inputs and silent audio players. Separate tests ran the SDL device reader in a minimal guest without a device manager. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open.

## Build 70

[Build 70](../parity/results/linux-x64-ee6cea4.json) at `ee6cea417fe31d6221da50c7a218de7625dae21b` passed 983 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 257 starter and 346 official application files matched the cross-builds.

The [Web Audio and frame timing checks](universal-progress.md#web-audio-on-home-and-resume) used a managed game and the unchanged Comet Run cartridge. The sound check used silent players and the guest had a virtual display. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open.

## Build 71

[Build 71](../parity/results/linux-x64-919198c.json) at `919198cbc1dfc958679622c6f1c9b1e07e7987f3` passed 984 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 259 starter and 348 official application files matched the cross-builds.

The [Home and shop music checks](universal-progress.md#home-and-shop-music) followed the actual loop players with the speaker output muted. Separate runs covered the theme and two shops. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open.

## Build 72

[Build 72](../parity/results/linux-x64-9f2cb96.json) at `9f2cb96733994a48db6c0cf007ae55866ba384c5` passed 985 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 259 starter and 348 official application files matched the cross-builds.

The [Developer Log and USB checks](universal-progress.md#developer-log-links-and-usb-input) covered canceled links and focus in the log toolbar. Separate guest sessions used the devices helper with a simulated USB controller. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open.

## Build 73

[Build 73](../parity/results/linux-x64-96bc75b.json) at `96bc75b545c7164e239b4228f759bd5db95acc6b` passed 985 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 259 starter and 348 official application files matched the cross-builds.

The [Linux controller discovery checks](universal-progress.md#linux-controller-readers-without-udev) included a separate session with simulated USB reports on a system without udev. A fresh press after reconnect appeared in the first Signal Bench seat. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open. On the first attempt, the GPU process exited with code 5 during the controller check. That check completed. The official game reached its 60-second deadline after reporting Campaign at 56.1 seconds. Two virtio-fs errors followed the failed run at shutdown. An unchanged repeat completed both selections and reported no GPU exit.

## Build 74

[Build 74](../parity/results/linux-x64-7a4e252.json) at `7a4e25271da357a13fcfbc4ff4c85e8717906723` passed 990 unit tests, 50 installation checks and 16 Git checks. Both desktop reports validated, with 64 and 68 observations. The 260 starter and 349 official application files matched the cross-builds.

The [keyboard and graphics checks](universal-progress.md#keyboard-layouts-and-graphics-checks) covered Developer Log and Power on two keyboard layouts. On the virtual display, MP4 seek checks passed while WebGL 2 remained unavailable. The translated guest exercised virtual controllers and power together, then the channel helper separately. The combined timeout from Build 52 remains open. During the Home layout check in the controller run, Chromium reported a GPU process exit with code 5. The check continued. The controller and channel runs reached shutdown at 56.9 and 56.8 seconds respectively.
