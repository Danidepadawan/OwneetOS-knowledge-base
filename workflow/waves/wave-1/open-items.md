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
| 60 | YouTube's "Get started" page cannot be passed with the controller | built (`owneetd` 0.31.6, `owneet-base` 0.0.99): the controller from owneetd, checked in the test VM; waits for the owner's test on the NiPoGi |
| 62 | The pointer cannot be turned off in a web app: the home's card offers "Resume with the pointer" again | built (`owneet-frontend` 0.49.4), checked in the preview; waits for the owner's test |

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

60. **YouTube's "Get started" page cannot be passed with the controller** (owner, 2026-12-06, NiPoGi, live): after the
   first opening, YouTube's page "Watch the latest videos, just for you" with its "Get started" button: A did not press
   it. With the pointer (Guide, the tile's options) the owner got past it and played a video; he did not find how to
   turn the pointer off (it went off when YouTube closed). To look at in [[step-7.4c-fixes]].
   **Looked at (2026-12-06, test VM, not reproduced):** the same page shows in the VM; A on the virtual controller
   passes it (to "Sign in with your phone / Watch as guest"), and over Brave's debugging protocol the button has the
   focus and Enter, the key A sends, opens the next page. On the NiPoGi the presses did not reach YouTube at all:
   Brave held the Pro Controller (`/dev/hidraw2`), but B would have asked "Close YouTube?" (Escape changes nothing
   on that page) and the journal has no such question. Possible causes, to tell apart on the NiPoGi: the page without
   the input focus in gamescope, or the Pro Controller (Bluetooth, Nintendo) not read by Brave. Nothing built.
   **Seen again (owner, 2026-12-06, NiPoGi, live, the rebuilt test ISO of 2026-12-06):** "YouTube did not read the
   controller's input". No logs of that start: the test log wrote nothing on the OwneetOS stick (see 7.4b). To check
   again on the NiPoGi with the test log of `owneet-tester` 0.0.6.
   **Seen a third time, with logs (owner, 2026-12-06, NiPoGi, live, the test ISO of 2026-12-06 17:12;
   `out/test-logs/nipogi-20261206-194541`):** D-pad, A and B do nothing on the page; with the pointer a video played.
   **Cause:** the extension's line for the test log ("the page's controllers") says `visible=true focus=true` and
   `pads=[]` for the whole time YouTube was open: the page had the focus, but Brave gave it no controller at all. Brave
   held the controller's HID device (`/dev/hidraw2 "Pro Controller": brave` in the report): Chromium reads Nintendo
   controllers with a driver of its own over HID, not through the kernel's input devices, and with the kernel's
   `hid-nintendo` driver on the same controller over Bluetooth it gave the page nothing. The controller works
   everywhere else (owneetd, the interface, the pointer: they read the kernel's input device). Not seen before:
   the web apps were tested with Xbox-style controllers (FrankenPC) and the test VM's virtual one. How to fix it is
   the owner's choice (2026-12-06). **Chosen (owner, 2026-12-07):** the extension takes the controller's buttons from
   owneetd, which already reads every controller (Guide, the pointer), instead of Brave's Gamepad API; owneetd only
   reads, never grabs ([[architecture-stack]]). Set aside: a virtual Xbox controller for the controllers Brave cannot
   read, and making Brave read it.
   **Built (2026-12-07):** `owneetd` 0.31.6 (`daemon/internal/webpad`: while a web app is on screen and the pointer
   is off, the controllers' state in the standard layout, `webapp.pad`; `owneet-bridge` passes it on) and
   `owneet-base` 0.0.99 (the extension reads it instead of the Gamepad API, and starts from a controller with nothing
   pressed so that the first press counts; `pad.js` removed) ([[brave-gives-the-page-no-nintendo-controller]]). Go
   tests. Test VM (live, cage, the virtual controller): YouTube's "Get started" passed with the first A, the D-pad
   moved, B asked "Close YouTube?"; the journal says `pad=owneetd flow=live`. Waits for the owner's test on the NiPoGi
   with the Pro Controller.
62. **The pointer cannot be turned off in a web app** (owner, 2026-12-06, NiPoGi, live, YouTube): the pointer turned on
   from the home's card ("Resume with the pointer") could not be turned off; it went off only when YouTube closed. The
   journal: "pointer on" at 19:54:43, "back to the app" again at 19:54:55, never "pointer off" by the user.
   **Cause:** the home's card shows "Turn the pointer off" only when the pointer belongs to the running **game**
   (`pointerOn` in `theme.qml` compares with `runningGame`); for a web app it always offers "Resume with the pointer",
   which resumes with the pointer still on. Fix for [[step-7.4c-fixes]]: compare with the app the card shows (game,
   web app, player or Steam).
   **Built (2026-12-07):** `owneet-frontend` 0.49.4: the card compares with the app it shows. Preview
   `tools/preview-steps/web-app-pointer.txt`: with the pointer on, YouTube's card shows "Pointer on" and "Turn the
   pointer off". Waits for the owner's test.
## Decided, not built yet

Nothing at the moment.
