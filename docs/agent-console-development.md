# Help develop TeleOS

Use these instructions for requests to test, fix or extend a console or Platform. For playing or making a game, use the chosen edition's own guide. Leave the other repositories and the player's data alone.

## Choose the smallest useful setup

Ask what the contributor wants to try if their goal is unclear. Explain the relevant options before installing any test game, helper or dependency.

| Interest | Where to start |
| --- | --- |
| Try a PC or controller | Offer Universal’s [Compatibility Check](https://github.com/someone-in-texas/TeleOS-Universal/blob/main/docs/testing.md) and let the tester decide whether to share the report. |
| Change Windows or Linux behavior | Use a separate [Universal](https://github.com/someone-in-texas/TeleOS-Universal) checkout. Read [AGENTS.md](https://github.com/someone-in-texas/TeleOS-Universal/blob/main/AGENTS.md) and follow its contributor confirmation before source changes. Then use the [contributor guide](https://github.com/someone-in-texas/TeleOS-Universal/blob/main/docs/agent-console-development.md). |
| Change the Mac console | Use a fresh [Mac](https://github.com/someone-in-texas/TeleOS-for-Mac) source checkout on macOS. Read [AGENTS.md](https://github.com/someone-in-texas/TeleOS-for-Mac/blob/main/AGENTS.md) first and follow its contributor confirmation before source changes. |
| Improve a shared contract or compare editions | Use [Platform's working agreement](../AGENTS.md), [workspace guide](workspace.md) and [parity inventory](../parity/README.md). Begin with the checked-in pin and the relevant rows. |

Use only the authorized source tree. Check the Git root, both origins, branch, local work and exact files each time. Never enable contributor access in another copy, point a development build at a real library or publish on a contributor’s behalf.

## Keep game rules in cartridges

When a game needs a new feature, describe the capability another cartridge would need and define one contract for both hosts. Put storage keys, conversions, labels and gameplay decisions in the cartridge. Keep authorization, resource limits, validation, confirmations, durable writes and recovery in TeleOS. Run game code only in its game document.

Check identity to enforce ownership and isolate storage. Avoid branching on a particular game ID, title, path, key prefix or file fingerprint to choose console behavior. The installer may name the cartridges it bundles (currently only Comet Run). Bundling gives a game no special runtime privileges.

In review, demonstrate the feature with an unrelated synthetic cartridge and test the older, unmodified packages. If a shipped package still needs a compatibility rule, isolate it, document which releases depend on it and test its removal conditions. Do not extend that list for new games. Examples, fixtures and compatibility reports can name the games they cover.

## Try Signal Bench

For input or Home and resume work, offer **Signal Bench**. Its visible counter resets when the document reloads. No progress backup is needed for this test game. Comet Run remains the normal bundled game.

- **Universal** comes with the fixture in its development source. With dependencies ready, use `npm run console:smoke -- --bundle bench` for a disposable check or `npm run console -- --bundle bench` for hands-on testing in a fresh development copy. Omit the flag to return to Comet Run.
- **Mac** contributors can run the [Mac test suite](https://github.com/someone-in-texas/TeleOS-for-Mac/blob/main/docs/TESTING.md) in a clean source checkout. For a manual comparison, offer an isolated test library and the [Bench folder](../contract/fixtures/Bench/) from a reviewed Platform checkout. In a window, choose Add Game, Add Manually and the local game option. Select `Bench/cartridge.xml`. Keep the folder intact. Do not register it in the player's usual library.
- **Platform** contributors can validate the fixture offline with `python3 teleos.py bundle validate --profile fork`. This checks the package. Playing it requires a console. For a comparison use the same unmodified folder and record both host revisions.

Press Return twice to reach Pulse 2. Go Home with Ctrl+Enter on Windows or Linux or ⌘Return on Mac. Resume and press Return once. Expect Pulse 3. Check a disposable Comet Run pilot separately for actual saves and cold relaunch. For controller or shop work, offer the matching [test profile or offline example](bundles.md) only if it helps with the task.

## Record the result

Use synthetic data, preserve failures and distinguish a local check from a physical device observation. Include expected and observed behavior, host revision, OS, CPU and execution mode. Review any exported report with the contributor and remove personal details. Keep changes, submissions and release decisions separate. Follow the [verification guide](parity.md) and [release checks](../release/README.md) for console changes.
