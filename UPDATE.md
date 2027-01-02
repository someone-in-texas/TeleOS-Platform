# Update an existing TeleOS console

Start on the computer where the player uses TeleOS. If there are several copies, ask which one they play. Identify that copy’s edition, location, version, build, operating system and processor. Read the selected project’s instructions. Check the official release and its compatibility before proposing changes.

## Before making changes

1. Explain the exact update, private backup, verification steps and route back to the current version. Let the player save and close their game. Wait for approval of the specific plan before making changes.
2. Use **Back Up All Saves** and export the **Gallery** separately where available. Then quit TeleOS. Preserve the closed library, projects, settings and original software together. Check the backup contents and rehearse recovery on a spare copy.
3. Stop if the source, backup or compatibility is uncertain. Leave forks, local edits, unrelated software and contributor and security settings alone. Never reset, erase or silently replace a copy.

## Follow the matching guide

- **Universal on Windows or Linux.** Follow the [Universal instructions](https://github.com/someone-in-texas/TeleOS-Universal/blob/main/docs/agent-install-instructions.md). Verify the origin, branch and pending changes first. Preserve the whole checkout, including `.local/console-v1/`, and its matching account save data. Test the exact approved revision with locked dependencies and `npm run console:smoke` using disposable data. Review a clean official fast-forward in the original location only after the checks pass.
- **TeleOS Boot.** Follow the [Boot update and recovery guide](https://github.com/someone-in-texas/TeleOS-Boot/blob/main/docs/updates.md). A compatible signed console patch and a replacement ISO have different requirements. A missing service alone cannot establish that a new image is needed. Ask before touching storage. Keep the original ISO and powered-off volume together. Test any upgrade on a separate copy. **Use ISO version** switches back to the bundled console without downgrading the library. Never update a desktop checkout inside Boot or automatically write a device.
- **TeleOS for Mac.** Use the [official Mac update flow](https://github.com/someone-in-texas/TeleOS-for-Mac/blob/main/docs/UPDATES.md). Preserve the app, linked checkout and matching library. Review the proposed change before approving a build or restart.

## Desktop check preferences

Preserve existing choices. Older versions may have a single switch or require a manual update. Starting with 3.0.4, on eligible copies without an earlier choice, **TeleOS checks** are on by default and **Game and controller checks** are off by default. Explain that GitHub receives requests for update information. Let the player respond to the invitation and review any sources. **Not now** waits for the next TeleOS version. **No** suppresses future invitations. Both switches are in **Settings → Updates → Review updates**. A check never authorizes an installation.

## Verify and recover

Confirm the running version and usual library with the player. Check games, saves, settings and screenshots. Explain what changed and where the recovery copy is. If a check fails, stop and preserve both copies. Review recovery with the player using the matching pre-update software and data. Never open newer data with an older reader.
