---
type: known-solution
description: "Steam opened from the console after its (re)installation never opens: its service fails with 'Stopping timed out' while Steam updates itself; an address handed to Steam during its self-update restart started a second Steam outside the service."
status: solved
seen: 2026-11-29
updated: 2026-12-06
tags: [known-solution, steam, gamescope]
---
# Steam killed by an address handed over during its first update

## Symptom

After "Remove, keep the games" and a new installation ([[step-5.0.1-optional-gaming-apps]], [[open-items]] 47): "Steam does not
open". In the journal: Steam's bootstrapper downloads and installs ("Installing update..."), then `steam.sh: Restarting Steam by
request...`; a few seconds later a second `steam.sh` with another pid starts, the first one says "Steam is already running, exiting
(command line was forwarded)"; `owneet-app-steam.service: Stopping timed out. Terminating.` and `Failed with result 'timeout'`;
owneetd: `cannot reach Steam url=steam://store err="signal: killed"`. Every new press repeats it.

## Cause

Steam without its own files (its folder cleaned, or a first start) downloads them for about two minutes, then restarts itself
inside its service. owneetd hands Steam the page asked for (`steam steam://store`) when its interface is ready, or after
`steamHoldMax` checks of its window (the updater's window counts). The checks ran out during the update; the address arrived in
the gap of the restart, when no Steam was running, so the `steam` command owneetd ran started a whole new Steam, outside the
service. The service's own Steam found it and exited; the service stopped and its stop timed out; owneetd's command, which became
that Steam, was killed at its 30 s limit. Nothing was left.

## Solution

**owneetd 0.31.1** (2026-11-29): a Steam started without its own files (`ubuntu12_32/steam` missing) is a first start
(`steamFirst`): its updater's window shows at once, and the page goes only when the interface's line comes, never on the window
or after the checks; with no account the page is not given at all (Steam asks to sign in). Tests
`TestSteamFirstStartWaitsForItsInterface`, `TestSteamFirstStartWithoutAccountGetsNoPage`. **Owner's test on FrankenPC (2026-11-29):** Steam opens after its
reinstallation. Since owneetd 0.31.2 a reinstallation after "keep the games" no longer goes through a first start at all
([[open-items]] 48: Steam's folder is left whole).

## How we found it

The OWNEETLOG journal of 2026-11-29 20:33: the lines above in order, with the pids (the first `steam.sh` 30630, the second 48485)
and owneetd's warning about its forwarded address. Steam's interface log was empty (cleaned with its program files), so the hold
fell back to its check limit while Steam was still updating.

## Watch out

- Any steam:// address sent while Steam is closed or restarting starts a Steam of its own, outside the console's service.
- A new console's first start had the same race (no account: the page went on the updater's window); it no longer gets a page.
- Since **owneetd 0.31.5** (2026-12-06) the updater's window no longer shows at once on a first start: it is held behind
  "Preparing Steam" until Steam's interface (or its sign-in page) is up ([[steam-first-download-closed-preparing-steam]]).
