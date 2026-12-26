# Starter compatibility suite

For the optional progress contract, follow the [Universal Saves checks and native matrix](save-checks.md). Keep [spec 1](SAVE-SPEC.md) fixtures unchanged when adding a newer generation.

The [offline fixture catalog](../contract/fixtures/TeleOS-Shop.xml) references the Signal Bench cartridge twice and the Test Pad profile once. The synthetic Keys profile is a replacement. All are original MIT examples. Keep test data in disposable output. Never point tests at an installation, actual library or subscription.

```sh
python3 -m unittest tests.test_manifests
node tests/compat.cjs
```

The Python tests check valid and [invalid](../tests/fixtures/invalid) cartridges, controller reports, listings, XML limits, paths, IDs and policy values. These checks cover a conservative packaging subset. They do not execute game content or claim complete Mac parser equivalence.

The Node harness uses a synthetic DOM. A click and Return must produce Pulse 1 and Pulse 2. In an ordinary browser [index.html](../contract/fixtures/Bench/site/index.html) explicitly skips host checks. The page performs no writes, downloads or network requests. In an isolated test host, use the unchanged Bench folder. Check a frozen version 1 bridge at example.bench, four fresh gamepad slots, a valid reduction to two, rejection of five and restoration to four. Suspend, resume, then confirm Pulse 3. Inspect the log separately and verify start and back. Record the actual execution type using [result files](parity.md).

[Report vectors](../tests/fixtures/reports.json) give inputs for the synthetic HID profile. Decode little test packets with report ID 1 including its leading byte. The second packet presses south and up-right with leftX at +1 and a host-only Capture edge. The third presses left with leftX at −1 and Home. Reject the last two. Check neutral wake, repeated and disconnected inputs with injected frames before trying physical controllers. Do not claim HID, pairing, audio, graphics, storage, webview or latency parity from this suite.

With Node.js 22.12+ and the public Mac checkout configured, run `python3 teleos.py compat --reference`. The harness checks a fixed digest before running the committed Resources/Bridge.js in an isolated JavaScript context with simulated WebKit messages. It checks visibility and disconnection, taps at 80 and 81 ms, elapsed time across a 550 ms pause, ordered events and nonpersisted pagehide. Run `python3 teleos.py compat` without a checkout for the fixture alone. These runs use a simulated DOM. No installed host or WebKit data store participates.
