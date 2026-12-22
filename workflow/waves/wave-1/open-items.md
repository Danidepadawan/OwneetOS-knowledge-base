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
| 65 | Nintendo controllers: confirm and back swap between the home and the browser | Reported 2026-12-22; by position everywhere (owner) |
| 64 | Widevine not downloaded at the first two tries (release ISO, FrankenPC live, Wi-Fi) | Fixed before v0.1.0 (owner, 2026-12-09): first a test ISO for the log |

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

65. **Nintendo controllers: confirm and back swap between the home and the browser** (owner, 2026-12-22): the home
   follows the printed labels (SDL's default on Nintendo pads, `Glyph.qml`), the web pages the position (owneetd hands
   the page the Gamepad API's standard layout), so the two buttons swap. **Decided (owner, 2026-12-22):** by position
   everywhere for now (the bottom button confirms, as on Xbox), the prompts showing the printed letter there;
   remapping where allowed in [[wave-2]] item 26. ([[controllers-and-pairing]])

64. **Widevine not downloaded at the first two tries** (owner, 2026-12-09, FrankenPC, live from the release ISO of
   Release #2, Wi-Fi, YouTube's first opening): Widevine could not be downloaded twice; at the third try it was, and
   the rest of the round worked (a video, Home, closed from its tile). The fix of closed item 59 (`owneetd` 0.31.4:
   the first hidden Brave restarted after 25 s, 60 s in all) is in this release (`owneetd` 0.31.6), so it is not
   enough here. No log: the release ISO has no test log. Not known yet whether Brave never fetched Widevine or was
   only slower than the 60 s (Wi-Fi, a live system). ([[widevine-not-fetched-by-a-first-hidden-brave]],
   [[step-7.4d-release-v0.1.0]]) **Fixed before v0.1.0 (owner, 2026-12-09):** the same test on FrankenPC (Wi-Fi) with
   the test ISO and the OWNEETLOG stick, for owneetd's log; then the fix (the 60 s limit may be raised, "slower
   connections than mine": the value chosen on the log), the release built again and tested again.
   **No fixed limit (owner, 2026-12-09):** the download fails only when it stalls (no data for a while), "as many
   browsers do"; the stall's length chosen on the log. `owneetd` 0.31.7 (code commit 9ca2f39) logs the download's
   progress every 5 s for the test.

## Decided, not built yet

Nothing at the moment.
