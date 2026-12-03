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
| 51 | A game for another console with its ported program, both in the games folder: not listed | answer given; waits for where the files are |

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

## Decided, not built yet

Nothing at the moment.
