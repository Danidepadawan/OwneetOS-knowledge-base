---
type: step
description: "The gaming programs as optional apps: Steam (its package in the ISO, the 32-bit drivers always installed), later Epic and GOG (Wave 2), installed and removed like the web apps of 5.0.0."
phase: "[[phase-5-streaming-apps-and-media]]"
step: "5.0.1"
status: done
legacy: "ROADMAP.md 5.0"
tags: [step, phase-5]
---
# 5.0.1 Optional gaming apps *(owner, 2026-10-14)*

Up: [[phase-5-streaming-apps-and-media]] · Status: **done**

The second half of step 5.0 (split on 2026-10-14; the first half is
[[step-5.0.0-optional-web-apps]]). Decision: [[optional-apps]].

- **Deliverables:** the real programs join the catalogue of 5.0.0: Steam (its 32-bit drivers staying always installed, owner
  2026-11-29),
  later Epic / GOG ([[wave-2]]); one emulation program, carried by the ISO and installed when chosen (owner, 2026-11-27,
  [[users-own-emulators]]). Removing Steam asks whether to keep
  the downloaded games. Where the programs come from (inside the ISO as in 5.0.0, or downloaded
  when chosen) is decided at this step; until then Steam stays in the ISO
  ([[distribution-and-updates]]). In the live system, the RAM rule of [[steam-integration]].
- **Demo first** ([[demo-before-code]]).
- **Started for the emulation program alone (owner, 2026-11-27):** before the next test, which covers it with step
  [[step-4.9-the-users-own-emulators|4.9]], still in progress (the owner's request to move on before 4.9 is approved). Steam's
  part comes later: it changes what the ISO installs and its 32-bit drivers, the riskiest part.
- **Built (2026-11-27): owneetd 0.29.0, owneet-base 0.0.91, owneet-frontend 0.46.0.** A catalogue app may be a program (kind
  `program`): shown, installed and removed as a web app, opening a program of the system; no Google's terms, only its space in
  the install window, and its removal keeps the games and saves (a new text, five languages: to approve). The app "Emulation"
  (letter E), 350 MiB installed; its packages, the bundle's list for the ISO and the update stick, in `iso/bundled.txt` (about
  110 MiB more in the ISO). `owneet-emulation-run` starts it with the console's settings (`emulation.cfg`): full screen, the
  controllers through SDL (its own profile binds no Guide), its input commands on, no button combinations. Guide over it as
  over Steam ([[guide-button]]): a short press makes owneetd write its "open the menu" command into a pipe it reads as its
  input; held, the console. Go tests for both; the 25 interface tests pass. Tried in the builder VM, without a screen: it
  starts from the console's script and keeps the console's settings (Guide unbound); there it stops at once with or without the
  command pipe, so the menu on Guide is still to be seen on the test PC. `CREDITS.md` credits it.
- **Tested (owner, 2026-11-27):** the app is shown, installed, opened full screen with the controller; games load from the disks
  and are heard; Guide short opens its menu, held goes to the console with its sound silenced and back; quitting it goes back to
  the console; removed and installed again. The removal's text approved. Steam and YouTube work as before.
- **The emulation program's system files (owner, 2026-11-27, [[open-items]] 37):** a folder "Other" on every disk ([[disks]]),
  copied from a USB disk by the console (approved demo 5.0.1a); the program reads its system files from the console disk's one.
  Built 2026-11-28 (owneetd 0.29.2, owneet-frontend 0.47.0); tested without system files (owner: they are never used for tests).
- **The folder "Other" tested (owner, 2026-11-29):** a file in the console disk's "Altro", copied from the stick, is found by the
  emulation program as a system file ([[open-items]] 37, closed).
- **Steam's part, started (owner, 2026-11-29):** the owner's choices: Steam's package inside the ISO (the bundled repository, as
  Brave's), installed without internet; the 32-bit drivers stay always installed (they serve the Windows games from disks and
  the 32-bit Linux games too, not only Steam, so the deliverable "with its 32-bit drivers" changes); a new console has no
  Steam, a console with Steam keeps it ([[optional-apps]], [[steam-integration]]). Next: the demo (install, removal with the
  choice on the downloaded games).
- **Demo for approval (2026-11-29):** `design/demos/5.0.1b-steam-optional.html` (on 5.7d): Steam's tile starts missing; "Install
  Steam?" with its space (about 2.5 GB, downloaded by Steam at its first start) and "Internet needed", then its progress on the
  tile; Menu: Open, Remove (while it runs: Open, Close); "Remove Steam?": keep the games (games and saves stay on the disks),
  remove the games too (a last question with their number and space; the saves not in Steam's cloud go too), Cancel selected;
  while Steam is not installed its games leave the console's lists. Its games' names are invented.
- **Approved (owner, 2026-11-29)**, with one change asked before the code: "keep the games" keeps the sign-in too (Steam's
  settings, which hold its library folders and each game's Proton, stay). **Built (2026-11-29): owneetd 0.31.0, owneet-base
  0.0.96, owneet-frontend 0.49.0.** The catalogue's app "steam" (kind `store`) with its engine, the `steam` package, in the
  bundled repository (`iso/bundled.txt`); owneet-base no longer installs it; installed when its package is there (a console that
  had Steam keeps it); removed only when Steam is closed; then its folder is cleaned (`apps.RemoveSteamFiles`: only the program
  files, or everything with the games of every library connected); `GET /v1/steam` gives the games' space. The interface: Steam's
  tile shows the catalogue's state (missing, installing), every way to Steam asks to install it first, the install and removal
  windows, Steam's games hidden while it is not installed. `CREDITS.md` credits Steam (it was missing). Go tests (catalogue,
  API, the cleaning), preview `steam-optional.txt` (the Library without Steam's games, then with them).
- **Tested (owner, 2026-11-29):** after the update Steam stays as before; its options (Open, Remove; Open, Close while it runs);
  removed keeping the games, its tile missing and its games gone; "Add games" asks to install it; installed again, its games
  back. Two faults found and fixed: Steam did not open after its reinstallation ([[open-items]] 47, owneetd 0.31.1) and the
  sign-in was lost ([[open-items]] 48, owneetd 0.31.2: "keep the games" leaves Steam's whole folder). Retested: all pass.
- **Step 5.0.1 done (owner, 2026-11-29):** the emulation program and Steam as optional apps; Epic and GOG in [[wave-2]].
