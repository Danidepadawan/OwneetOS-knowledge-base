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
| 52 | Steam's tile shows no green dot while Steam is open | fix built (`owneet-frontend` 0.49.2, 2026-12-04): Steam open shown as a web app; on the OWNEETLOG stick, to check on FrankenPC with its GTX |
| 53 | The same emulator in two console folders is unpacked twice | way chosen (owner, 2026-12-04: one shared copy, [[users-own-emulators]]); built in `owneetd` 0.31.3, on the OWNEETLOG stick; to check on FrankenPC with its GTX |
| 55 | Remove the ported program's unpacked copy on FrankenPC, keeping the program on the disk | test switch built in `owneet-tester` 0.0.4, on the OWNEETLOG stick (2026-12-04); the owner writes the copy's code in `owneet-debug.txt` |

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
   **Chosen (owner, 2026-12-04):** one shared copy for every place of the same file, in `emulator-copies`; the settings
   are the console user's, not the copy's ([[users-own-emulators]]). Built in `owneetd` 0.31.3; closed once FrankenPC's
   report shows each emulator unpacked once.
55. **Remove the ported program's unpacked copy on FrankenPC** (owner, 2026-12-04, after the disks' listings of 7.4b
   tests 1 and 2): the copy (1.1 GB) left by the attempts of open item 51 goes; the program itself stays on the disk
   ("I try to leave it on the disk"). The console removes such a copy by itself only when the program is gone from
   its disk, so a test switch does it: `owneet.debug.remove_unpacked=CODE` in `owneet-debug.txt` (`owneet-tester`
   0.0.4, 2026-12-04; CODE is the end of the copy's folder name, `docs/tester-install.md`). It goes on the OWNEETLOG
   stick with FrankenPC's next update (the fixes of [[step-7.4c-fixes]]); closed once the report shows the copy gone.

## Decided, not built yet

Nothing at the moment.
