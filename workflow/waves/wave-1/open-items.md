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
| 60 | YouTube's "Get started" page cannot be passed with the controller | not reproduced in the test VM (A passes it); seen again on the NiPoGi (2026-12-06), no logs of that start: a check on the NiPoGi with the test log (`owneet-tester` 0.0.6) |
| 61 | Steam's first opening downloads in the background with nothing on screen to say so | built (`owneetd` 0.31.5): "Preparing Steam" stays until Steam is ready; waits for the owner's test on the NiPoGi |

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
61. **Steam's first opening downloads in the background with nothing on screen to say so** (owner, 2026-12-06, NiPoGi,
   live, the rebuilt test ISO of 2026-12-06, 7.4b, [[step-7.4b-hardware-tests-and-measurements]]): Steam's first
   download ran in the background without any notice making it known; the owner supposed it was there, "but an end
   user cannot know it". The console is meant to show its preparation screen ("Preparing Steam", `Preparing.qml`) on
   Steam's first start. The owner's idea: the usual preparation screen, maybe with a notification as well.
   **Owner (2026-12-06):** no notification: the preparation screen the console already has is enough ("if it is
   already handled, that is fine"). So the fix is to find why it did not show. The test log wrote nothing on the
   OwneetOS stick this time (no OWNEETLOG stick plugged in), so there are no logs of this start.
   **Cause (2026-12-06, from the code and the test VM):** on Steam's first start owneetd did not hold Steam's window
   (the hold was only for a prepared Steam with an account): Steam's updater's window settled in about 3 s, owneetd
   said "Steam's window is up" (`app.window`), and the interface closed "Preparing Steam" while Steam went on
   downloading its files for minutes ([[steam-first-download-closed-preparing-steam]]). The test VM (cage) shows the
   screen the whole time, so the fault is only with gamescope. **Built:** `owneetd` 0.31.5 (commit `b5fcf79`): on a
   first start Steam's window is held until its interface is up (signed in: the line used so far; without an
   account: its sign-in page, `BPM_uid… STARTUP LoadEnd`, seen in the test VM 3 minutes after the start), at most
   10 minutes. Go tests. Waits for the owner's test on the NiPoGi (the gamescope session).

## Decided, not built yet

Nothing at the moment.
