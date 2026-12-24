# Linux ARM64 guest observations

On 2026-12-24, Universal build 25 at `99f0fd3fcdc7a481fcf867898cba80b4426d68c9` ran the starter and reviewed official selection on an ARM64 Linux guest. See the [observations](../parity/results/linux-arm64-99f0fd3.json) and [evidence rules](parity.md). The V marker means the code ran inside a virtual machine. It earns no native release credit.

## Environment

- The host was an Apple M5 running macOS 27.2.1. [Apple Virtualization](https://developer.apple.com/documentation/virtualization/vzlinuxbootloader) booted the [Debian ARM64 cloud kernel](https://packages.debian.org/trixie/linux-image-cloud-arm64) with four virtual CPUs and 6 GiB of memory. The kernel and user programs ran ARM64 instructions without CPU translation.
- The test image used [Debian 13](https://www.debian.org/releases/trixie/) packages from the 13.8 stable index dated 2026-11-21. The archive and release signatures matched the [Debian keys](https://ftp-master.debian.org/keys.html). The compressed ARM64 package index SHA-256 was `5b9a010e6730e4019e90fcb81c92ad59f061955890d691b7d111637d3f8d3dab`. The test checked each selected package against that index.
- Linux 6.12.117, glibc 2.41, Node 24.24.0, npm 11.21.3, Python 3.13.5, Git 2.47.3, GCC 14.2.0 and CMake 3.31.6. The guest had its own shallow Git checkout at the stated revision. Both the checkout and the package tests used an ext4 volume backed by guest memory.
- The session used [Xvfb](https://manpages.debian.org/trixie/xvfb/Xvfb.1.en.html) at 1600 × 1000 with 24-bit color and a private D-Bus session. Only loopback was present. There were no shared folders, physical devices, GPU, system bus or speakers. The guest received the reviewed inputs, locked npm archives, Linux Electron distribution and SDL source before boot. An unprivileged user installed dependencies offline inside the guest. Electron's sandbox stayed enabled.

## Repeat the checks

In a clean Universal checkout on a matching ARM64 Linux guest, follow `docs/targets.md` and `docs/resources.md` for the tools, runtime and reviewed inputs. Keep the cache, Git checkout, data folders and dependency installation independent of other systems. A normal Linux desktop can supply the display and session bus. Use the appropriate execution label for the actual machine.

```sh
npm ci --ignore-scripts
npm test
npm run targets
npm run build -- linux-arm64
npm run build -- linux-arm64 --bundle official --theme --orbit
npm run desktop:check -- --virtualized linux-arm64
npm run desktop:check -- --virtualized linux-arm64 --bundle official
```

The collector exercised a hidden probe, game, three storage processes and Home per selection. The 713 tests passed. The starter and official reports contained 11 and 13 observations. Comet Run 4.0.1 reached 42 stars over 14 courses with 12 upgrades and 9,875 matching replay samples. The video test verified pixels after three seeks. WebGL 2 was unavailable. The display used software compositing. Warnings about missing system bus and audio devices matched the guest configuration.

For the additional checks, follow Universal's `docs/controllers.md`, `docs/console.md` and `docs/updates.md`. Use the IDs printed by your own builds of the **virtual** SDL helper and the power and channel helpers. The desktop checks used synthetic approvals and local files. Public catalog and update responses came from fixtures.

Both SDL 3.4.22 helpers compiled for ARM64. Only the virtual build ran. Its driver table contained the virtual joystick driver alone. It exercised seats, input reports, consent, reconnect and rumble requests. The power reader returned no internal battery. The Bluetooth helper compiled. Its BlueZ tests used a substitute service. The channel helper exercised extended attributes and folder exchanges. The 40 replacement checks included ten abrupt process exits. Fourteen Git checks used only disposable repositories. No production installer, pairing, driver changes or device output ran.

[Build 26](../parity/results/linux-arm64-74ec7d7.json) repeated both selections in a new guest with 723 unit checks, 48 installation and replacement checks and 14 Git checks. Eight new process exits covered the first activation of a game or controller. The desktop exercised a fresh review of both packages after a failed settings write. The virtual controllers exercised their normal installation path. The graphics restriction persisted. A separate diagnostic found Mesa 25.0.7 using llvmpipe on the virtual X display. Chromium still reported WebGL 2 as blocked.

## Build 30

[Build 30](../parity/results/linux-arm64-a97aa75.json) used Universal `a97aa7552820983c6e164d7b22f0ebc56cbc09b0`. Both desktop reports and both console variants passed. The larger console run used the virtual controllers, power and channel helpers and exported test snapshots. The smaller run used desktop controls and the channel helper. All 744 unit, 48 installation and 16 Git checks passed. New Git cases checked required files at a candidate revision before advancing the disposable checkout.

The game checks played the full red, green and blue clip, then sought to three observed media times. WebGL 2 remained unavailable. At the preceding runtime commit `085276e`, separate runs interrupted the video check and an open synthetic game. Each reported the expected assertion and exited with status 1.

The first attempt to check both [standalone previews](universal-progress.md#standalone-preview-checks) in one 6 GiB guest exhausted the memory backing its temporary volume while extracting the second archive. That run failed. A fresh 10 GiB guest ran both on ext4. Each archive matched the host digest before extraction. The checker verified every file in a moved folder whose name included spaces and Unicode, started the included console, then confirmed the temporary home had closed and been removed. The checker detected an extra file after each test and accepted the original contents again after removal. These were unsigned development builds.

A separate Wayland check used Weston with its headless backend and software rendering. The X display was unset for Electron. The probe and Signal Bench passed. The hidden console check failed when the 1152 × 685 Home image did not match the 1152 × 648 Developer Log image. The compositor had no input seat. This failure is separate from the X11 results above.

## A failure found on ext4

At `df96b85`, four install and update tests failed on ext4 after a successful run on the earlier in-memory filesystem. Rapid file additions sometimes preserved the directory size, timestamps and link count. A same-length edit could preserve every recorded attribute of a file. All five repeated suites reproduced at least one failure. None touched a player's files.

At `9d5c7f6`, five repetitions of the expanded 55-test subset passed. The file additions still left metadata unchanged in 126 of 128 trials. The host now compares exact folder membership and checks file contents again before publication. Subsequent checks covered external game assets, local shop media and the development installer. This protects against the observed changes. It cannot make a whole folder immutable or simulate a physical power loss.

Run on physical ARM64 Linux before assessing performance, real desktop menus and file portals, Wayland, permissions, GPU acceleration, audio output, hotplug, Bluetooth, suspend and power. Repeat independently on Windows ARM64. The four primary targets still require native evidence.
