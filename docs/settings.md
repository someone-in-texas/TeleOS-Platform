# Settings navigation and compatibility

This is a development review of the two-pane console screen. The [Mac reference](../reference/pin.json) remains 2.1.0 build 20. Its eleven scrolling choices are the baseline for [MENU-01 through MENU-09](../parity/README.md#settings-menus-and-sound). The new layout changes their grouping. It does not change a game contract, controller profile, catalog, installation, version number or update policy.

## Action map

Home shows up to 20 covers. With more games installed, a four-square **All Games** tile appears just before **Add Game**. It opens the list at game 20 in the current order. The bottom **All Games** button and **G** still start at the top. **Go To** or resuming a game farther down the list can temporarily put its cover in the last slot.

The Mac keys live in the existing preferences domain. Universal keeps volume and switches inside `settings` in its existing format 1 profile. The shortcut dictionary is separate on both hosts. No migration or new persistent navigation key is needed.

| Previous choice | New page | Mac key or command | Universal key or command | Default and behavior |
| --- | --- | --- | --- | --- |
| Home music | Sound | `music` | `music` | 2 of 5. Left and Right clamp at Off and 5. Select cycles. The Home speaker mutes or restores the last level. Mac remembers the previous volume in memory and Universal retains `previousVolume`, initially 2. |
| Menu sounds | Sound | `chimes` | `chimes` | On. Independent of music and the game's sound. |
| Menu haptics | Controllers | `menuHaptics` | `haptics` | On. Stop menu pulses when disabled. Leave game rumble alone. |
| TV scaling | Display | `tvScale` | `tvScale` | On. Resize compatible game content, including on resume. |
| Start in full screen | Display | `fullscreen` | `fullAtLaunch` | Off. Applies at the next ordinary launch. Opening Settings never changes the display mode. |
| Reduce motion | Accessibility | `motion` | `reduced` | Off. Also respect reduced motion requested by the operating system. |
| Keyboard & Mouse | Keyboard & Mouse | `keyboardMouse` | `keys` | Open the existing six-command editor. Both read `keyboardShortcuts`. Missing entries inherit defaults, explicit clears stay clear. |
| Manage Shops | Shops | `manageShops` | `shops` | Use Discover's manager and existing trust, subscription, wishlist and review decisions. Return to the invoking row. |
| Updates | Updates | `updates` | `updates` | The Home count links to the existing list. Preserve Check Now, Stop, daily checks, account access, package review, reminders and recovery. |
| Controls & AirPlay | Help & About | `help` | `help` | Use current bindings. Offer display help on Windows and Linux and AirPlay guidance on Mac. |
| TeleOS Developer Log | Help & About | `teleOSLog` | `consoleLog` | Show the running version and build, credits and offline history. Identify Mac history separately on Universal. |

Both Help & About and the system information panel show the current copyright year and a fixed link to www.teleos.games. The link opens in the default browser only from a keyboard or mouse in a normal window. Keep license notices intact.

The rail order is Sound, Display, Controllers, Keyboard & Mouse, Accessibility, Save Data, Shops, Updates, System and Help & About. System reports the local edition, platform and runtime. Keep Controllers, Gallery, Play Stats, Discover, Settings, the desktop display switch and All Games on Home.

**Settings → Save Data** is enabled in the saves milestone. It contains All Saves, Import Saves, Export Selected, Back Up All Saves, Save History, Storage Management, Gallery and Saves for Uninstalled Games. **Game Details → Save Data** opens the same browser filtered to one title. Back returns to its caller. All information is available with a controller. Transfers, changes and deletion require a keyboard or mouse in a normal window with a fresh confirmation. Follow the [transfer guide](save-data.md) and [compatibility checks](save-checks.md).

**Settings → Controllers** shows Manage controllers, Menu haptics, Restore lights on connect, Controller Types, Import Controller and Bluetooth Settings in that order. Restore lights on connect stays on by default and uses the existing `restoreLights` key on Mac and `lights` on Universal. Controller Types keeps its own import shortcut. Back returns to the row that opened the list, including after an import.

**Home → Controllers** and **Manage controllers** open the same panel for player assignments, button tests and connections. Keep individual player light controls and the Bluetooth shortcuts inside connection details. Use a keyboard or mouse in a normal window to import profiles or open Bluetooth Settings from Settings.

## Input and return paths

- Opening the gear selects its rail. Opening by shortcut preserves the invoking selection. The last category belongs to this session only. A fresh launch starts on Sound. Choosing the update count or the app Help command takes precedence over the remembered category.
- Up and Down move within the active pane. Previewing a page never changes a value. A, Return, Space or Right enters. B or Escape returns one level, from a nested screen to its row, from a page to the rail and from the rail to its caller. Left returns from a page unless an adjustable control owns it. L/R and the bracket keys change categories outside nested controls. Local paging, editing, confirmation, text entry and shortcut recording take precedence.
- Pointer selection and activation use the same actions. Keep the selected category and focused row distinct. Moving between devices must not activate a replacement row. Reset held navigation on transitions. When a row disappears or becomes unavailable, prefer the nearest available row.
- Keep both panes independently scrollable. On return, restore each position and reveal the selection if the window shrank. Opening a nested page, including the controller manager, preserves its parent and Home selection. A directly opened controller manager still returns to Home.
- Default bindings are Command-H for Home, Shift-Command-H for Hide, Command-K for Controllers, Command-B for Discover, Command-Comma for Settings and Control-Command-F for full screen. Windows and Linux use Ctrl as the primary modifier and F11 for display mode. Preserve Command-Return or Ctrl-Enter, Home, Capture and Shift-Command-S or Ctrl-Shift-S. Keep existing editing conflicts, Delete to clear, Escape to cancel, individual restore and Restore All Defaults.
- Home leaves Settings on the shelf with a suspended game still suspended. Capture respects existing restrictions. Keep the contextual game log separate from the console's offline log. Do not run an update, approve access or start a download on focus.

## TeleOS Developer Log

In 3.0.3, open **Help & About → TeleOS Developer Log** for a dedicated page. It starts on the current release. Select an older version with the arrows or controller. Use the shoulder buttons to move through several releases, then **Done** or Back to return to the same row.

Show short bullets, a date where known and an optional short explanation. Keep the host’s version and build visible. Universal identifies earlier Mac notes separately. Read the text from the application itself. A cartridge’s own log continues to use the game’s page. Neither page needs a network request, an update check or a permission change.

A verified [Boot session](https://github.com/someone-in-texas/TeleOS-Boot) adds **System → System settings**. Desktop editions retain their own settings and full-screen defaults. Boot runs the same shop and save logic as Universal.

## Host boundaries

Keep Bluetooth discovery, file selection, clipboard, account and installation controls subject to their existing desktop restrictions. A controller cannot change the current window mode. Preserve the existing windowed-only review paths and the separate controller consent rules for trusted shops. Never infer consent from a highlighted control. A suspended game blocks installation.

### Desktop update checks in 3.0.4

On both desktops, **Settings → Updates → Review updates** separates the console from games and controllers. Respect previous choices, including an explicit opt-out. Checking never installs software.

- **TeleOS checks** start on for eligible new installations and upgrades with no earlier choice. [Mac](https://github.com/someone-in-texas/TeleOS-for-Mac/blob/main/docs/UPDATES.md) checks its linked official branch. [Universal](https://github.com/someone-in-texas/TeleOS-Universal/blob/main/docs/console-updates.md) verifies the latest published GitHub release on a clean official Windows or Linux checkout. Its Home notice and **System → TeleOS updates** lead to release notes and [manual update instructions](../UPDATE.md).
- **Game and controller checks** start off. **Yes** enables checks for approved sources. **Not now** defers the question until a later upgrade. **No** leaves checks off and stops invitations. The setting remains available. Preserve separate approvals for controllers, shop sources and installations.
- **Mac** reads a previous combined `checkGitHub` choice as the fallback for each new switch. Keep shop checks separate and `useGitHubCLI` off by default. Preserve library-scoped records, shop trust, controller permissions, reminders and the last shop.
- **Universal** preserves per-library `updates` records, approved sources, session-only CLI approval, `discover`, `mutedShops`, Gallery membership and the Mac edition choice. The normal desktop launcher prepares its [channel helper](https://github.com/someone-in-texas/TeleOS-Universal/blob/main/docs/updates.md#normal-desktop-setup). Boot keeps its own helper and [image policy](../release/boot-images.md).

Compare clean setup, explicit old choices, all three invitation responses, a later upgrade, a manual check with automatic checks off, an untrusted copy and offline recovery. A notice must leave gameplay and open reviews undisturbed.

## Review procedure

Use a disposable library, preferences and browser store. Keep the [original Settings trace](../tests/fixtures/settings-v1.json) for the independent redesign and run the [saves-enabled trace](../tests/fixtures/settings-saves-v1.json) with both current hosts. These cases use logical inputs, a zero-based row and the visible category IDs. Check the same examples with physical devices before claiming hardware support.

| ID | Exercise | Verify |
| --- | --- | --- |
| P01 | Open the gear, remapped shortcut, update badge and Help. Seed custom preferences first. | All eleven actions remain reachable. Preview leaves stored values untouched. Check the added Save Data page only in the saves-enabled build. |
| P02 | Use the keyboard, pointer, simulated pad and then a real pad. Hold a direction, unplug, reconnect, visit each child, cancel recording and return with Back. | No input carries into a new page. Parent category, row, scroll and invoking screen survive. Home and Capture still follow the active context. |
| P03 | Exercise 850 × 480 content, a TV, long labels, both motion settings, zoom, window transitions and a suspended game. | Check both scroll areas, contrast, focus, accessible names and values, hints and disabled explanations. Check device restrictions again after the transition. |
| P04 | Relaunch with the same disposable preferences, then read those preferences with the previous build. | Values and bindings survive. Navigation memory resets. The old list works without conversion. |

For an isolated rollback check, open the same synthetic settings in the earlier development build. Follow the [managed progress rollback procedure](save-data.md#older-games-and-rollback) before changing host versions. Keep approval, version changes and the parity dashboard separate from this exercise.

The shared fixture has SHA-256 `41af3fa04b74bc88a710ff5b10e38b711fb895079e5207bd9a9be3c1364196ba`. Hosts keep a byte-identical test copy so a clean checkout can run offline. Change the fixture revision deliberately and repeat both host runs if a navigation rule changes. The fixture is independent of the resource bundle lock and the Mac parity pin.
