---
type: meta
description: "Everything left before the first release (v0.1.0): the owner's open reports, agreed work not built, put-off tests and the roadmap steps not done, at a glance and then in detail. Read it at the start of a session; update it in the same change as any report or fix."
tags: [wave, open-items]
---
# Wave 1 — open items

What separates OwneetOS from its first release: the owner's reports and agreed work that are not
done yet, so that none is lost (owner, 2026-11-09: "do not lose track of the others"), and the
roadmap steps left. **Every report of the owner goes here at once**, in the same change that
records it in its step note; an item leaves this list only when the owner has confirmed it (or
dropped it): it then moves, with its whole history and its number, to [[closed-items]] (owner,
2026-11-13). The table at the top is kept in step with the details below. Order of work: the
owner's.

## At a glance

### Waits for the owner: a test, a look or an approval

| # | What | Where it stands |
|---|---|---|

### Waits for the owner's decision

| # | What | Where it stands |
|---|---|---|

### To build or prepare (assistant)

| # | What | Where it stands |
|---|---|---|
| 52 | Steam's tile shows no green dot while Steam is open | cause found (the home is not told Steam is open); fix in 7.4c |
| 53 | The same emulator in two console folders is unpacked twice | cause known (one copy per file's place); a way to propose to the owner in 7.4c |
| 54 | The start-up animation shows the slogan but not the logo (FrankenPC on Intel) | seen only with the screen plugged in after power-on; fix brought forward from 7.4c (owner), checked on Intel before the GTX goes back |
| 55 | Remove the ported program's unpacked copy on FrankenPC, keeping the program on the disk | test switch built in `owneet-tester` 0.0.4; goes on the stick with FrankenPC's next update |

### Others

| # | What | Where it stands |
|---|---|---|

### Roadmap steps left before the first release

| Step | What | Status |
|---|---|---|
| [[step-7.4-hardware-testing-and-v0.1.0\|7.4]] | Hardware testing and v0.1.0 (now 7.4b, hardware tests and measurements) | in-progress |
| [[step-7.5-legal-review-before-the-public-launch\|7.5]] | Legal review before the public launch | in-progress |
| [[step-7.8l-website-download-link\|7.8l]] | Website download link (at the release) | todo |
| [[step-7.10-donations-choice\|7.10]] | The choice on donations | needs-decision |
| [[step-7.11-sourceforge-project\|7.11]] | SourceForge project | todo |

The steps' status is kept in their own notes; this table follows them. What moved to the next wave is in [[wave-2]],
never here.

## The owner's reports, in detail

52. **Steam's tile shows no green dot while Steam is open** (owner, 2026-12-04, FrankenPC with its GTX, 7.4b test 1,
   [[step-7.4b-hardware-tests-and-measurements]]): every step of the test went as written except one: with Steam open
   (started from its tile, then Guide held to come back), its tile in the home's apps has no green dot; Steam itself
   works as expected (its tile's Menu offered Resume and Close, and Close closed it). **Cause (logs and code,
   2026-12-04):** owneetd saw Steam open ("app started id=steam", "app exited" when closed); the screenshot with Steam
   open shows the home's card still offering the last game's Play and A "Open" on Steam's tile: the home does not see
   Steam open at all. The home is told only of the open game, web app or player (`runningGame || runningWebApp ||
   runningPlayer`), and a tile's dot compares the open app's id with "web:" + the tile's id, never "steam". The approved
   demos (5.0.1b, 5.7d) show Steam open like a web app: its tile's green dot, the home's card with Resume and Close.
   A fault, not a change of the look: to fix in [[step-7.4c-fixes]] (the emulation program, opened the same way, to
   check too).
53. **The same emulator in two console folders is unpacked twice** (owner, 2026-12-04, from the disks' listings of 7.4b
   test 1, [[step-7.4b-hardware-tests-and-measurements]]: "record the doubles"): on FrankenPC two emulators, each put in
   the folders of two consoles, have two unpacked copies each in the console's own data (274 and 61 MiB more).
   **Cause:** `owneet-emulator-run` unpacks an AppImage into a folder named after the file's place, so the same file in
   two places gets two copies. One copy for both would save the room, but the emulator may keep its settings in that
   folder: a way that does not mix two consoles' settings is to be proposed to the owner in [[step-7.4c-fixes]].
54. **The start-up animation shows the slogan but not the logo** (owner, 2026-12-04, FrankenPC without its GTX, on the
   Intel HD 530, 7.4b test 2, [[step-7.4b-hardware-tests-and-measurements]]): at the start the slogan's three words
   appear as they should, the logo above them does not. The logo in the top bar shows (screenshots of the test).
   **What the logs say (2026-12-04):** no error from the interface; the animation ran to its end ("The start-up
   animation is over"); the screen was 1366 × 768 over HDMI. The logo of the animation is drawn by the interface
   (`Logo.qml`, a Canvas, fading in from transparent over 2 s); the slogan is plain text. Cause not found yet: to
   look at in [[step-7.4c-fixes]]. **The owner's answer (2026-12-04):** test 1 showed the logo, on the same screen
   (only the plug changed); at test 2's start the screen was plugged in after power-on, before the animation began;
   at a second start, with the screen plugged in from power-on, the logo showed. So the logo is lost when the screen
   arrives late (a TV turned on or plugged in late may do the same): to reproduce and fix in 7.4c.
   **Brought forward (owner, 2026-12-04: "bring forward the fix of item 54"):** fixed now, while 7.4b stays in
   progress, and checked on FrankenPC's Intel graphics before its GTX goes back for good ([[test-pcs]]); first a
   start with the screen's video cable plugged in 15 s after power-on, with the OWNEETLOG stick (test 2b).
55. **Remove the ported program's unpacked copy on FrankenPC** (owner, 2026-12-04, after the disks' listings of 7.4b
   tests 1 and 2): the copy (1.1 GB) left by the attempts of open item 51 goes; the program itself stays on the disk
   ("I try to leave it on the disk"). The console removes such a copy by itself only when the program is gone from
   its disk, so a test switch does it: `owneet.debug.remove_unpacked=CODE` in `owneet-debug.txt` (`owneet-tester`
   0.0.4, 2026-12-04; CODE is the end of the copy's folder name, `docs/tester-install.md`). It goes on the OWNEETLOG
   stick with FrankenPC's next update (the fixes of [[step-7.4c-fixes]]); closed once the report shows the copy gone.

## Decided, not built yet

Nothing at the moment.
