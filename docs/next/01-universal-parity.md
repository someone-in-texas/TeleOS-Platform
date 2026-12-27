# Next Codex task · implement TeleOS Universal parity

Use this as a separate implementation request only when the maintainer starts it. Work locally in TeleOS-Universal and, for evidence, fixtures or common contract work, TeleOS-Platform. No permission to push, publish, tag, change visibility, register runners, spend money, modify settings, install globally, deploy, change another checkout or touch a running console is included. Read the applicable AGENTS.md files first. Verify Git roots, origins including push URLs, branches, local state and ignored paths. Preserve unrelated work. Do not open personal libraries, accounts, saves, captures or subscriptions. Use disposable synthetic data and explicit reviewed exports only.

## Establish the comparison

Start with the [current release policy](../../release/evidence.md), [candidate dashboard](../../parity/README.md#candidate-evidence) and [Settings](../settings.md) and [save requirements](../save-checks.md). Match the Mac appearance by default. Treat the original inventory as the historical comparison. A virtualized result can verify a specific software check after review. Preserve the native procedure below for device and coordinated testing. Never substitute a green workflow for product review.

For work already in progress, read the [development checkpoint](../universal-progress.md) and the linked observations first. Check the current revisions and run the applicable smoke tests. Continue from the unverified behavior in each slice. Preserve working implementations and their regression tests.

TeleOS for Mac is the behavior reference. Start from Platform [pin.json](../../reference/pin.json), [the inventory](../../parity/inventory.json), [known gaps](../../reference/gaps.md) and [evidence rules](../parity.md). The reviewed baseline for this task is public Mac 2.1.0 build 20, `fc3e814f16f52e65c06a2c87944fab8f150630aa`. The Gallery seed is `b787ae33de420c4ab0c47ee071278cb2bbbc7076`. Comet Run 4.0.1 uses the same tree `3ae0d89cd96d642a41c9d0e33c611f6953beb17a` at the Mac pin and the earlier listing revision. No automatic pin advancement. If the approved baseline changed, reconcile this task with the review record before implementing affected behavior.

In Platform run the following commands. Integration needs the three configured committed checkouts. If absent, run the offline checks, record the missing comparison and work from the reviewed snapshot. Never substitute a private worktree.

```sh
python3 teleos.py doctor --share
python3 teleos.py parity
python3 teleos.py parity --id WEB-01
python3 teleos.py verify
python3 teleos.py verify --integration
python3 teleos.py bundle list --profile fork
python3 teleos.py bundle list --profile official
python3 teleos.py release
```

In Universal read docs/architecture.md, docs/targets.md and docs/resources.md. Start with a native Node 24 toolchain, npm and Python 3.9+. Windows can use `py -3`. Respect network and local permission constraints. An initial dependency install and native runtime download require network or populated local caches.

```sh
npm ci --ignore-scripts
npm run targets
npm test
npm run build -- all
npm run smoke -- --built
python3 -I tools/resources.py stage --profile fork --out parity-fixture
```

Use a fresh output label on subsequent stages. Confirm the isolated Electron 45.8.2 probe, single frame-bound host reply, no renderer Node access and separate WebGL pixel result before changing the host. Preserve this regression check. The offline fixture and JavaScript simulation alone cannot prove native parity.

Where available, delegate read-only reviews to independent agents for Mac behavior and tests, Chromium boundaries, input and hardware, and native packaging. Give each specific IDs and committed paths. Keep all writes, integration and scoped Git review with the main implementer. Request a fresh independent isolation and claims review before promoting results. Work sequentially if necessary.

## Build and verify in slices

1. **One unchanged cartridge.** Start with CART-02–07, WEB-01, WEB-03–06, PAD-13, PAD-15–16 and LOG-01. Keep a trusted host and separate sandboxed sessions for game, log and probe. Add a reviewed immutable local origin grant, GET/HEAD, exact MIME and range handling, CSP, main-frame validation and denied permissions. Prove the version 1 page-world API and live getters before the first inline script or module. Use small typed callbacks and deny generic IPC, Node, shell and raw device access. Test stale frames, traversal, malformed paths, redirects, offline requests, permissions and downloads. Match four sparse slots, fresh snapshots, the 80 ms buffered tap, managed and cooperative suspension, pause clocks, resume, fullscreen and close order. Run the exact Signal Bench and prove the log has no game privileges. Start the native matrix in this slice.
2. **Real rendering and storage.** Cover CART-01–08, WEB-07–09, LOG-02 and BUILD-02, BUILD-05–06. Implement safe discovery, startup errors, separately reviewed network policies, ID-scoped storage, isolated reader mounts and windowed file controls. Test original resource hashes before and after play. Launch the unchanged pinned Comet Run from an approved offline bundle. Use disposable pilots, checkpoints and ghosts. Reopen, move the fixture, test an update and prove isolation across IDs. Compare Canvas, audio unlock, timing, resize, seek and a separate WebGL pixel readback. Never copy real browser profiles or migrate existing installs.
3. **Input and controllers.** Cover PAD-01–18, HOST-06–08, WEB-02 and MENU-09. Test the controller panel selector and the bridge request to manage controllers. Decode the synthetic HID vectors, mappings, hats, axes and reserved controls. Implement sparse P1–P4 seats, fifth-player waiting, neutral gating, join, reorder, disconnect, alias suppression, Home and Capture. Evaluate an unprivileged native SDL3 adapter per target, with Raw Input or evdev alternatives where necessary. Gate direct device output on the reviewed descriptors and connection identity. Keep personal profiles input-only. Test hotplug, Bluetooth, rumble ownership, shutdown, latency, battery and absence on real hardware. Repeat Comet Run multiplayer.
4. **Console interaction.** Reproduce HOME-01–13, MENU-01–09 and HOST-01–08 using accessible, responsive controls. Match layout, focus return, controller vs pointer priority, shortcut editing, reduced motion, contrast, sound, TV mode and display transitions. Exercise sleep, lock, interruption and safe cancellation with simulated host services first. Keep privileged appliance work out of scope. TeleOS for Mac remains official and recommended on macOS. Permit Universal voluntarily, with a dismissible first-launch choice between **Get TeleOS for Mac** and **Continue with Universal**. Remember the choice without changing any Mac install.
5. **History and Gallery.** Cover STAT-01–03 and PHOTO-01–05 with controlled clocks, day changes, capture exclusions, PNG metadata, navigation and effects. Verify review, deletion and interruption with disposable fixtures only. Check privacy before sharing any evidence.
6. **Shops and updates.** Cover SHOP-01–17 and UPD-01–12. Start offline with fixtures and a fake repository service. Match provenance, curated pins, package limits, shelf placement, default trust, per-version approval, held confirmation and revocation. Exercise exact quiet trailers, version comparison, missing or incompatible items, forks, unrelated histories, interrupted transfers, rollback and contributor safeguards. Preserve player data and existing origins. No automated real installs or downloads from listings.
7. **Distribution and authoring.** Verify BUILD-01–06 and AGENT-01–04. Review the shared [bundle contract](../bundles.md), default production selection, attribution and commercial constraints. Check the authoring workflow, both hosts, backwards compatibility, documentation, supported targets and release record. Test self-contained packages on clean native systems, offline launch, updates, rollback and removal without touching unrelated libraries. Report website impact separately using `python3 teleos.py site`. Website timing never gates the console.

## Required evidence and stop conditions

From the first slice run the native command on each matching desktop. Use existing authorized hardware only. On an ARM dual-boot machine boot each OS separately and install independent ARM64 dependencies.

```sh
npm run smoke -- --built windows-arm64
npm run smoke -- --built linux-arm64
npm run smoke -- --built windows-x64
npm run smoke -- --built linux-x64
```

For a repeatable local measurement from a clean Universal revision, first review the steps using `npm run desktop:check -- --plan windows-arm64`. On matching native hardware only, run `npm run desktop:check -- --native windows-arm64`. Substitute the actual target ID in both commands and repeat with `--bundle official` if the reviewed bundle is staged. In Platform, use `python3 teleos.py results FILE` on each ignored result. Keep the operator's hardware notes, failed runs and checks on the official app separate. [Reports](../parity.md#result-files) contain partial observations and upload nothing.

Run corresponding new slice tests alongside these checks. Test `macos-arm64` and `macos-x64` for voluntary development where available. Record OS version, CPU and process architecture, native versus emulated execution, exact revision, runtime, devices, inputs, observations and limitations. Missing hardware or a skipped GPU test remains unverified. Keep capabilities honest. Never weaken the sandbox to satisfy a test. If a critical Electron limitation is demonstrated, isolate it with a small test and review the documented CEF fallback before switching.

At each slice compare the same unmodified cartridge, controller and catalog. Record implementation gaps separately from the pinned behavior. Use `python3 teleos.py results FILE` on sanitized observations. Only promote verified inventory rows after review. Regenerate with `python3 teleos.py parity --write`, review the diff, rerun checks, then make focused local commits. Leave unrelated work intact. Never declare broad success from simulated tests or source inspection. Keep coordinated review pending until exact-revision evidence is complete.

Stop the affected operation on any threat to existing installs, unapproved device or network access, incompatible on-disk or game API changes, unsafe packaging, ambiguous repository identity or publication request. Report the issue and continue independent work. End with verified commits, tests by target, remaining blockers by ID and the next concrete comparison. No new product features or publication are included.
