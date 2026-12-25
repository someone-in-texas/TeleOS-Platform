# Open compatibility questions

These observations refer to the [pinned public tree](README.md). Keep observed Mac behavior and proposals separate. Resolve uncertain cases with disposable native tests before relying on them.

| Inventory | Observation | Follow-up |
| --- | --- | --- |
| SHOP-01 | SHOP-SPEC asks for 1–32 collections. ShopCatalog checks the upper bound and requires members inside each supplied group. | The [pinned Swift reader](../docs/universal-progress.md#profiles-and-dynamic-controls) accepted a zero-group fixture and rejected an empty group. Keep authored catalogs nonempty. A packaged Mac app remains untested. |
| SHOP-04, BUILD-02 | docs/ART.md describes four fallback titles and twelve remote stills. The reviewed Gallery XML and notice now include five covers, 18 remote still references and four local Sustain images. | Follow the reviewed build selection. Revisit descriptive counts with the next approved source refresh. |
| SHOP-17 | SHOP-SPEC mentions scripts/review-public.py, absent from this Mac tree. | Do not invoke an assumed reviewer. Separate syntax checks from real remote identity and transfer review. |
| WEB-01, PAD-15 | The cartridge API table omits pollGamepads, described separately and implemented by Bridge.js. | Both WebKit and Chromium exercised instantaneous polling and one-use buffered taps with synthetic frames. Preserve both methods and check timing on physical controllers. |
| WEB-06 | Mutation observation covers specific attributes. Changing a CSS class alone may leave custom windowed-only controls stale. | [WebKit and Chromium](../docs/universal-progress.md#profiles-and-dynamic-controls) reproduced this case. Prefer `data-teleos-windowed` on dynamic controls. Keep independent host checks for each sheet. |
| CART-03, CART-04 | Installed paths may be trimmed. Shop paths use exact spelling. Entry and log distinction checks path spelling. | Exercise case, Unicode, hard links and aliases per filesystem. Keep build input selection conservative. |
| CART-06, WEB-03 | HTML responses carry CSP. Timer interception does not pause workers, wall time, network or promises. | Validate request, navigation, permission, storage and media isolation separately in Chromium. |
| PAD-05, PAD-06 | Direct and OS aliases can report the same device twice. Mac driver permissions depend on identity and descriptor. | Test real aliases per OS. Never grant a personal profile native output rights. |
| WEB-09, BUILD-05 | Comet Run renders Canvas. Mac's WebGL probe can skip when WebGL 2 is unavailable. | Require a separate actual pixel test, audio and hardware timing evidence. |

## Still unaudited by execution

No installed Mac build, personal library, external game source, real update, installer, shop download or live permission flow was exercised for this audit. Source paths and existing test names locate the intended checks. Real assistive technology, localization, display scaling and focus across desktops, GPU and codec coverage, suspend and lock, native pickers, physical Bluetooth controllers, lights, battery and motors, power, interrupted updates, signed packaging, repository service failures and filesystem behavior all need hands-on evidence. The inventory covers the observed panels and key transitions. Exhaustive combinations of state, hardware, game code and accessibility settings remain open.
