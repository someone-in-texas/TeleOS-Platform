# Reviewing a TeleOS candidate

Use [the dashboard](../parity/README.md) to see current evidence alongside the older Mac comparison. The [release policy](../contract/readiness/v1/policy.json) gives every check a stable ID, tier, applicable editions, test method, accepted evidence and reason. Its inventory digest covers the original criteria, class and method, independent of status. Its fixture digest covers relative paths and SHA-256 values under the portable save fixtures. Changing either needs a new scope review.

The published Mac version remains the reference for existing behavior. For 3.0 use [Settings](../docs/settings.md), [Save Data](../docs/save-data.md) and [save acceptance](../docs/save-checks.md) for the new behavior. Preserve the original choices in the new categories. Controller configuration moved from the Home sheet to Settings. Both ways into Save Data must work. The current controller inspection and desktop-only data management rule supersedes earlier transfer exercises. Keep historical comparison rows intact.

## Decision rules

| Mode | Requirements |
| --- | --- |
| Source preview | All applicable Tier 1 checks on **each** Universal target, reviewed Mac comparisons, clean setup, limitations, explicit preview labeling and a publication audit. A development version is valid. Source instructions must work independently. |
| Stable | The same critical behavior, current Mac and Universal candidates, aligned version and common capabilities including saves, distribution review for everything offered, at least 95% of Tier 2 separately on each target and individual approval for every gap. The maintainer must approve compatibility and the stable scope. |
| Coordinated | Retain the original exhaustive native inventory, exact product revisions, pin and approval checks. For 3.0 also satisfy every applicable new check on native hardware, including devices. The older coordination format remains readable. |

All three are offline and read-only. They never publish or grant authorization. The normal development report and CI validate records without requiring readiness. Run the selected gate explicitly and preserve its exit status. Technical readiness, the publication audit and the owner's decision are separate. An incomplete audit fails the gate. A pending owner decision prohibits publication even after a successful check.

**Count each ID once.** Compare `100 × passes ≥ 95 × applicable` as integers. Blocked, skipped, stale, excluded, unreviewed and missing observations stay in the denominator. An unavailable motor leaves a physical check open. The ownership and cancellation logic is critical even on a computer without a motor. Test Canvas output and the fallback when WebGL or media is unavailable. Never grant shader, video or physical GPU credit from a fallback.

A crash in normal use, unsafe recovery, inaccessible core command, consent or security failure, data loss, silent divergence or unintended replacement blocks every mode. Record the incident as a failure with the corresponding risk even for optional behavior. Isolate an optional feature safely and review the fallback before removing an advertised claim. No critical exclusion, dropped target or cross-target averaging is allowed. There is no quota of volunteer reports.

## Reviewing a report

1. Start with the exact product commits in [review.json](review.json). A null entry means there is no selected candidate. Verify repository, test version, CPU, OS, machine, trigger, run, limitations and artifacts independently. Ensure both source and packaged tests used the reviewed bytes. Compare the same unmodified game, controllers and catalogs. Development tests on macOS stay separate from official Mac evidence.
2. Validate each **data file** with `python3 teleos.py results FILE --revision FULL_SHA --target linux-arm64`, substituting the actual target. Inspect every subcheck, including hidden skips and incomplete runs. Never run an attachment. Keep logs, machine details and test outputs local. Obtain evidence for the other targets independently.
3. Review the [closed format 2 reader](../contract/readiness/v1/evidence.py). It requires the current policy SHA-256, reference, aggregate fixture digest, complete tested SHA, UTC date, actual OS, image, display backend, machine, process architectures and runtime versions, execution mode, source, run number, limitations and observations. Null processes indicate missing components. Each ID has one method, outcome, reason and risk per file. The policy supplies the exact test description. Preserve separate files for additional observations.
4. Only after review, copy the exact sanitized bytes to `release/evidence/SHA256.json` and append a report entry with `digest` and an explicit `accepted` list of passed IDs in [the index](review.json). An empty list grants no credit. A change to a report invalidates its digest. Limit credit to behavior actually demonstrated. Keep blocked and failed subchecks visible even if the process finished successfully. Do not import paths, account names, device IDs, untrusted text, scripts, raw logs, images or saves.
5. Keep evidence in chronological order. A retry cannot clear a failure by itself. Add a resolution with `target`, `id`, `failure` and `replacement` digests and a concise `reason` only after reviewing the fix and a later accepted pass. Safety incidents stay open across revisions. Other stale results give no credit. A newer blocked or skipped result replaces a preceding pass in the count. Review contradictory results before accepting any claim.
6. Record each limited decision in `exceptions` with `target`, `id`, `kind`, `approved`, `reason` and `fallback`. A reviewed `gap` uses null fallback. An `excluded` optional feature requires a verified Tier 1 fallback ID and a documented, tested isolation decision. Scope changes are policy changes. Review the exact diff, reset affected decisions and sign off independently. Regenerate with `python3 teleos.py parity --write`, inspect the diff, then run `python3 teleos.py verify`. Testing never updates approval flags.

A reviewed resolution applies only where its replacement is eligible. A VM retry can close a software incident for preview or stable while the native gate still needs proof. Changing candidates keeps the old review readable and reopens safety incidents until there is accepted evidence on the new candidate. Never close a problem on one OS image based on a pass on a different image.

A same-architecture virtual machine can satisfy a software check on the observed system. Record it as `virtualized`. A Windows Server run cannot establish Windows 11 desktop integration. Xvfb cannot establish Wayland, HDMI, physical timing or device behavior. Synthetic controllers exercise logic. Translation, inspection and cross-builds can support diagnosis only. Legacy V, E and P rows retain their original meaning.

## What to repeat

Run `python3 contract/readiness/v1/retest.py BASE_SHA HEAD_SHA --release` from the reviewed checkout. Universal carries the same file under `vendor/contract`. Use two full Git commit IDs. Without `--release` it reports affected scope for routine development. Always run the core suite for the actual release candidate.

| Changed area | Repeat |
| --- | --- |
| Prose and links | Documentation validation. Commands, code blocks and executable installation instructions trigger broader checks. |
| Reviewed evidence | Revalidate the policy, reports, digests, dashboard and decisions offline. An evidence-only commit does not change the tested product revision. |
| Console presentation and navigation | Listed Home, Settings, input, host, shop, photo and related checks. Exercise affected devices and displays too. |
| Electron, SDL, bridge, permissions, driver or OS support, storage, shared contracts, installation, packaging, workflows, specs, fixtures or release metadata | All applicable checks across the primary targets and Mac. Review the optional macOS builds separately. |
| Unknown path, missing comparison, mixed or uncertain changes | Use the wider scope. Include changes outside Git such as a runner image, driver or toolchain upgrade. |

Preserve earlier physical reports. For unchanged hardware behavior record the original digest in `carry` with the target, ID and a reason describing the reviewed source and dependency comparison. Keep the date and revision in the original. This is historical context only. Repeat the check when affected or uncertain. A carried observation can never become a new native pass.

For Boot, also apply the [image decision checklist and examples](boot-images.md) to each supported base and variant. Record test scope and player delivery separately.

## Volunteer observations

Validate a small [Compatibility Check report](../contract/readiness/v1/compatibility.example.json) with `python3 teleos.py results FILE`. The [allowlist](../contract/readiness/v1/compatibility.json) separates measured outcomes, personal confirmations, skipped steps and failures. Treat the file as an untrusted lead. Ask for the exact tested public revision and reproduction separately. Confirm scope, actual execution mode and runtime independently. If the environment is uncertain or the behavior was skipped, leave the claim open.

Only the four named physical observations from a confirmed physical run are eligible for individual community review. Transcribe a verified claim to a separate format 2 record with volunteer provenance and the community method. A report cannot promote itself, establish full game compatibility or waive a failure. Report sensitive problems privately to the maintainers. Keep one issue with the affected edition and link to it when a shared contract change is needed.
