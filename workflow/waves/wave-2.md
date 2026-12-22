---
type: wave
description: "What comes after Wave 1, to be detailed into steps later."
status: todo
legacy: "ROADMAP.md Wave 2"
tags: [wave]
---
# Wave 2 — to be detailed into steps when Wave 1 is done

Scope agreed so far: [[wave-1-scope]] (later waves).

- **8. Overlay and quick menu:** gamescope overlay layer, quick menu over games, volume, battery, screenshots on View/Create.
- **9. Chat modules:** module interface, Discord web in the background, notifications in the overlay, mute and push-to-talk.
- **Web browser app (owner, 2026-10-14)** *(moved to Wave 1 on 2026-12-21: [[step-7.12-web-browser]], [[step-7.14-websites-saved-as-apps]])*: free web browsing with the controller (Brave, already
  behind the web apps of [[step-5.0.0-optional-web-apps]]), under a generic name and icon. **The
  extension's generic navigation for any web page is reworked entirely then** (owner,
  2026-10-20); until then it stays as 5.2 left it, and each supported web app has its own
  ([[extension-design]]).
- **Web apps in the background (owner, 2026-10-14):** music web apps (Spotify, Tidal…) keep
  playing while the user does something else; in Wave 1 a web app is closed by the user like a
  game ([[step-5.1-brave-in-the-os]]).
- **10a. Stable live boot (owner, 2026-10-19)** *(moved to Wave 1 on 2026-12-21: [[step-7.15-stable-live-boot]])*: OwneetOS fully usable when booted from the USB
  stick, without installing it: the user chooses the disks where games are saved; the game
  library is cached (in the owner's words: "tiles shadowing, download from library etc."); the
  boot is faster; RAM is saved wherever possible. Details agreed when the step is planned; it
  revisits what the live system does today: Steam and the web apps only with 12 GB of RAM
  ([[steam-integration]], [[optional-apps]]), a writable space in RAM of up to 75 %
  (`cow_spacesize=75%`, [[step-4.2-steam-integration]]), no copy of the image to RAM
  (`copytoram=n`, [[boot-experience]]), the slow boot from a USB stick
  ([[step-1.5-hardware-support-set]]). The user's disks: [[disks]], guard [[user-data]].
- **10b. Dual boot (optional, not required):** "Install alongside Windows", BitLocker detection and guidance, RTC handling, default OS, "Restart into Windows".
- **10c. Xbox wireless dongle (owner, 2026-11-03):** [[step-1.7-xbox-wireless-dongle-xone]], moved
  here from Wave 1: the xone driver and the download of Microsoft's firmware with consent, already
  built and parked in `packages/wave-2/`; it comes back once it can be tested with a real dongle.
- **10d. Steam's endless loading after B (owner, 2026-11-05):** closed for Wave 1, looked at again here:
  B on Steam's home leaves it loading for ever, and the console could come back by itself if it knew
  the page Steam is on ([[steam-loading-for-ever-after-b]], guard [[legal]]).
- **11. More stores:** their Windows games use Wave 1's Proton (4.5). **GOG's launcher integrated through GOG
  Galaxy, GOG's official client (owner, 2026-12-22; Jira `SCRUM-18`):** the option with no legal problem
  ([[legal]]: official clients only, no undocumented store APIs). Galaxy (Windows only) runs through the console's
  compatibility layer; the user's system downloads it from GOG (never redistributed) and the user accepts GOG's
  terms in it. gogdl and lgogdownloader are not used (they use GOG's undocumented API). **Epic: still to decide**
  within the same guard (legendary uses Epic's undocumented API; Epic's official launcher is the alternative).
- **12. Console features:** user profiles, parental controls, play-time statistics, quick suspend and resume.
- **13. Custom accent colour** with automatic contrast checking.
- **14. Other screens (optional choice):** Settings → Display "Other screens: show the OwneetOS
  logo / turn off" (decided 2026-10-10: Wave 1 turns them off).
- **15. Brightness (owner, 2026-11-12):** the Wave 1 slider is removed (it did nothing on the FrankenPC);
  brightness is looked at again here, with picture dimming below.
- **15b. Picture dimming (proposal, not confirmed, owner 2026-10-10):** for screens without a real
  brightness control (no backlight, no DDC/CI), an optional "Dim the picture" setting done by
  gamescope's colour pipeline: darker pixels, same backlight (no energy saved, lower contrast);
  it would apply to games too. Needs a demo and the owner's approval.
- **16. Anything made console-ready by itself (owner, 2026-10-16):** the console takes any
  package, installer or game it does not know yet and makes it "OwneetOS-friendly" on its own,
  with no technical step for the user (Wave 1 covers only the known forms: games ready to run,
  Windows games through Proton, the known installers of [[step-4.6-installers]]). Games made for
  a mouse and keyboard stay as their developers made them ([[games-on-disk]]). To be detailed
  into steps after the first release.
- **17. The player's own compatibility layers (owner, 2026-10-18):** the console cannot ship
  every compatibility layer (new ones keep appearing), so a player can import their own from a
  USB stick: a Proton-shaped tool (a folder or archive with `proton`, `compatibilitytool.vdf` and
  `toolmanifest.vdf`, e.g. GE-Proton, Proton-CachyOS, Luxtorpeda) copied to the console's disk in
  Steam's `compatibilitytools.d` (Steam already registers the console's GE-Proton from there:
  FrankenPC, 2026-10-18), then chosen per game ("Automatic" always there to go back) for Steam
  games (Steam's per-game tool, as in [[step-4.5-windows-games-proton]]) and for Windows games on
  disks (`owneet-windows-run`). Managed in Settings (list, remove). Feasibility seen on
  2026-10-18: about the size of step 4.3, in two parts (importing and Steam games first, games
  on disks next). To decide first: where technical names may be shown (the guard
  [[product-invariants]]: the player's own tool needs its name; e.g. an "Advanced" area), the
  warning at import (third-party code, only from trusted sources; [[supply-chain-security]],
  sandboxing in [[backlog]]), and tools whose runtime needs the internet the first time.
  Needs a demo. Related to item 16.
- **18. Installing on an external disk (owner, 2026-10-25):** the Wave 1 installer offers internal
  disks only (never the USB stick it starts from, never other USB disks); installing OwneetOS on an
  external disk (e.g. a USB SSD) comes here.
- **19. Changing the console's name (owner, 2026-10-25, only if needed):** Wave 1 makes the name
  editable ([[step-6.3-installer-backend]]); if that turns into a problem during development, the
  way to change it moves here.
- **20. Local pictures (owner, 2026-11-04):** looking at one's own pictures from a disk or a USB stick,
  next to the local videos and music of [[step-5.6-local-videos-and-music]]. Details and demo when it is
  planned.
- **21. The file manager grows (owner, 2026-11-13)** *(moved to Wave 1 on 2026-12-22, with an antivirus: [[step-7.16-file-manager-completed]])*: Wave 1 has a very simplified file manager in Settings →
  Advanced (going through folders, deleting: [[open-items]] 3t); Wave 2 adds downloading from the browser, moving
  the downloaded files, extracting zip archives and renaming folders.
- ~~**11b. Emulation**~~ **Moved to Wave 1 (owner, 2026-11-21) and changed (2026-11-25): [[step-4.9-the-users-own-emulators]].**
- **22. Waking the console with the controller (owner, 2026-11-13):** [[step-6.10-waking-the-console-with-the-controller]],
  moved from Wave 1: only Guide wakes it, a setting off by default; the Wave 1 tests found that it depends on the
  Bluetooth adapter (the FrankenPC's woke the PC the instant it slept whenever allowed to).
- **24. Streaming games from another PC (owner, 2026-12-22; Jira `SCRUM-17`):** Moonlight on the console, to play games that run on
  a more powerful PC (with Sunshine or another compatible host on that PC). Details and demo when it is planned;
  Moonlight is credited in `CREDITS.md` when it is added ([[legal]]).
- **25. Turning the console on from fully off with a smart plug (owner, 2026-12-22; Jira `SCRUM-19`):** a certified ESP32 smart plug
  hears the controller's Bluetooth LE signal and powers the PC ([[power-on-with-a-smart-plug]]). OwneetOS provides as
  much as it can so that the feature is plug and play, never against a product's terms of use or the law
  ([[legal]]). Companion of item 22 (waking from sleep).
- **26. Remapping the buttons (owner, 2026-12-22; Jira `SCRUM-20`):** every button remappable, where allowed, as Batocera does
  (referred to only as an example). Within the guards: Guide stays the system's own ([[guide-button]]), and a button
  never gets two meanings on the same screen ([[product-invariants]]). Until then Nintendo controllers work by
  position everywhere ([[controllers-and-pairing]]).
- **23. Native ports of console games (owner, 2026-12-04):** a program that runs one console game natively (an
  AppImage beside the player's own copy of that game), put in the emulation folder like an emulator, is not a part
  of Wave 1 ("I do not want to go back to the testing phase"). What Wave 1's tests found (open item 51, closed):
  in the games folder such a pair is not listed (it is not a PC game); in the emulation folder it is listed and
  started, and the owner's one crashed 2-3 s after starting on FrankenPC (NVIDIA), inside its own GTK4 settings
  window, before any game. Hypotheses to check here: GTK4 drawing through the NVIDIA driver inside the program's own
  libraries, or a desktop service its window expects; the two testers' switches proposed then (the program's
  Python stack at the crash; GTK drawn without the GPU) are the first step. No name is written (local guard on
  games).
