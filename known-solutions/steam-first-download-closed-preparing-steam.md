---
type: known-solution
description: "Steam's first opening shows the home screen at once, no \"Preparing Steam\", while Steam downloads its files in the background: its updater's window closed the preparation screen. Only with gamescope; the test VM (cage) does not show it."
status: solved
seen: 2026-12-06
updated: 2026-12-06
tags: [known-solution, steam, gamescope]
---
# Steam's first download closed "Preparing Steam"

## Symptom

A new console, Steam just installed, opened for the first time (NiPoGi, live, 7.4b, [[open-items]] 61): the home screen,
with no waiting screen, while Steam downloaded its files in the background for minutes. The user cannot tell that
anything is going on. B was not pressed. In the test VM the same steps show "Preparing Steam" the whole time.

## Cause

The interface shows "Preparing Steam" (`Preparing.qml`) on Steam's first start and closes it when owneetd says Steam's
window is up (`app.window`). owneetd held Steam's window (`steamHold`: hidden until Steam's interface has started) only
for a prepared Steam with an account. On a first start the window of Steam's **updater** (its download progress)
settled within `settleChecks` (about 3 s) and counted as Steam's window: `app.window` went out, the screen closed, and
the updater's small window did not take the screen, so the home screen showed. In cage (the test VM, the reduced mode)
owneetd cannot see windows, so `app.window` never comes and the screen stays: the fault is only with gamescope.

## Solution

**owneetd 0.31.5** (commit `b5fcf79` of 2026-12-06): on a first start (`ubuntu12_32/steam` missing) Steam's window is held
too, until its interface is up: with an account the usual line (`notificationtoasts_uid… STARTUP LoadEnd`), without
one the sign-in page's line (`BPM_uid… STARTUP LoadEnd`, `steamSignInReady`). The safety limit of a first start is a
time, `steamFirstHoldMax` (10 minutes), not a number of checks: the updater's window changes all the time, which makes
the checks come faster than once a second. The page asked for still goes only with the interface
([[steam-killed-by-an-address-during-its-first-update]]). Go tests `TestSteamFirstStart…`.

## How we found it

No logs of the start (see [[step-7.4b-hardware-tests-and-measurements]], sixth start). The owner: the home screen, no waiting
screen, B not pressed. The interface's code closes "Preparing Steam" on `app.window` for Steam, on `focus.changed`
away from the home, and on Steam's exit; `checkWindows` in `daemon/internal/apps/apps.go` sends `app.window` once a window
has settled, and `steamHold` was set only with `!first`. The test VM (live, cage, 14 GB) gave Steam's lines of a
first start without an account: updater from 15:59:41, its download done at 16:00:55, `SP BPM_uid0: STARTUP LoadEnd` at
16:02:58, the main menu at 16:03:01; no `webhelper.txt` before.

## Watch out

- A first start cannot be checked in the test VM: it has no Vulkan, so it always runs cage. Only the Go tests and a real
  PC check the gamescope path.
- If Steam ever needs the user during its first download (an error of its updater), its window stays hidden up to the
  limit: B hides "Preparing Steam", and Steam's tile brings Steam to the front.
