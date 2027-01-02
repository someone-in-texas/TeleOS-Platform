# Does Boot need a new ISO?

Make two decisions for **each supported image and variant**. First decide which builds and tests will establish compatibility. Then decide what players can safely use. A fresh test ISO can supply evidence while the published image stays unchanged. Mac, Universal and Boot need not advance together.

Use the [retest map](evidence.md#what-to-repeat) and the [Boot update contract](https://github.com/someone-in-texas/TeleOS-Boot/blob/main/docs/updates.md) with this checklist. Inspect the contract and verifier **at the revision on each image**. A later verifier cannot relax an older image’s rules. This is a reviewer decision. It changes no pin, service, notice, build, signature, release or approval.

## Compare committed changes offline

From Platform, pass the roots of two authorized, independent public checkouts and full commit IDs. Use the Boot revision that produced the ISO. To compare two Boot integrations, run

```sh
python3 teleos.py boot-review --boot "$BOOT" --universal "$UNIVERSAL" \
  --base "$ISO_BOOT_SHA" --head "$PROPOSED_BOOT_SHA"
```

To ask whether a proposed Universal change could fit the original ISO, leave the Boot base fixed. Supply the proposed console revision, including any Boot integration changes. For example, flag a new network request even if it appears in a single existing UI file.

```sh
python3 teleos.py boot-review --boot "$BOOT" --universal "$UNIVERSAL" \
  --base "$ISO_BOOT_SHA" --console "$PROPOSED_UNIVERSAL_SHA" --impact network
```

- **Identify the inputs.** The tool checks both origin URLs, reads committed trees and resolves each Boot lock, including its protected library inputs. All referenced objects must be local. It ignores working changes and never fetches, runs code from either checkout or reads player data. Missing inputs or unsupported metadata stop the comparison. Check provenance independently.
- **Read the JSON.** Each variant has its own `tests`, `players`, `evidence`, `imageReasons` and open `review` items. `universalRetest` gives the conservative scope from the shared retest map. `estimatedSignedBytes` counts the proposed edits and format 1 overhead when a patch is plausible. A version or build change alone provides no patch payload. Only the actual package verifier can establish whether every byte can be reconstructed.
- **Supply independent evidence.** By default both variants get a source assessment and player delivery stays on hold. For one previously verified image, append `--image "$RECORD_JSON" --iso-sha256 "$ISO_SHA256"`. Use that image’s format 2 `record.json` and its independently checked digest. This records your digest and matches the declared identity to the lock. It does not open or hash an ISO, authenticate a channel, inspect a running selection or verify an update.
- **Add what the diff misses.** Repeat `--impact` as needed. `system`, `runtime`, `helper`, `reader` and `trust` broaden the plan to a test image. Use `trust` for a change to the trust built into the ISO. `network`, `permission`, `toolchain`, `rollback-failed` and `unknown` hold delivery for investigation. For example, use `--impact system --impact permission` for a service that needs new privileges. The result retains the ISO test requirement and the hold.
- **Review the result.** The rules cover the format 1 verifier reviewed on builds 6 and 7. An unfamiliar verifier, changed source layout or unclassified input needs human review. A successful command means it produced a report. Read each recommendation and complete the checks below before deciding what to ship.

## Review one base at a time

1. **Identify the pair.** Record the previous published console and proposed commit, each Boot integration revision, the ISO revision, SHA-256 and build, keyboard or devices variant, bundled console commit and build, inventory digest, library reader and update authority. Keep the integration pin separate from the portable library baseline. Check the image manifest against the actual installed inventory. Identify any already selected console and its highest accepted build.
2. **Compare the whole change.** Compare the candidate directly with this ISO, including any skipped releases. Inspect paths, content hashes, permissions, generated metadata, dependencies, runtime, native helpers and package inventories. Include builder and toolchain changes, kernel, firmware, drivers, services, privileges, base OS packages, security advisories and support dates. Check what changed outside Git, even at the same version. Use the widest applicable test scope. A desktop diff alone cannot determine delivery.
3. **Check the delivery path.** Verify the exact format, key, channel and audience on the base. Check the proposed package against that base and variant without chaining patches. A plain 3.0.3 image has no configured update authority. A key with no URL can permit a signed local rehearsal only. Neither can check a public service. A failed signature, outage or absent channel alone says nothing about the need for a new ISO.
4. **Prove recovery both ways.** On disposable copies, test cold launch, consent and revoked permissions, settings, controllers, shop receipts and source decisions, saves, storage and offline restart. After using the candidate, disconnect the network, choose **Use ISO version**, reopen the same synthetic library with the bundled console and verify another save and reload. This switches the console only. It never downgrades the library. If a reader changes, preserve the powered-off original with its ISO, verify a backup, obtain separate approval to upgrade a copy and rehearse recovery with the untouched pair.
5. **Choose and record a route.** List changed components, evidence and gaps for each base. Record separate test and player decisions, the minimum supported image, recovery steps, reviewer, date and follow-up in the release review. Hold distribution if provenance, scope, compatibility or recovery remains uncertain. Keep [release modes and evidence credit](evidence.md#decision-rules) independent.

## What the current verifier permits

The [package comparison](https://github.com/someone-in-texas/TeleOS-Boot/blob/main/tools/console_update.py) and [image verifier](https://github.com/someone-in-texas/TeleOS-Boot/blob/main/image/session/console_release.py) require one exact Linux x64 base, variant, `console-v1`, a distinct commit, a higher console build and a nondecreasing numeric version. Format 1 allows only existing nonexecutable `.js`, `.cjs`, `.html` and `.css` files under `resources/app/src/console/`, excluding `storage.cjs`. The verifier reconstructs generated metadata and checks the complete target inventory. Limits include 256 changes, 2 MiB per changed file and 8 MiB for the signed package. Recheck the signed bytes and stored selection on the image. A matching path cannot establish that new behavior is safe.

| Recommendation | Evidence to obtain | What players can receive |
| --- | --- | --- |
| **Keep the current image and console** | Confirm unchanged Boot inputs and compatibility. Run applicable project checks and review base security independently. | Leave both in place. |
| **Test a console update on the current ISO** | Verify a cumulative package for each supported base and variant, including a jump over a skipped release. Exercise focus, rendered text, dismissal, offline restart, interrupted staging, failed launch and rollback with saves intact. | Offer only the existing explicit review on images with verified compatible delivery and recovery. Otherwise keep the current selection and explain the limit. |
| **Build and test a new ISO** | Check a clean image, boot, affected devices, storage, upgrade and recovery. Record the required base and manual recovery path. | Consider a replacement image only after independent review. Keep the old ISO and its original volume together. |
| **Hold for review** | Resolve missing inputs, unsupported bases, conflicting results, failed verification or rollback. Widen testing. | Preserve both copies and give manual guidance. Never infer “new image required” from a network error. |

## Worked decisions

| Change from this base | Test decision and player decision |
| --- | --- |
| Mac-only fix or website wording | Verify unchanged Boot packages and dependencies. Keep both image and console. The website has no role in approval. |
| A newer game or Gallery is published independently | Leave the ISO in place. Players can review game and catalog updates separately. A removed starter must stay removed. |
| Replace the offline game, catalog, source history or their packagers on Boot | Test new keyboard and devices images. Format 1 cannot replace these resources. Check a clean offline setup, a retained older game and a pending source change. Verify the previous reader can reopen a separate library copy before advising reuse. |
| Only the desktop checkout launcher changes | Verify the Boot packages are unchanged. The keyboard and devices images already start Universal with a bundled native channel helper. Changes confined to `tools/run.cjs` or `tools/standard-channels.cjs` need desktop checks. Changes to the helper, its build inputs or packaged host code require a new image test. |
| An external test recorder changes how it observes a save warning | Keep the verified image and console. Invalidate affected observations and rerun those tests against the same image. A check shipped under `src/checks/` in Universal changes the installed package and needs an image test if included. |
| Boot’s guest archive permissions change with the same build number | Review [the build 7 correction](https://github.com/someone-in-texas/TeleOS-Boot/commit/6b7584932164444a33f97f2d278147dbd331ef29). Verify a private checkout and the guest’s access to the offline mirror. Test images for the changed inputs and compare their package and image digests. A matching, verified correction can stay in use. |
| Wording or focus in an existing console panel | Test a cumulative console update on the current ISO. A configured devices image may qualify after verification. On a plain keyboard image with the same version, keep the installed console and provide manual help. Check both inventories separately. |
| A new request, endpoint or permission, even inside an eligible UI file | Hold for network, privacy, consent, trust and offline review. Test opt-in, retry, withdrawal and failure. A new service, key replacement or file layout needs a new test ISO. A wording-only review cannot cover this change. |
| UI change plus a kernel patch, driver, native helper, firmware or runtime change | Build and test a new ISO. The larger scope governs. Test the console interaction as well as the affected hardware. Review security fixes even without a console release. |
| Same version, different package digest or builder | Invalidate affected results. Identify the changed bytes and recheck provenance. Hold if unexplained. If a runtime changed, test a new image. |
| Unknown inventory, unsupported image, unverifiable signature or missing evidence | Hold this base. Obtain the exact image and contract or document the support boundary. Do not extrapolate from a working variant. |
| Candidate runs but the ISO console cannot reopen saves offline | Hold the patch. Investigate the reader and test a new image with a separately upgraded copy and recovery before recommending a transition. |
| Boot 3.0.2 build 6 to 3.0.3 build 7 | The file layout and library reader changed. The old patch format cannot deliver this upgrade. Use a new image and follow the [copy upgrade procedure](https://github.com/someone-in-texas/TeleOS-Boot/blob/main/docs/updates.md#moving-to-boot-303). Check that build 7 refuses the original, the upgraded copy survives a second boot and build 6 can still use the original. |

## Record and repeat

Use one row per base and variant in the reviewer’s notes. Keep private paths, personal data and raw logs out of release records.

| Base, ISO hash, variant, inventory, reader and authority | Old and new commits, builds and changed inputs | Test route, checks and results | Reuse rationale and missing evidence | Player route, recovery, reviewer and follow-up |
| --- | --- | --- | --- | --- |
| Identify the exact pair | Include skipped releases | Record execution mode | Include invalidations | Leave pending until reviewed |

During iteration, reuse immutable inputs only after matching all relevant hashes, toolchain, policy and provenance. Retain earlier results with their original revision and execution mode. Always rerun the core suite on the actual candidate. Keep VM software and physical evidence separate.

For timing work on dedicated x86-64 Linux with KVM, measure cold and cached builds, package checks, VM boots and physical reboots separately. Compare wall time and failure rates before parallelizing independent keyboard, devices and fault cases in separate, adequately provisioned guests. Keep save → reboot → restore, update → rollback and interrupted-write recovery in order on the same synthetic volume for each scenario.
