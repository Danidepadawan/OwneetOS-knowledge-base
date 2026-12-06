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
| 56 | The start-up animation shows the slogan but not the logo, seen again on the NiPoGi (AMD, live) | built (`owneet-frontend` 0.49.3): waits for the owner's test on the NiPoGi |
| 57 | The interface crashed after the first setup's Wi-Fi connection: the session restarted and the setup was asked again | built (`owneet-frontend` 0.49.3): waits for the owner's test on the NiPoGi |
| 58 | On the live system, Steam is never installed: no pacman keyring | built (`owneet-base` 0.0.98), checked in the test VM: waits for the owner's test |
| 59 | Widevine's first download on a fresh live system ran past owneetd's 60 s limit (the second took 18 s) | built (`owneetd` 0.31.4), checked in the test VM: waits for the owner's test |
| 60 | YouTube's "Get started" page cannot be passed with the controller | not reproduced in the test VM (A passes it): the controller's presses did not reach YouTube on the NiPoGi; a check on the NiPoGi |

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

56. **The start-up animation shows the slogan but not the logo, again** (owner, 2026-12-04, NiPoGi E3B, AMD, live from the
   test ISO of 2026-12-04, 7.4b, [[step-7.4b-hardware-tests-and-measurements]]): the three words of the slogan appear,
   the logo above them does not, as in [[closed-items]] 54 (FrankenPC on Intel, closed without a fix: not reproduced).
   Seen now on another PC, other graphics and another screen than FrankenPC's (owner), so not only a screen arriving late. The logo is a Canvas (`Logo.qml`)
   repainted only when its width or content changes. Seen at two starts in a row, the screen at 1440 × 900 over HDMI;
   no error from the interface in the journal. Cause to find in [[step-7.4c-fixes]]. Seen a third time on the NiPoGi
   (owner, 2026-12-06, the "system in RAM" entry), the stick working all along.
   **Cause and fix (2026-12-06, brought forward):** a race in Qt's Canvas, made while the animation is hidden
   ([[start-up-logo-blank-canvas-never-painted]]). **Built:** `owneet-frontend` 0.49.3 (commit `a125654`): the logo
   repaints when it becomes available or visible; the journal says "The start-up logo is drawn" (seen in the test VM).
   Waits for the owner's test on the NiPoGi.
57. **The interface crashed after the first setup's Wi-Fi connection** (owner, 2026-12-06, NiPoGi E3B, live, "system in
   RAM", 7.4b, [[step-7.4b-hardware-tests-and-measurements]]): the language and the network were asked twice. The
   journal: 2 s after "connected to Wi-Fi", `QIODevice::read (QTcpSocket): device not open`, then owneet-frontend
   SEGV; gamescope ended 25 s later and `owneet-session` restarted it. Stack: a `QLocalSocket` deleted later
   (`deleteLater`) emits `disconnected` from its destructor (`close` → `disconnectFromHost`) into the interface.
   Cause: `Daemon::request` (`frontend/owneet-frontend/src/backend/owneet/Daemon.cpp`) ends a request that failed
   (`errorOccurred`) or timed out by deleting its data buffer and scheduling the socket's deletion, while the socket's
   handlers stay connected; the socket's later `disconnected` writes into the freed buffer. The same warning came once
   more at 11:28 without a crash. Fix for [[step-7.4c-fixes]]: disconnect the socket's handlers before deleting it, and
   keep the buffer alive with the socket.
   **Built (2026-12-06):** `owneet-frontend` 0.49.3 (commit `a125654`), as above
   ([[interface-crash-after-a-failed-daemon-request]]). Not reproducible on demand: the owner's test is the first
   setup on the NiPoGi with no restart.
58. **On the live system, Steam is never installed** (owner, 2026-12-06, NiPoGi, live): "Steam was not installed" at
   once, both tries. pacman: `Public keyring not found; have you run 'pacman-key --init'?`, `keyring is not writable`,
   `required key missing from keyring`. The live ISO never creates pacman's keyring (only the installers do,
   `pacman-key --init` and `--populate`), so no Arch package can be installed from the stick; Brave installed because
   it comes as a package file inside the ISO. Steam in the live session is agreed ([[steam-integration]], 12 GB of RAM;
   the NiPoGi has 15). Likely also behind the Steam failure of 2026-12-04 ([[live-stick-lost-during-a-session]]).
   Fix for [[step-7.4c-fixes]]: create and populate the keyring at the live system's start.
   **Built (2026-12-06):** `owneet-base` 0.0.98 (commit `cb19cf3`): `owneet-apps` makes the keyring
   (`pacman-key --init`, `--populate`) at the first install that finds it missing, so the start-up and the idle system
   pay nothing. Test VM, live: Steam's packages installed in 7 s, the keyring included.
59. **Widevine's first download ran past the time limit** (owner, 2026-12-06, NiPoGi, live, YouTube's first opening):
   "Google Widevine could not be downloaded" after owneetd's 60 s (`widevineFetchTimeout`); the second try took 18 s.
   The first start of a just-installed Brave on a fresh system is slower. To look at in [[step-7.4c-fixes]].
   **Cause (2026-12-06, test VM):** not slowness: a new profile's first hidden Brave sometimes never fetches Widevine
   (nothing in 240 s), a second Brave in the same profile fetches it in 18-21 s
   ([[widevine-not-fetched-by-a-first-hidden-brave]]). **Built:** `owneetd` 0.31.4 (commit `3beed48`): the first
   hidden Brave is stopped after 25 s and started once more, within the same 60 s (owner, 2026-10-19). Test VM:
   YouTube's first opening got Widevine in 19 s.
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

## Decided, not built yet

Nothing at the moment.
