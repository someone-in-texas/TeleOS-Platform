# Windows development checks

Both Windows targets need independent native runs. Use a disposable checkout on NTFS with the matching x64 or ARM64 tools. Follow Universal’s `docs/targets.md`, `docs/controllers.md` and `docs/updates.md`. Run `npm test`, then the starter and reviewed bundles through the desktop collector. Confirm the architecture of the OS, Node, Electron and the helpers. Keep the results separate from the [Linux runs](linux-x64.md).

## What ran without a Windows machine

The cross-build produced Windows x64 and ARM64 application directories and checked the architecture of both upstream Electron archives. The optional SDL 3.4.22 helpers compiled for each CPU in both modes. Their virtual driver tables referred only to SDL’s virtual joystick driver. No device reader ran.

A separate experiment used Windows x64 Node 24.24.0 with Wine 10 in a disposable Debian 13 ARM64 guest on an Apple M5. Rosetta for Linux translated x64 instructions. There were no connected devices or personal libraries.

- At Universal `97f3266fffbf202a2c15393e19977900b1b29ea8` a synchronous pipe to the Windows virtual helper received its initial reply, added a controller, read two states and removed it. The complete helper check stopped at a translation fault. The power helper reported AC with no battery. The channel helper refused the Linux volume as expected. It requires NTFS with named streams.
- A process could exit before its temporary executable could be deleted. Bounded cleanup retries removed all eight temporary directories in a repeat check. Running multiple test files together also exposed a stale local time zone in a calendar heading. Both orders of the affected tests then passed.
- At `8dafb905f6ed0a66a7e98111bd2b7078f39cd5c9` Windows Node tried 133 test files in groups with `--test-isolation=none`. Of 728 reported tests, 703 passed, 24 failed and one was skipped. One file failed during loading. The result cannot be compared directly with the normal isolated suite. A test misread another filename as a native helper parameter. That regression was reproduced and fixed on Mac. The other failures involved junction creation and cleanup, missing Windows Python, and child processes ending unexpectedly. An ARM64 Wine bootstrap failed before Node could run.

These diagnostics provide no native Windows observations. Repeat installation, interrupted update and recovery tests on NTFS. Exercise the chooser, focus changes, controller pairing, graphics, audio and a moved standalone preview on each desktop. Verify signing and removal before distribution.
