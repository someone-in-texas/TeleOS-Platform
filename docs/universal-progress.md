# Universal development checkpoint

On 2026-12-24 UTC, Universal `d770832255266413cee43e097a9f8128cbc28555` ran on a Mac with Apple M5 and macOS 27.2.1, build 26B131. The process was native arm64. Node 24.24.0, Python 3.9.6, Electron 45.8.2, Chromium 156.0.8078.159 and a virtual-only SDL 3.4.22 helper were used. The official Mac application was not launched. It remains the recommended Mac edition.

The [first 60 observations](../parity/results/macos-arm64-1f90a2e.json) and the [23 observations at build 4](../parity/results/macos-arm64-d770832.json) cover 81 distinct requirements. Build 4 revisited HOME-03 and SHOP-15. Only the voluntary macOS ARM64 development column changed. No row has a parity pass. Inspect a row with `python3 teleos.py parity --id UPD-03` to see its exact tested revision.

## Reproduce

In a clean Universal checkout at this revision, follow its `README.md`, `docs/resources.md` and `docs/controllers.md`. Prepare the verified official selection under the label `official` and the optional Home and Orbit Arcade exports. Build the virtual helper and replace `BUILD_ID` with its output. Keep each test in disposable storage. Avoid personal libraries and hardware access.

```sh
npm ci --ignore-scripts
npm test
node tools/check-pads.cjs BUILD_ID
npm run build -- all
npm run build -- all --bundle official --theme --orbit
npm run smoke -- --built macos-arm64
npm run play:smoke -- macos-arm64
npm run play:smoke -- --bundle official macos-arm64
npm run storage:smoke -- --bundle official macos-arm64
npm run console:smoke -- macos-arm64
npm run console:smoke -- --bundle official --theme --orbit --snapshot --virtual-controllers BUILD_ID macos-arm64
```

Build 4 ran 333 tests without failures or skips. Both selections built application payloads for Windows, Linux and macOS on x64 and ARM64. All six optional example builds had 255 matching file digests each. The shared official manifest SHA-256 was `ddf5f36c773d292c2e1c0680989bf83773fc6cf9b517fe3bb57ef964e706355c`. The example shop stayed separate from that manifest. Verify the reference and repeat the official staging in Platform with `python3 teleos.py verify --integration`.

## Evidence limits

- The hidden window exercised the game, log and Home renderer. Dialog answers, focus changes, controllers, battery levels and some display changes were simulated. The test used a synthetic pilot in Comet Run 4.0.1, disposable local projects and the reviewed example shop. No other console or existing progress was involved.
- WebGL pixels and local media checks ran with the compositor enabled. The sample measured offscreen scheduling. The graphics backend and physical display were not independently identified. Audio output was muted. Hardware latency, speakers, screen readers, all target-specific file dialogs and visual equivalence remain open.
- The desktop check registered a disposable local shop, rejected edits during review, installed a game and a controller mapping and exercised the game after removing the subscription. Settings used simulated public metadata and clipboard responses. The interactive build can check approved public sources. Remote installation, credentials, activation and recovery remain open. Keep the release review pending.
- Run the same selection natively on each of the four primary desktops and both voluntary Mac targets. Use independent synthetic data on the official reference host for comparison. Review device evidence separately. See the [remaining slices](next/01-universal-parity.md) and [evidence rules](parity.md).
