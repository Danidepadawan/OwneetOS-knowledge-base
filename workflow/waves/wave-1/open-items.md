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

## Decided, not built yet

Nothing at the moment.
