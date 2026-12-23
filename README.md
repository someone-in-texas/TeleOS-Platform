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
python3 -m unittest discover -s tests
```

These operations work offline. For local integration copy [workspace.example.json](workspace.example.json) to `workspace.local.json`, remove entries you do not use and adjust paths. The [workspace guide](docs/workspace.md) explains identity checks, optional working copies and isolation.

See the [compatibility dashboard](parity/README.md), [source snapshots](reference/README.md), [gaps](reference/gaps.md) and [test evidence rules](docs/parity.md). With official public references configured, run `python3 teleos.py reference --gallery` to verify committed bytes and evidence paths.

[Bundle guide](docs/bundles.md) covers fresh output names, forks, local overrides and the official Mac selection. The [compatibility suite](docs/compatibility-suite.md) adds an optional Node.js diagnostic.

See [release coordination](release/README.md) for the recorded releases, target evidence and public readiness review. The separate [website report](docs/website.md) is always advisory.
