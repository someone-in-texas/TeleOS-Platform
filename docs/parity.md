# Compatibility and evidence

The same cartridge folder, controller profile and shop catalog must work unchanged on every supported host. Put mappings, collision handling, OS shortcuts and capability checks in the host. Preserve the API, on-disk identity, profile restrictions, data and update semantics. Record a reproducible incompatibility and any opt-in migration options before proposing a change. No silent game-specific exceptions.

Run `python3 teleos.py parity` to see the pin and per-target status totals. Use `python3 teleos.py parity --id PAD-15` to inspect a requirement. The [dashboard](../parity/README.md) is generated from the [inventory](../parity/inventory.json). Edit the JSON, run `python3 teleos.py parity --write` and review both diffs. Ordinary checks reject stale output. See [refresh review](../reference/README.md) for source and link verification.

Stable IDs identify observable outcomes. Each item names its evidence, Mac test or manual check reference, proposed test method, acceptance criterion and target states. Each group names the remaining obstacle to verification. Identical means the observable contract must match. Equivalent allows a native OS interaction with the same result. Hardware needs capability checks and device evidence, including absence and fallback. Decision requires a reviewed platform behavior such as installer or shortcut routing. Keep IDs stable and add new ones for new scope.

## Result files

Use [the sample](../parity/example-result.json) for either implementation. Validate with `python3 teleos.py results parity/example-result.json`. The baseline is always the reviewed Mac commit. Revision is the exact implementation tested. Target mac means the official reference, while macos-x64 and macos-arm64 mean voluntary Universal testing. Record OS, CPU, UTC date, execution mode (static, browser, cross-build, emulated or native), method and actual outcome. Use synthetic data and omit host names, serial numbers, player files, credentials and local paths.

Inspected means code review only. Blocked and untested carry no positive evidence. A failing check stays failed. Automated or manual confirmation requires native execution on the target. Run an unchanged package with the same inputs on both hosts. Record hardware model, connection, graphics backend, runtime, exact test steps, measured result, limitations and reproduction conditions in the observation. Record emulation separately. A successful page or simulated input alone cannot confirm a console requirement. Report unsupported hardware and skipped checks explicitly.

Keep local results in ignored storage. For reviewed shareable claims add a sanitized result file under `parity/results/` and associate its filename via the item's `results` map keyed by target. Review the precise scope of every pass and repeat affected tests on source, dependency, OS or hardware changes. A single example file never promotes a release.
