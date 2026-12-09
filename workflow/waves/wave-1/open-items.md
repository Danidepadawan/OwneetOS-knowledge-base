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
| 64 | Widevine not downloaded at the first two tries (release ISO, FrankenPC live, Wi-Fi) | Reported 2026-12-09; fix before v0.1.0 or not: the owner's choice |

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

The steps' status is kept in their own notes; this table follows them. What moved to the next wave is in [[wave-2]],
never here.

## The owner's reports, in detail

64. **Widevine not downloaded at the first two tries** (owner, 2026-12-09, FrankenPC, live from the release ISO of
   Release #2, Wi-Fi, YouTube's first opening): Widevine could not be downloaded twice; at the third try it was, and
   the rest of the round worked (a video, Home, closed from its tile). The fix of closed item 59 (`owneetd` 0.31.4:
   the first hidden Brave restarted after 25 s, 60 s in all) is in this release (`owneetd` 0.31.6), so it is not
   enough here. No log: the release ISO has no test log. Not known yet whether Brave never fetched Widevine or was
   only slower than the 60 s (Wi-Fi, a live system). ([[widevine-not-fetched-by-a-first-hidden-brave]],
   [[step-7.4d-release-v0.1.0]])

## Decided, not built yet

Nothing at the moment.
