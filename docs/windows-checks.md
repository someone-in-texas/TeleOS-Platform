# Windows development checks

Both Windows targets need independent native runs. Use a disposable checkout on NTFS with the matching x64 or ARM64 tools. Follow Universal’s `docs/targets.md`, `docs/controllers.md` and `docs/updates.md`. Run `npm test`, then the starter and reviewed bundles through the desktop collector. Confirm the architecture of the OS, Node, Electron and the helpers. Keep the results separate from the [Linux runs](linux-x64.md).

## What ran without a Windows machine

The cross-build produced Windows x64 and ARM64 application directories and checked the architecture of both upstream Electron archives. The optional SDL 3.4.22 helpers compiled for each CPU in both modes. Their virtual driver tables referred only to SDL’s virtual joystick driver. No device reader ran.

A separate experiment used Windows x64 Node 24.24.0 with Wine 10 in a disposable Debian 13 ARM64 guest on an Apple M5. Rosetta for Linux translated x64 instructions. There were no connected devices or personal libraries.

- At Universal `97f3266fffbf202a2c15393e19977900b1b29ea8` a synchronous pipe to the Windows virtual helper received its initial reply, added a controller, read two states and removed it. The complete helper check stopped at a translation fault. The power helper reported AC with no battery. The channel helper refused the Linux volume as expected. It requires NTFS with named streams.
- A process could exit before its temporary executable could be deleted. Bounded cleanup retries removed all eight temporary directories in a repeat check. Running multiple test files together also exposed a stale local time zone in a calendar heading. Both orders of the affected tests then passed.
- At `8dafb905f6ed0a66a7e98111bd2b7078f39cd5c9` Windows Node tried 133 test files in groups with `--test-isolation=none`. Of 728 reported tests, 703 passed, 24 failed and one was skipped. One file failed during loading. The result cannot be compared directly with the normal isolated suite. A test misread another filename as a native helper parameter. That regression was reproduced and fixed on Mac. The other failures involved junction creation and cleanup, missing Windows Python, and child processes ending unexpectedly. An ARM64 Wine bootstrap failed before Node could run.

## Source moves in 3.0.3 build 100

Both Windows bundles at `4d032580d2e138004d2326fef2a7dc3cc0ad1611` passed CPU, resource and notice checks. The offline experiments below used Windows Node 24.24.0 under Wine 10 in separate Debian 13.8 ARM64 guests on an Apple M5. They used synthetic libraries and public fixtures.

- **x64** · Rosetta for Linux translated the Windows runtime. All 214 checks passed across nine groups, including the 25 GitHub tests and 12 controller cases. After the guest reported successful completion, it logged filesystem errors on the Rosetta mount during shutdown.
- **ARM64** · QEMU emulated the CPU and Node used the V8 interpreter. All four request-limit and media reuse regressions passed.

The earlier build at `ce3a8d89f551bd775b233152acc8c2cf2c80666c` passed 188 checks per CPU. They covered 46 source, Gallery and storefront checks, 110 menu and navigation checks and 32 replacement and recovery checks. After the x64 test process succeeded, the guest reported an error on the mount used only by Rosetta.

Earlier checks at `e28979890ee34c5fa8078637151019b86e003fec` used Windows Node 24.24.0 and Wine 10 in separate offline guests.

- **x64** · Rosetta for Linux in a virtualized Debian ARM64 guest translated the Windows runtime. All 34 source, Gallery, controller and installation tests passed.
- **ARM64** · QEMU emulated the ARM64 processor. Windows Node used the V8 interpreter. The same 34 tests passed across five groups. They included the 1.2.0 record with and without the earlier cache, 11 controller cases and six source installation cases. An earlier attempt to run every group in one command reached the experimental guest timeout.

To repeat the five source suites on Windows, use a disposable Universal development checkout after normal setup. The current controller suite adds a case for hitting the GitHub request limit while reviewing a source.

```powershell
node --test --test-isolation=none tests/source-moves.test.cjs tests/gallery-source.test.cjs tests/source-approval.test.cjs tests/source-controller.test.cjs tests/source-install.test.cjs
```

For the expanded run, execute the same five files individually, then run the following groups in the same development checkout.

```powershell
node --test --test-isolation=none tests/github.test.cjs
node --test --test-isolation=none tests/storefront.test.cjs
node --test --test-isolation=none tests/menu.test.cjs tests/settings.test.cjs tests/reader.test.cjs tests/shop-pages.test.cjs tests/catalog-checks.test.cjs
node --test --test-isolation=none tests/replace-export.test.cjs
```

These Wine diagnostics cannot verify NTFS activation or rollback, a Windows desktop, Electron’s sandbox or real controllers. Repeat the complete checks on matching native hardware, including stale receipts, lock contention and interrupted installs.

## Follow-up diagnostics

On the same Wine and Rosetta setup, ten selected checks at `de58b127559146b26a6561073a5d8f118c8f9bf8` passed using the [Python 3.13.12](https://www.python.org/downloads/release/python-31312/) embedded distribution for Windows x64 and a disposable launcher supporting the test suite’s isolated invocation. These covered payload staging for all six targets, adapter, preview and resource checks.

At `055bed35ada5aadf2ebaaf0d6b5dc446ef39fcec` all 30 portable replacement checks passed. Seven of ten storage tests passed. Wine rejected junction creation in the other three. The initial interruption scenario completed. Rosetta reported a selector error during each of the three remaining recovery tests.

At `7766a497de00c03137189e7c1201855a3cc1a490` a Debian x64 guest under QEMU 10.0.13 ran Wine using software CPU emulation. The first three recovery scenarios completed. The suite reached its 510-second deadline before the fourth finished. The power check received two reports. The channel helper declined the volume and the virtual controller check stopped during device handoff. Separately, on the translated system, the Windows Electron binary reported 45.8.2. The sandboxed application probe exited with a Rosetta selector error.

At `afb7886f964b34df19b523bde546f70be813314c` the longer Wine run completed all four interrupted installer and recovery checks in 610 seconds. The final case refused changed files and selection data at confirmation. This used the x64 Node.js binary under software emulation. The normal Electron diagnostic still reached its 30-second deadline.

At `667d6a33a21bb63b45a48f04d7f16487ca4e842a` a separate launcher experiment ran Electron 45.8.2 directly under Wine with the same disposable profile and sandbox settings and a longer observation window. The hidden diagnostic reached the host and exited successfully. The GPU process failed repeatedly and WebGL 2 was unavailable. The standard launcher still needs its own native check.

### Payload and save diagnostics

A follow-up in the QEMU guest used Windows x64 Python 3.13.12 and Node 24.24.0, Wine 10 and Electron 45.8.2. A separate harness allowed extra time for process startup. It used the normal isolated profiles, sandbox and in-app timeouts.

- At `bcd090c69d8dd2ccc6088684d1ac479929dce635` the starter payload built in 24 seconds. In three separate processes Signal Bench wrote, read and reopened IndexedDB and DOM storage in a single temporary profile. The play check timed out waiting for the renderer to settle.
- With the official resources at that same revision, the Linux kernel stopped the Windows Python process under memory pressure. It reported over 3 GiB of anonymous resident memory. The reader had requested the maximum allowed size for every file.
- At `1d9d0e8bd0ae18415911a5a7781e04dcc4c6453c` the reader requested each file's verified length and checked for growth with one more byte. The same official build completed in 36 seconds, beyond the regular launcher's 30-second build limit. The host answered both requests and denied geolocation and popups. The game timed out while loading for both storage and play. The play process never reported closure to the harness. We stopped the disposable guest after the outer play deadline. No Comet Run save result is available from this experiment.

These diagnostics provide no native Windows observations. Repeat installation, interrupted update and recovery tests on NTFS. Exercise the chooser, focus changes, controller pairing, graphics, audio and a moved standalone preview on each desktop. Verify signing and removal before distribution.

### Build 36

At `5406c68fb366e83e3414ac045c6e193db4aeb45e` the normal Windows x64 build command with the official bundle completed in 18 seconds under QEMU and Wine. The input scanner uses bounded, overlapping blocks to locate case-insensitive prefixes. It applies each matching rule to the original bytes, including matches that extend beyond a block. No build timeout changed. This was one emulated measurement.

The combined Node check returned a failure. Wine reported ENOTSUP when the validator test tried to create a Windows junction. Comet Run reached its load deadline and the outer smoke guard reported a timeout. The launcher exited with status 1. The VM then ran out of memory during a probe, before storage could run. A separate ARM64 QEMU guest booted Linux but Wine startup did not complete within the 70-second observation window. Neither result establishes native compatibility.

### Build 37

Two fresh QEMU guests used Wine 10, Windows x64 Node 24.24.0, Python 3.13.12 and Electron 45.8.2 at `409ee00d82a4ba9fe68fe7c778ad0c3adfff2f8c`. The Windows smoke probe and the official storage check each reached the launcher deadline and returned status 1. The surrounding diagnostics completed. Neither run establishes that the desktop or game storage works on Windows.

Of 30 targeted Node tests, 29 passed. A check of invalid screen reader flags expected exit code 1 but received no status within its five-second child process limit. A separate diagnostic allowed up to 30 seconds for each of those four invalid invocations. Each rejected the arguments with usage text and code 1, taking 2.48 to 5.88 seconds. The original failure remains recorded. No launcher deadlines changed. Native Windows testing is still required.

### Windows input and storage diagnostics

At `31ca74cb30342f10e0005de85c074f6911522672` a disposable x64 Debian guest under QEMU CPU emulation ran Windows x64 Node 24.24.0 and Python 3.13.12 under Wine 10. The runner grouped selected tests with `--test-isolation=none`. It used fixed local inputs and no device or account access. Of 284 checks, 278 passed. All 12 recorded comparisons passed, along with 22 controller, 86 interface, 66 shop and 63 update and runtime checks.

A smaller rerun captured the six failures.

- One mocked public input check reached its fetch trap after asking Python to create a directory link. No download took place.
- Four storage and library tests could not create a junction. Wine returned `ENOTSUP`, including inside the cache replacement case.
- One Bluetooth check expected an invalid launch to exit with status 1. The first child exceeded its three-second limit. Two direct calls with the same invalid arguments returned the intended usage error in 2.44 and 2.54 seconds.

These results do not establish Windows filesystem, desktop or hardware support. Repeat link creation, identity, permission and replacement checks on Windows with NTFS and both CPU targets.

### Library and preview diagnostics

Two runs at `1d6a413a5e27d0469f87dd77713bc15f90b29a35` used Windows x64 Node 24.24.0 and Python 3.13.12 under Wine 10 in an emulated Debian x64 guest. Both used the existing offline test inputs and the same QEMU setup.

- All 49 tests in the replay, Home and menu group passed. The six developer profile tests passed in a separate process, including the empty selection and storage separation across revised manifests.
- Four direct invalid Bluetooth invocations returned status 1. Their child processes took between 2.78 and 5.86 seconds. Three exceeded the three-second unit test deadline. The diagnostic used a longer observation window.
- The first link probe stopped because its parent folder was absent. With that folder present, Python returned success from `symlink_to` but no link appeared. Node also found no link after a directory symlink request and reported `ENOTSUP` for a junction. This explains how the earlier Python fixture could reach its mock fetch. Repeat on NTFS before drawing conclusions about Windows.
- A further 25 display, window, art, shelf, music and dialog tests passed. The combined library and personal installation group reached its six-minute harness deadline after reporting case 26. It had no final test summary.

A third run at the same revision split the unfinished group into two processes. All 23 review, local game and folder installation tests passed in 296 seconds. All eight personal installation tests passed in 463 seconds. Both used a 1,050-second outer limit with unchanged application deadlines. Neither group skipped a case. This is a Windows x64 Node diagnostic under Wine and CPU emulation. The desktop, NTFS and real hardware still require native Windows tests.

### Windows ARM64 and x64 controller diagnostics

At `44ef1554304bbc2d05d7a1631720372d43d62daa`, Windows Node 24.24.0 and the Windows helper ran on each CPU architecture under Wine 10 in separate Debian guests. Both used QEMU 10.0.13 CPU emulation on an Apple M5. The ARM64 guest used the Cortex-A72 CPU model. No real controllers or personal profiles were involved.

- Each Windows helper read the virtual Pro Controller and HORIPAD in separate sessions. The pipe delivered connection, power, neutral state, power, pressed state and disconnect events in order for each profile. Both processes exited cleanly.
- Both architectures passed 38 controller tests and 48 catalog, shop and photo tests. Of ten additional Switch and USB reader checks, x64 passed eight and ARM64 passed nine. The invalid USB launch check ran out of time on both guests. The Switch equivalent also ran out of time on x64.
- In separate diagnostics, all ten invalid invocations on each architecture returned the expected usage error with status 1. Individual launches took 2.83–6.12 seconds on x64 and 2.28–3.21 seconds on ARM64. The four ARM64 USB checks passed on a repeat with the original five-second limit. These observations leave the initial failures in place.

### Windows ARM64 staging and runtime

At the same revision Windows ARM64 Electron reported 45.8.2. The sandboxed probe exited 1. Its log included a GPU process launch failure with error code 40. The normal build also failed. Node timed out waiting for the Python child at the 30-second build limit.

A separate diagnostic used the ARM64 Python 3.13.12 embedded distribution with a local launcher for `py -3 -I`. The starter staging process finished in 32.83 seconds when timed separately under Windows Node. Direct official staging with Home and Orbit took 53.27 seconds. The respective output identifiers `a04c8b09b50a0cd5` and `053c58648dc57f8b` matched the macOS cross-build. The normal build stopped before game and storage tests. Repeat the standard launcher, full build, sandbox and hardware checks on native Windows. Neither architecture has a Windows desktop pass.

A later run used Universal `c4bf966da5bc960e3a41d2a643cfa7041ce7a777` with the same CPU model, compatibility layer and local Python launcher. The ordinary Windows Node build succeeded for the starter on both attempts. The official build with `--theme --orbit` hit the 30-second Python timeout once and succeeded on retry. Invoking the Python steps directly then took 24.13 seconds. A final ordinary build succeeded. The sandboxed probe and storage checks exited 1. The starter runtime timed out.

For a separate comparison in one disposable guest, we alternated the old staging code and a working copy with direct descriptor reads and writes. Both used Windows ARM64 Python with `-m cProfile` on the same reviewed files. Both produced the same starter and official build identifiers. These single samples include profiler costs and vary with host load.

| Selection | Previous code | Working copy |
| --- | ---: | ---: |
| Fresh starter | 23 s | 17 s |
| Fresh official | 28 s | 24 s |
| Starter already staged | 26 s | 20 s |
| Official already staged | 36 s | 20 s |

At Universal `8ce3e0987d5266464c104a948763172b45bf6e37`, Windows ARM64 Node ran the ordinary build four times with the same 30-second Python limit. The starter took 15 seconds on each attempt. The official selection with Home and Orbit took 22 and 21 seconds. Independent verification matched the 256 starter files under `cb7099215781f3be` and the 345 official files under `9845acb34a878754` to their indexes. No unfinished assembly directory remained.

Electron reported 45.8.2. The sandboxed probe and storage checks exited 1 after GPU process launch failures with code 40. The starter game timed out. Recheck all three with a native Windows ARM64 desktop before drawing conclusions about playback, data retention or hardware support.

### Portable Gallery filter comparison

Both Windows builds of Node 24.24.0 ran the [synthetic image generator](https://github.com/someone-in-texas/TeleOS-Universal/blob/a3439a426eb056d22c38994a91960e59b3ff8256/tests/photo-samples.cjs) at Universal `a3439a426eb056d22c38994a91960e59b3ff8256`. These were separate Debian guests on an Apple M5 with QEMU 10.0.13 CPU emulation and Wine 10. The initial x64 guest lacked Wine’s copy of `zlib1.dll` and stopped before Node started. Restoring that library in the guest allowed the same payload to run.

Run the following from the same revision on each desktop.

```sh
node tests/photo-samples.cjs
node --test tests/photo-filters.test.cjs
```

For the comparison we used one test process per guest with `--test-isolation=none`. All 19 checks passed on each architecture. The 72 RGBA digests agreed with Apple Silicon across four opaque images, four translucent images, the originals and eight filters. This compares the portable renderer. The [Mac color comparison](universal-progress.md#compare-captures-and-filters) separately measures differences from PhotoStore. Display output, capture, color management and native Windows execution still need testing.

### Repeat builds and desktop logic on both CPU architectures

At Universal `be9459f4d9d879cf3ca50d865a041d19c4ece697`, two isolated Debian guests under QEMU 10.0.13 CPU emulation ran Windows Node 24.24.0, Windows Python 3.13.12 and a local launcher for `py -3 -I` through Wine 10. The ordinary build command kept its 30-second Python limit. Each row includes two calls in the same checkout.

| Windows binaries | Selection | Elapsed seconds | Build identifier | Files checked |
| --- | --- | ---: | --- | ---: |
| ARM64 | Starter | 16, 15 | `aa67f279a4e7e7c1` | 256 |
| ARM64 | Official, Home and Orbit | 23, 21 | `5698cb204f041e6f` | 345 |
| x64 | Starter | 10, 9 | `cdfe59f4874d960e` | 256 |
| x64 | Official, Home and Orbit | 15, 14 | `341cf58b03c1c9b9` | 345 |

After all four builds in each guest, an independent check recomputed the build identifier and file digests. They agreed with the cross-build on Apple Silicon. No partial staging directories remained. Two earlier attempts to set up the ARM64 guest failed before running the build. The working image used separate temporary storage for the checkout.

The following command ran 113 checks on each architecture. They covered display changes, photo filters, Gallery, pointer and keyboard input, window sizing and menu actions. Both runs passed. The tests used one process and synthetic inputs.

```sh
node --test --test-isolation=none --test-reporter=tap tests/capture.test.cjs tests/displays.test.cjs tests/window.test.cjs tests/photo-filters.test.cjs tests/home.test.cjs tests/pointer.test.cjs tests/shortcuts.test.cjs tests/menu.test.cjs tests/gallery.test.cjs
```

These runs did not start Electron. The earlier runtime failures remain open. Repeat both builds and the desktop checks on native Windows with NTFS, the standard Python launcher and real devices before drawing conclusions about either target.

### Repeat builds, Developer Log and desktop reports

At Universal `7a4e25271da357a13fcfbc4ff4c85e8717906723` we repeated the same Wine 10 checks in isolated QEMU 10.0.13 guests with Windows Node 24.24.0 and Windows Python 3.13.12. Each guest used a local launcher for `py -3 -I`. The official build also selected `--theme --orbit`.

| Windows binaries | Selection | Elapsed seconds | Build identifier | Files checked |
| --- | --- | ---: | --- | ---: |
| ARM64 | Starter | 20, 16 | `5ae049efd5178e04` | 260 |
| ARM64 | Official, Home and Orbit | 25, 23 | `d2aa19963a24a199` | 349 |
| x64 | Starter | 12, 10 | `3c5864b14f0ec6a2` | 260 |
| x64 | Official, Home and Orbit | 18, 15 | `6356b3257d9e5cab` | 349 |

All four file lists and hashes matched the cross-builds. Neither guest left partial staging directories. An earlier ARM64 guest lacked the Python files. After correcting that setup, the second official build hit the Python timeout. The table shows a fresh run of that same guest image with the original 30-second limit.

On each architecture the desktop command above passed 119 checks. The following command passed another 46, covering the Developer Log and how Universal records and validates desktop results.

```sh
node --test --test-isolation=none --test-reporter=tap tests/reader.test.cjs tests/recorded.test.cjs tests/native-report.test.cjs tests/native-check.test.cjs
```

These are Windows binaries under CPU emulation and Wine. Neither run started Electron. The native Windows and runtime checks remain open.

### ARM64 input, sessions and console checks

At Universal `338b85ab5b82cceca7735ba78a2754d836265274`, Windows ARM64 Node 24.24.0 and Python 3.13.12 ran under Wine 10 in a Debian 13 ARM64 guest with QEMU 10.0.13 CPU emulation. Two starter builds completed in 18 seconds each. The first official build completed in 33 seconds. All 260 starter and 349 official files matched the cross-builds. The repeat official build stopped with `spawnSync py ETIMEDOUT` after 34 seconds.

The input, session and console groups passed 72, 82 and 156 tests respectively. The catalog group reached the experiment’s 250-second limit. The remaining groups did not run. Repeat on native Windows ARM64 with NTFS, including the full isolated test suite and the sandboxed desktop checks. The 310 completed tests cover only the three named groups.
