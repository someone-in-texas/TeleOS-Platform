# Website advice

```sh
python3 teleos.py site
python3 teleos.py site --public-source universal --public-source platform
python3 teleos.py site --live --public-source universal --public-source platform
python3 teleos.py site --follow-up 2026-12-23T21:00:00Z
```

Use the first command with an optional Website entry in the [workspace file](workspace.md). Supply `--config FILE` to inspect another layout. Local mode checks root and origin, then reads selected committed text at the reported Website HEAD. It ignores dirty edits and never imports site modules, executes scripts, installs packages, builds the site or writes to it. A deliberately configured fork reports that fork's committed text. Omitting the checkout works offline.

The [coordination record](../release/coordination.json) supplies actual published versions, builds and tags. Source visibility is a separate, explicit input to this offline comparison. Use `--public-source` once per public project without a release, or to rehearse that scenario. The options do not query GitHub, change visibility or imply approval. Use `mac`, `universal` and `platform`. A recorded publication takes precedence for that edition. The optional `channel` distinguishes a tagged `source-preview` from a `stable` release. Older records without this field describe stable releases. This classification only describes publication and grants no readiness credit.

| Expected state | What to check |
| --- | --- |
| Private | Keep public install links and edition claims on hold. An unpublished edition defaults to private unless explicitly selected. |
| Public source preview | Link the selected source and guide. Name the development preview and its limits on the same line as the edition. Avoid advertising an installer or published tag. |
| Published source preview | Link the exact version, build and tag with the development preview label. Give source setup instructions, limits and a link to release history. |
| Published stable | Match each edition's own version, release history and complete tag. Keep historical links. |

Platform is a source repository for contributors. Make clear that players and game authors only need one console. Once both editions are public, use the shared agent prompt for all operating systems and verify Mac, Windows and Linux routing plus both Universal architectures. Compare the catalog, installation and terminal pages, agent instructions, prompt expansion, guide version, footer and discovery metadata. A guide series such as 3.0 can describe upcoming work while the published version is still 2.1.0. Review that difference before updating the site.

The shared guide index can point to the compatibility and release pages instead of naming a build. Check both installation guides and the precise Mac version, build and tag together on the live release page. A series such as 3.0 does not establish the patch version.

Local checks read the Website README’s guide series separately from the published Mac reference. If the README names that reference, its version and build must belong to the same Mac release. The checker also compares `macBuild` in the site catalog when present. It still recognizes earlier guides that named their build inline.

`--live` adds five bounded read-only HTTPS requests to teleos.games for the guide index, agents, installation, terminal and open-source Markdown. No credentials, script execution or redirects. The checker uses narrow text patterns. It cannot prove the generated site's correctness. A template change, a missing page or malformed content may require manual review. Check the reported version against the actual public release before changing a newer site.

Use `--follow-up` with a real UTC deadline to record the intended timing in the report. The example is illustrative. A planned follow-up still shows the work. An elapsed deadline is overdue. The command stores no state and schedules no action. Recheck separately after launch and reconcile the current guides, links, installation steps, agent references and platform coverage.

Website drift, malformed data, missing checkouts, offline mode, worker errors and timeouts are always advisory. Local and live workers have independent deadlines and the command exits successfully on findings. No console build, test, push, promotion or deployment waits for a Website checkout or response. Automated tests use controlled fixtures only.
