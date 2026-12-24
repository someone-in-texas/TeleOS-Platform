# Universal development checkpoint

On 2026-12-24 UTC, Universal `4b7c656e2a6bbc7986003173ad02167eda078336` ran on a Mac with Apple M5 and macOS 27.2.1, build 26B131. The process was native arm64. Node 24.24.0, Python 3.9.6, Electron 45.8.2, Chromium 156.0.8078.159 and a virtual-only SDL 3.4.22 helper were used. The official Mac application was not launched. It remains the recommended Mac edition.

The [first 60 observations](../parity/results/macos-arm64-1f90a2e.json), [23 at build 4](../parity/results/macos-arm64-d770832.json), [13 at build 5](../parity/results/macos-arm64-8adcf6c.json), [four at build 6](../parity/results/macos-arm64-8fbc576.json), [five at build 7](../parity/results/macos-arm64-a8b35a5.json) and [five at build 8](../parity/results/macos-arm64-4b7c656.json) cover 104 distinct requirements. Build 4 revisited HOME-03 and SHOP-15. Build 5 revisited STAT-03. Build 7 revisited SHOP-03. Build 8 revisited SHOP-11 and SHOP-13. Only the voluntary macOS ARM64 development column changed. It has 103 partial results and one failed signature check. No row has a parity pass. Inspect a row with `python3 teleos.py parity --id BUILD-01` to see its exact tested revision.

## Reproduce

In a clean Universal checkout at this revision, follow its `README.md`, `docs/resources.md` and `docs/controllers.md`. Prepare the verified official selection under the label `official` and the optional Home and Orbit Arcade exports. Build the virtual helper and replace `BUILD_ID` with its output. Build the channel helper with `python3 -I tools/channels.py` and replace `CHANNEL_ID` with the resulting digest. Keep each test in disposable storage. Avoid personal libraries and hardware access.

```sh
npm ci --ignore-scripts
npm test
node tools/check-pads.cjs BUILD_ID
node tools/check-channels.cjs CHANNEL_ID
npm run build -- all
npm run build -- all --bundle official --theme --orbit
npm run smoke -- --built macos-arm64
npm run play:smoke -- macos-arm64
npm run play:smoke -- --bundle official macos-arm64
npm run storage:smoke -- --bundle official macos-arm64
npm run console:smoke -- macos-arm64
npm run console:smoke -- --bundle official --theme --orbit --channels CHANNEL_ID macos-arm64
npm run console:smoke -- --bundle official --theme --orbit --snapshot --virtual-controllers BUILD_ID --channels CHANNEL_ID macos-arm64
```

Build 8 ran 437 tests without failures or skips. Both selections built application payloads for Windows, Linux and macOS on x64 and ARM64. All six optional example builds had 291 matching file digests each. The shared official manifest SHA-256 was `ddf5f36c773d292c2e1c0680989bf83773fc6cf9b517fe3bb57ef964e706355c`. The example shop stayed separate from that manifest. Verify the reference and repeat the official staging in Platform with `python3 teleos.py verify --integration`.

Two runs used synthetic public packages and a native directory marker. A desktop review installed mapping XML and a playable game. A second run also checked controller consent in the rendered prompt, disconnection during staging, cleanup and a new connection. The Mac marker was checked separately against the pinned CartridgeKit source.

The hidden console used simulated responses to exercise Gallery review, four featured cards, one on-demand listing, a failed refresh and offline reopening. In the interactive build, the user must opt into public requests. Anonymous GitHub limits, real scheduled checks and changes across multiple public shops still need evaluation. Update history and release tags used in-memory services in the Node test suite.

## Standalone preview checks

Use the instructions in Universal's `docs/previews.md` at build 6. Supply the original ZIPs, extract each verified preview into a new empty folder and move it before checking. Use the inventory digest from the trusted build log. Run the smoke command only on a matching native desktop.

```sh
python3 -I tools/portable.py all --directory RUNTIME_ZIPS
python3 -I tools/portable.py all --directory RUNTIME_ZIPS --bundle official --theme
python3 -I tools/check_preview.py EXTRACTED_FOLDER INVENTORY_SHA256 --smoke
```

Both selections reproduced all six archives byte for byte on the same toolchain. All 12 extractions matched the expected runtime contents and application files. Only the Apple Silicon previews ran. Both hidden console checks preserved their packaged files and removed the test home after process exit.

**BUILD-01 failed.** On macOS, `codesign --verify --deep --strict Electron.app` exited 1 for both previews and the original development runtime. Its ad hoc signature expected a missing resource seal. These unsigned previews cannot satisfy release verification. No signing identity, system exception or installation change was used. Installer behavior, signing, rollback and the other native desktops remain open.

## Evidence limits

The latest run covered all eight library orders, a session crossing midnight into leap day, an imported 11-byte controller mapping and the two bundled Switch profiles. The virtual helper cannot operate physical devices. Bluetooth input reports and output packets were simulated in memory. Hardware requirements with partial observations still need real controllers and native drivers on each target.

- The hidden window exercised the game, log and Home renderer. Dialog answers, focus changes, controllers, battery levels and some display changes were simulated. The test used a synthetic pilot in Comet Run 4.0.1, disposable local projects and the reviewed example shop. No other console or existing progress was involved.
- WebGL pixels and local media checks ran with the compositor enabled. The sample measured offscreen scheduling. The graphics backend and physical display were not independently identified. Audio output was muted. Hardware latency, speakers, screen readers, all target-specific file dialogs and visual equivalence remain open.
- The desktop check registered a disposable local shop, rejected edits during review, installed a game and a controller mapping and exercised the game after removing the subscription. Settings used simulated public metadata and clipboard responses. The interactive build can check approved public sources. Live package downloads, updates to existing copies, credentials and recovery remain open. Keep the release review pending.
- Run the same selection natively on each of the four primary desktops and both voluntary Mac targets. Use independent synthetic data on the official reference host for comparison. Review device evidence separately. See the [remaining slices](next/01-universal-parity.md) and [evidence rules](parity.md).
