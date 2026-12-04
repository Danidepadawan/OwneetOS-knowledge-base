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
| 51 | A game for another console with its ported program: not listed in the games folder; in the emulation folder it crashes at start | logs read; test switches proposed, to approve |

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
| [[step-7.4-hardware-testing-and-v0.1.0\|7.4]] | Hardware testing and v0.1.0 (now 7.4b, hardware tests and measurements) | in-progress |
| [[step-7.5-legal-review-before-the-public-launch\|7.5]] | Legal review before the public launch | in-progress |
| [[step-7.8l-website-download-link\|7.8l]] | Website download link (at the release) | todo |
| [[step-7.10-donations-choice\|7.10]] | The choice on donations | needs-decision |
| [[step-7.11-sourceforge-project\|7.11]] | SourceForge project | todo |

The steps' status is kept in their own notes; this table follows them. What moved to the next wave is in [[wave-2]],
never here.

## The owner's reports, in detail

51. **A game for another console and its ported program are not listed** (owner, 2026-12-03, before the 7.4b tests;
   [[users-own-emulators]], [[games-on-disk]]): the owner's own copy of a game made for another console and a program
   that runs it (an AppImage) are both in the games folder; the console does not list the game. No name is written here
   (local guard on games). **What the code does:** the games folder is for PC games: only its sub-folders are games (a
   file at its top is ignored); in a game folder an AppImage counts only with the exec bit; a folder with nothing to start
   on Linux or Windows (a console game's own files) is not listed. A game for another console goes, with its program, in
   the emulation folder (one folder per console, with `Emulatori` and `Giochi` in it); an emulator without a card is
   started as the user chooses once in the game's details ("how it starts"). Also seen: the emulators' runner starts an
   AppImage without its exec bit, the games folder does not list one: a difference to check. Asked the owner where the
   two are exactly (and the disk's file system), or the OWNEETLOG stick (the console's log says why a folder is left out).
   **The owner's logs (FrankenPC, 2026-12-04; read, then deleted from the stick because they named the game):** moved
   into the emulation folder, the console lists it ("1 emulator, 1 game" for that console; in the games folder it had
   been "nothing to start: not listed"). Started three times, the program ends each time 2-3 s after starting:
   `owneet-emulator-run` unpacks and starts it ("0 option(s)"), the program says it uses the host's NVIDIA driver, then
   its own Python 3.14 (a Nix-built AppImage) crashes calling address 0 (SIGSEGV, no usable stack). Published facts
   (its project pages): it opens a GTK4 settings window first (an option skips it), it has been tested on one AMD GPU
   only, and crashes at start (code 139) are its most reported problem. The crash happens in that window, before any
   game: the console does not close it. **Hypotheses, not proved:** GTK4 drawing with the GPU through the NVIDIA driver
   inside the program's own libraries; or a desktop service the window expects (the GTK portal fails at the same
   moment: "cannot open display"). **Proposed:** two testers' switches in `owneet-emulator-run` (read from
   `owneet-debug.txt` on the OWNEETLOG stick): one prints the program's Python stack at the crash, one draws GTK
   without the GPU; batched with the 7.4b stick. Waits for the owner's approval.

## Decided, not built yet

Nothing at the moment.
