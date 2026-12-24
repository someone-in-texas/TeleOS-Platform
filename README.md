# TeleOS Platform

Common development tools and compatibility reference for TeleOS. [TeleOS for Mac](https://github.com/someone-in-texas/TeleOS-for-Mac) is the official Mac experience and the behavioral reference during parity. The [pin](reference/pin.json) records the reviewed public revision and its release separately.

## Start here

Use Git and Python 3.9+ with the standard library. Run commands at the repository root. On Windows substitute `py -3` for `python3`.

```sh
python3 teleos.py parity
python3 teleos.py parity --id WEB-01
python3 teleos.py doctor
python3 teleos.py doctor --share
python3 teleos.py release
python3 teleos.py site
python3 teleos.py bundle stage --profile fork
python3 teleos.py verify
```

These operations work offline. For local integration copy [workspace.example.json](workspace.example.json) to `workspace.local.json`, remove entries you do not use and adjust paths. The [workspace guide](docs/workspace.md) explains identity checks, optional working copies and isolation.

`verify` checks the pin, dashboard, release record, local links and exclusions, runs `python3 -m unittest discover -s tests` and exercises the diagnostic if Node.js 22.12+ is available. With committed Mac, Gallery and Universal checkouts configured, run `python3 teleos.py verify --integration` to add source and contract comparison, repeat official staging in disposable storage and test the committed Mac bridge with Node. Neither mode contacts the website.

See the [compatibility dashboard](parity/README.md), [source snapshots](reference/README.md), [gaps](reference/gaps.md) and [test evidence rules](docs/parity.md). With official public references configured, run `python3 teleos.py reference --gallery` to verify committed bytes and evidence paths.

[Bundle guide](docs/bundles.md) covers fresh output names, forks, local overrides and the official Mac selection. The [compatibility suite](docs/compatibility-suite.md) adds an optional Node.js diagnostic.

See [release coordination](release/README.md) for the recorded releases, target evidence and public readiness review. The separate [website report](docs/website.md) is always advisory.

See [foundation verification](docs/foundation-verification.md) and the [Universal development checkpoint](docs/universal-progress.md) for reproducible tests, partial evidence and remaining hardware checks. The [implementation prompt](docs/next/01-universal-parity.md) sequences the Universal parity work and defines the evidence needed for each slice.
