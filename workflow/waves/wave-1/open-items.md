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

### Others

| # | What | Where it stands |
|---|---|---|
| 63 | The website's icon script (`scripts/make-favicon.mjs`) stopped with an error: it looked for the Daylight colours after `@media (prefers-color-scheme: light)` in `src/styles.scss`, where they no longer are (found 2026-12-08 while drawing the SourceForge picture) | **Fixed** (owner asked, 2026-12-08; no palette or logo change is left in Wave 1): website commit 57087b4, both icon scripts read Daylight from `@mixin daylight`; the icons it makes have the published ones' pixels. Not pushed (a push to `main` publishes the site). Waits for the owner to close it |

### Roadmap steps left before the first release

| Step | What | Status |
|---|---|---|
| [[step-7.4-hardware-testing-and-v0.1.0\|7.4]] | Hardware testing and v0.1.0 (now 7.4b, hardware tests and measurements) | in-progress |
| [[step-7.5-legal-review-before-the-public-launch\|7.5]] | Legal review before the public launch | in-progress |
| [[step-7.8l-website-download-link\|7.8l]] | Website download link (at the release) | todo |
| [[step-7.10-donations-choice\|7.10]] | The choice on donations | in-progress |

The steps' status is kept in their own notes; this table follows them. What moved to the next wave is in [[wave-2]],
never here.

## The owner's reports, in detail

## Decided, not built yet

Nothing at the moment.
