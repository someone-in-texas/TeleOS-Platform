# Website advice

```sh
python3 teleos.py site
python3 teleos.py site --live
python3 teleos.py site --follow-up 2026-12-23T21:00:00Z
```

Use the first command with an optional Website entry in the [workspace file](workspace.md). Supply `--config FILE` to inspect another layout. Local mode checks root and origin, then reads selected committed text at the reported Website HEAD. It ignores dirty edits and never imports site modules, executes scripts, installs packages, builds the site or writes to it. A deliberately configured fork reports that fork's committed text. Omitting the checkout works offline.

The comparison uses the **published** Mac version, build and tag in the [coordination record](../release/coordination.json). It checks the catalog, README, installation and terminal pages, agent instructions, prompt expansion, guide version, footer, release history and discovery metadata. It looks for the Mac README's current installation wording. A future release needs a deliberate update of the expectations and tests. Keep current Mac routing working. Historical links are valid. Absence of a direct link to today's tag is a review suggestion. Windows and Linux coverage is a future launch item while Universal has no recorded public release.

`--live` adds five bounded read-only HTTPS requests to teleos.games for the guide index, agents, installation, terminal and open-source Markdown. No credentials, script execution or redirects. The checker uses narrow text patterns. It cannot prove the generated site's correctness. A template change, a missing page or malformed content may require manual review. Check the reported version against the actual public release before changing a newer site.

Use `--follow-up` with a real UTC deadline to record the intended timing in the report. The example is illustrative. A planned follow-up still shows the work. An elapsed deadline is overdue. The command stores no state and schedules no action. Recheck separately after launch and reconcile the current guides, links, installation steps, agent references and platform coverage.

Website drift, malformed data, missing checkouts, offline mode, worker errors and timeouts are always advisory. Local and live workers have independent deadlines and the command exits successfully on findings. No console build, test, push, promotion or deployment waits for a Website checkout or response. Automated tests use controlled fixtures only.
