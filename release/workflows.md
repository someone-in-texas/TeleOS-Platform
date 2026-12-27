# Running private checks and reviewing a candidate

These checks are for console maintainers. Playing or making a game needs only the chosen console. Platform does its own portable validation. Universal tests desktops without fetching another private repository. Run the paired integration check locally after reviewing both commits. Neither workflow signs, publishes or promotes anything.

## Selection

Use the Actions tab or the GitHub CLI after the workflow is on the default branch. A branch-only workflow cannot be selected for [manual dispatch](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow). During private development only, the canonical `codex/teleos-3-readiness` branch also recognizes a final `[CI pilot]` on the Platform commit subject, or `[CI quick]`, `[CI full]` and `[CI full windows-arm64]` on either project. Use these on a necessary reviewed change. They choose one execution path and never run the subject as a command. A full target selection can also name any of the other three primary targets. This narrow bootstrap is inert on public repositories, forks, pull requests and every other branch.

| Change | Private | Public |
| --- | --- | --- |
| Prose | Local links | Local links |
| Evidence | Schema, inventory and review checks | Same |
| Code push | Platform once or Universal Linux x64 quick | Platform once or Universal quick on all four |
| Pull request | Reuse a same-repository push. Check fork changes without secrets. | Test high-risk merges in full. Reuse routine same-repository checks. |
| Explicit full | Portable checks or all four desktop producers and four recipients | Same |
| Weekly | No scheduled jobs | Full only on the canonical public default branch |

Unknown diffs are high risk. See the [retest rules](evidence.md#what-to-repeat). The target selector keeps Platform portable and never changes a release denominator. A focused Universal full retry produces a pilot but does not replace a complete interchange run. Superseded runs on the same ref cancel. Read the results of **all** jobs. A failed, cancelled or unexpectedly skipped component cannot make the run green.

Use a trusted clone of Platform on the intended commit with Python 3.9+ and Node.js 24. The CI helper writes a small receipt in a new `out/readiness` folder. Use an empty disposable checkout per invocation. Reproduce the pilot with `SUITE=pilot GATE=report python3 -I tools/check_platform.py` or run `python3 teleos.py verify` for the full suite. Use the [release commands](README.md) for a decision. `GATE=report` only validates. An explicit gate propagates its exit status.

```sh
repo=someone-in-texas/TeleOS-Platform
gh workflow run readiness.yml --repo "$repo" --ref main -f mode=quick -f target=all -f gate=report
gh run list --repo "$repo" --commit "$reviewed_sha" --json databaseId,event,headSha,status,conclusion
gh run watch "$run_id" --repo "$repo" --exit-status
gh run view "$run_id" --repo "$repo" --json headSha,event,conclusion,jobs
gh run download "$run_id" --repo "$repo" --name platform-checks --dir "$empty_folder"
```

Replace variables with the authorized ref, immutable SHA, numeric ID from that SHA, and a new empty destination. Specify `-f mode=full` for all conformance work. On Universal omit `-f gate=report` and specify the target or `all`. Use `gh run rerun RUN_ID --repo REPO --job JOB_ID` only after diagnosing a transient failure on unchanged inputs. Preserve the earlier attempt. A fixed product needs fresh evidence on the new SHA. Never infer the result from the latest run.

## Cost and trust

Universal uses standard Ubuntu 22.04 x64 and ARM64 runners for Xvfb desktops. Ubuntu 24.04 handles Linux recipient jobs and portable checks. Check the image, architecture and job name separately for each report. A sandbox launch refused on 24.04 remains a gap on that image even when the same target works on 22.04. Never disable the sandbox or change host security policy to make the test pass.

Use [standard runners](https://docs.github.com/en/actions/reference/runners/github-hosted-runners) only. Inspect [account usage](https://github.com/settings/billing/usage) and [budgets](https://github.com/settings/billing/budgets) before private work. Check the [current rates](https://docs.github.com/en/billing/reference/actions-runner-pricing), shared compute and [artifact allowance](https://docs.github.com/en/billing/concepts/product-billing/github-actions). Round each job up to a minute. Add concurrent work, cancellations and retries. Use an enforced zero overage limit. The pilot and normal Platform job each have a ten-minute upper bound and one small two-day JSON receipt. There are no automatic retries. Wait for renewed capacity if necessary. Never change billing to unblock verification.

Official actions are pinned to complete commit IDs. Review release source and inputs again before changing them. Both projects use [checkout v7.0.1](https://github.com/actions/checkout/releases/tag/v7.0.1), [setup-node v7.2.0](https://github.com/actions/setup-node/releases/tag/v7.2.0) and [upload-artifact v7.0.2](https://github.com/actions/upload-artifact/releases/tag/v7.0.2). The desktop matrix also uses [setup-python v7.1.0](https://github.com/actions/setup-python/releases/tag/v7.1.0) and [download-artifact v8.0.2](https://github.com/actions/download-artifact/releases/tag/v8.0.2). Use read-only contents, no checkout credential persistence or writable dependency caches. Never expose credentials to an untrusted PR or run its downloaded artifacts. Keep raw logs, private identifiers, captures and game files out of reports. Treat retained Actions history as potentially public.

Validate downloaded JSON with [the evidence guide](evidence.md#reviewing-a-report) on an independently trusted Platform checkout. Confirm the exact Universal SHA with `git rev-parse HEAD` there and run `python3 teleos.py verify --integration` in Platform. Updating a reviewed receipt never implies permission to publish. For rollback, cancel the specific run if authorized, revert the offending workflow change in a new commit on the appropriate branch, run local validation again and review the resulting diff. Preserve audit history and other people's work. Never reset or force a shared branch.
