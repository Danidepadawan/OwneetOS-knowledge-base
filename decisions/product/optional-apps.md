---
type: decision
description: "Users install only the apps they want (step 5.0); the ISO becomes slim and apps are downloaded when chosen."
area: product
status: active
decided: 2026-10-13
updated: 2026-12-21
legacy: "PROJECT_RULES.md §13 (2026-10-13)"
tags: [decision, product, apps]
---
# Optional apps

- The user installs **only the apps they want**: at installation and later, where installed and
  missing apps are shown differently (the home screen's Apps grid from
  [[step-5.0.0-optional-web-apps]], the apps page from [[step-5.7-apps-page]]).
- Step 5.0 is split: **web apps** (Netflix, YouTube, Spotify) in [[step-5.0.0-optional-web-apps]],
  **gaming programs** (Steam, Epic, GOG) in [[step-5.0.1-optional-gaming-apps]].
- **Brave ships inside the ISO as package files** (a small offline pacman repository) and is
  installed from them only when the user picks a web app: no internet, no USB stick. This replaces
  "apps downloaded when chosen" for Brave; for the gaming programs it is decided at 5.0.1
  ([[distribution-and-updates]]).
- **The user never sees Brave**: it is the hidden engine of the web apps, installed with the
  first one and removed with the last one. Free web browsing is not in Wave 1 ([[wave-2]]).
- **Removing a web app deletes its data on the console** (its Brave profile, login included): the
  remove confirmation says the user will have to sign in again (2026-10-14).
- **A running web app is treated like a game** (Wave 1): it takes the home screen's hero (Resume,
  Close), stays open until the user closes it, and only one game or web app runs at a time.
  Background playback (Spotify, Tidal…) is [[wave-2]] (2026-10-14; confirmed for step 5.5 on
  2026-10-23).
- **YouTube opens its TV interface** (`youtube.com/tv`, made for a remote's D-pad), with a TV
  user agent that owneetd takes from the catalogue (2026-10-18, [[step-5.3-youtube]]; terms:
  [[legal-compliance]]).
- **One emulation program is an optional app again** (owner, 2026-11-27, [[users-own-emulators]]): already installed, or at most
  unpacked from the ISO as the browser is; it joins the apps. The user's own emulators stay beside it. Built as the app
  "Emulation" (2026-11-27, [[step-5.0.1-optional-gaming-apps]]): installed and removed as a web app, without Google's terms;
  its games and saves stay when it is removed.
- **Any web page can become an app (owner and Danidepadawan, 2026-12-21):** the web browser is generalised: a page the
  user saves becomes an app of the console (to the user an app that needs a connection; inside, a shortcut opened in
  kiosk mode). Netflix, YouTube and Spotify leave the first setup and the catalogue as apps of their own: a user who
  wants them goes to their address and saves it, and they keep the settings already made for them. Replaces "free web
  browsing is not in Wave 1" above. Planned as [[step-7.12-web-browser]], [[step-7.13-remove-web-app-shortcuts]] and
  [[step-7.14-websites-saved-as-apps]]; their design (mockup and demo first, [[demo-before-code]]) and what stays of
  the per-site settings (YouTube's TV interface) are still to be decided with the owner.
- **Steam is an optional app** (owner, 2026-11-29, [[step-5.0.1-optional-gaming-apps]]): its package travels inside the ISO
  as Brave's (the bundled repository) and is installed without internet when chosen; a new console has no Steam (its tile
  shown missing, A installs it); a console that has Steam keeps it. The 32-bit drivers are not part of it: they stay always
  installed ([[steam-integration]]).
- **Discord** waits for the chat modules ([[wave-2]], [[online-and-chat]]).
- In the live system, apps follow the same RAM rule as Steam, at least 12 GB
  ([[steam-integration]]).

## History

Entries of the [[decision-log]] that shaped this note.

| Date | Decision |
|---|---|
| 2026-10-13 | **Optional apps** (new step 5.0): the user installs only the apps they want (at installation and later, from the apps page, installed and missing ones shown differently); the ISO becomes slim when 5.0 arrives (apps downloaded when chosen; option b). |
| 2026-10-14 | Step 5.0 split into 5.0.0 (web apps: Netflix, YouTube, Spotify) and 5.0.1 (gaming programs: Steam, Epic, GOG and emulation). Brave ships inside the ISO as package files and is installed only when the user picks a web app; the user never sees Brave; installed and removed from the home screen's Apps grid; Discord waits for the chat modules; free web browsing in Wave 2; live system: the 12 GB rule as Steam. |
| 2026-10-14 | Step 5.1: removing a web app deletes its Brave profile (the confirmation says the user signs in again); a running web app is treated like a game (hero with Resume / Close, one game or web app at a time); background playback in Wave 2. |
| 2026-10-18 | Step 5.3: YouTube opens its TV interface with a TV user agent taken by owneetd from the catalogue (brand-neutral first). |
| 2026-10-23 | Background playback stays in Wave 2, confirmed when step 5.5 (Spotify) started: that step's deliverable "playback continues in the background" is dropped. |
| 2026-11-24 | Step 4.9 before 5.0.1 (owner). |
| 2026-11-25 | Emulation is not an optional app any more: no emulator is shipped ([[users-own-emulators]], owner). |
| 2026-11-27 | One emulation program is an optional app again, installed or unpacked from the ISO; the user's own emulators stay beside it (owner). |
| 2026-11-29 | Steam an optional app (owner, step 5.0.1): its package inside the ISO as Brave's, installed without internet when chosen (its 2.4 GB first download still by Steam at its first start); the 32-bit drivers stay always installed (Windows games from disks and 32-bit Linux games need them too); a new console has no Steam (its tile missing, A installs it), a console with Steam keeps it. |
| 2026-12-21 | Any web page can become an app: the browser generalised; Netflix, YouTube and Spotify leave the first setup (owner and Danidepadawan). Plan and design still to decide. |
