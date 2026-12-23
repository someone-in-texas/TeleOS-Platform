# Foundation verification · 2026-12-23

The [Mac pin](../reference/pin.json) is 2.1.0 build 20. The public main commit and published v2.1.0 resolved to the same revision. This run used macOS 27.2.1 on Apple Silicon, Python 3.9.6, Git and npm 11.19.1. The Universal desktop host under review was `4873d58b722b9bf00f54ddb1f2883a663cf23aeb`, with Platform contract `b83b5d47fcac0b61ecf7b23cca9229bed14df910`. See the [coordination record](../release/coordination.json) for status at that checkpoint. These are development observations. No console parity passes follow from this run.

## Reproduce

- Run `python3 teleos.py verify` in Platform. The 51 Python tests passed, including workspace isolation, failure preservation, invalid manifests, observation integrity, website failure handling and promotion checks. The dashboard matches all 114 inventory rows and the next task covers every ID. `python3 teleos.py release` validated. The explicit coordinated check failed as expected with missing native evidence and pending review.
- With public Mac and Gallery references and a committed Universal checkout, run `python3 teleos.py verify --integration`. The release tag, build, source snapshots, 184 distinct source and check paths with their symbols, Gallery seed and 19 contract files matched. The JavaScript simulation of the pinned bridge passed the buffered tap, clock and event order checks. The same-revision comparison showed zero changes. Comparing the earlier Comet Run listing commit reported 147 changed repository paths while the game tree matched.
- The official default staged 68 reviewed production files plus two notices twice. Manifest SHA-256 was `ddf5f36c773d292c2e1c0680989bf83773fc6cf9b517fe3bb57ef964e706355c`. Official, fork and minimal bundles from both repositories matched byte for byte. The minimal profile omitted the game and substituted the controller. An ignored replacement profile with a separate reviewed input directory also worked.
- In independent clean clones with spaces in their paths and no workspace configuration, run the README commands. Offline Platform checks and clean Universal dependency installation with a populated npm cache, standalone fixture builds without npm, 11 Universal tests, six payload builds and source and built native probes passed. Generated files stayed out of both indexes. The doctor correctly flagged the test clones' deliberate nesting inside ignored scratch. A standalone configuration at the normal root and the fully configured doctor both passed.
- In Universal use `npm run targets`, `npm test`, `npm run build -- all` and `npm run smoke -- --built macos-arm64` on the matching native desktop. Tests and probe were exercised with Node 22.12.0, 24.24.0 and 25.8.1 during the review. For a separate network audit run `python3 -I tools/archives.py all --download`. All six Electron 45.8.2 archives matched locked digests, license files and binary architectures. The offline directory check also passed for the cached native archive.

| Target | Verified | Open |
| --- | --- | --- |
| Windows x64 and ARM64 | Payloads and PE runtime headers | Native installation, desktop launch and device tests |
| Linux x64 and ARM64 | Payloads and ELF runtime headers | Native installation, desktop, sandbox, Wayland/X11, graphics and device tests |
| macOS x64 | Payload and Mach-O runtime header | Voluntary Intel execution |
| macOS ARM64 | Native probe, Mach-O, WebGL 2 pixel, sandboxed main-frame status twice, no renderer Node, denied popup and geolocation, nonpersistent session | Voluntary development only. No game or hardware parity inferred |

One initial clean-clone launch logged a macOS sandbox warning about the helper's absent Resources directory. The guarded preload and pixel assertions passed. A second clean-clone run passed without that warning. Keep the sandbox enabled and investigate any recurring diagnostic on a deployment target.

The [site report](website.md) matched committed and opt-in public Mac version and installation references. The release history directly linked v2.0.0 and included the general release index. Review linking v2.1.0 as well. Windows and Linux coverage is future work. Website observations never gate console changes.

No existing installation, personal library, Bluetooth device, shop install, updater or system power action participated. Native packaging, hardware, real assistive technology and end-to-end game behavior still need evidence. Follow [the next task](next/01-universal-parity.md) and the [open questions](../reference/gaps.md).
