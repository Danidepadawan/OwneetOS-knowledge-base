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
| 43 | Videos and music copied from a USB stick, as games and "Other" | Works in the owner's test (tests 20-21, 2026-11-29); test 15 (a game copied from a stick) found item 46 |
| 44 | Settings → Advanced: remove a disk safely, confirmed by a notice | Built: owneet-base 0.0.95, owneetd 0.30.0, owneet-frontend 0.48.6; works in the owner's test (list, notice, "No disk to remove", 2026-11-29); put off: the disk in use (test 23); the owner's answer on its toast, not in the demo |
| 46 | After "Remove a disk safely" the library keeps showing the removed disk's games | Fixed: owneet-frontend 0.48.7 (seen in the preview); update stick ready: to test |
| 45 | Closing an open app from the Apps section too | Demo 5.7d approved (2026-11-29); built: owneet-frontend 0.48.8 (seen in the preview); update stick ready: to test |
| — | YouTube with the controller with Steam open behind (test 16, a check that nothing broke) | Put off by the owner (2026-11-29) |

### Waits for the owner's decision

| # | What | Where it stands |
|---|---|---|

### To build or prepare (assistant)

| # | What | Where it stands |
|---|---|---|

### Others

| # | What | Where it stands |
|---|---|---|

### Roadmap steps left before the first release

| Step | What | Status |
|---|---|---|
| [[step-5.0.1-optional-gaming-apps\|5.0.1]] | Gaming programs as optional apps: the emulation program built and tested (2026-11-27); Steam's part later | in-progress |
| [[step-7.3-user-guide\|7.3]] | User guide | in-progress |
| [[step-7.4-hardware-testing-and-v0.1.0\|7.4]] | Hardware testing and v0.1.0 | todo |
| [[step-7.5-legal-review-before-the-public-launch\|7.5]] | Legal review before the public launch | in-progress |
| [[step-7.8k-website-more-languages\|7.8k]] | Website in German, French and Spanish | in-progress |
| [[step-7.8l-website-download-link\|7.8l]] | Website download link (at the release) | todo |
| [[step-7.9-console-more-languages\|7.9]] | Console in German, French and Spanish | in-progress |
| [[step-7.10-donations-choice\|7.10]] | The choice on donations | needs-decision |
| [[step-7.11-sourceforge-project\|7.11]] | SourceForge project | todo |

The steps' status is kept in their own notes; this table follows them. What moved to the next wave is in [[wave-2]],
never here.

## The owner's reports, in detail



43. **Videos and music copied from a USB stick** (owner, 2026-11-28; demo 6.6f approved the same day). **Built: owneetd 0.30.0,
   owneet-frontend 0.48.6** (2026-11-29): owneetd copies a disk's videos and music folders as its "Other" (the "kept folders":
   staging copy, check, files merged into the destination's folder of the same kind, a new one named in the console's
   language); the interface lists them in the USB disk's window and in "What to copy?", one question for the same names of all
   the folders, the Videos and Music pages read again after the copy. Go and C++ tests; preview `media-folders-copy.txt`.

44. **Removing a disk safely** (owner, 2026-11-28; demo 6.12 approved the same day). **Built: owneet-base 0.0.95, owneetd
   0.30.0, owneet-frontend 0.48.6** (2026-11-29): Settings → Advanced → "Remove a disk safely"; owneetd starts the root unit
   `owneet-eject@<kernel name>.service` (polkit: the console user, start only), which unmounts the USB disk without force
   (`owneet-mount eject`) and waits for its end; the notice "You can unplug …"; no "disk unplugged" notice for it. Not in the
   demo, said to the owner: when something else still uses the disk (e.g. a video playing from it) it stays mounted and a
   toast says "… cannot be removed now: something is still using it". Go tests; preview `remove-disk.txt`.
   **Owner's test** (2026-11-29): the row, the list (DATA only, not the internal disks), the notice, the disk back when plugged in
   again, "No disk to remove" without a stick: work. Put off: a disk in use (a video playing from it). The toast: asked, no
   answer yet.

46. **The library keeps a removed disk's games** (owner, 2026-11-29, during test 15): "once the disk is removed safely, the list of
   games does not update: the ones on the external disk still seem to be there".
   **Cause** (log of 2026-11-29 11:03): the disk was unmounted, but the interface did not read the games again: to leave out
   the "disk unplugged" notice for a removed disk (item 44), the disk was left out of the disks gone, and with it the reading.
   **Fixed: owneet-frontend 0.48.7:** a removed disk counts as gone (its games read again, a window about one of them closed),
   only its notice is left out. Preview `remove-disk.txt`: the library without the removed disks' games, only the two notices
   "You can unplug". The disk listings of that test: no files left behind (no staging folder).

45. **Closing an app from the Apps section** (owner, 2026-11-29): "add the possibility to close the app from the apps page too"
   (today an open app is closed from the home screen). Recorded only: the owner said not to start it now. **Then (owner,
   2026-11-29): build it now.** It changes an approved screen: **demo 5.7d** (`design/demos/5.7d-apps-close-app.html`): Menu
   on the open app's tile offers Resume (selected), Close, Remove; Close asks first as the home's Close, the selection then on
   its tile. **The owner (2026-11-29):** "OK, but add the option (with the Options prompt) in the Apps section too"; asked
   where: **both**: every open app (web apps, the emulation program, Steam, Videos / Music while the player plays) shows
   Options on its tile, and the home's card of the open app too. **Demo 5.7d redone:** Menu offers Resume, Close and, for a
   web app, Remove. To approve; Menu on the home's card is a new binding, written in [[controller-input-map]] before the code.
   **Approved (owner, 2026-11-29). Built: owneet-frontend 0.48.8:** Menu on the open app's tile (Apps section and home) and on
   the home's card: Resume (only where Resume exists, the gamescope session), Close (the player at once, a web app or the
   emulation program with its question, as the card's Close), Remove for a catalogue app (while it is open: "… is open: close it
   first"); Steam's tile while Steam runs: Open, Close (Steam may run hidden, so "Open", the label of its A, rather than the
   demo's "Resume"). Written first in [[controller-input-map]]. Preview `open-app-options.txt`.

## Decided, not built yet

Nothing at the moment.
