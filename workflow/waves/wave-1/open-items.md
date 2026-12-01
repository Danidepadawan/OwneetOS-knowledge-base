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
| 50 | The website's header: the menu button past the right edge below 411 px | fixed (fa31c45): to check on a phone |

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
| [[step-7.3-user-guide\|7.3]] | User guide | in-progress |
| [[step-7.4-hardware-testing-and-v0.1.0\|7.4]] | Hardware testing and v0.1.0 | todo |
| [[step-7.5-legal-review-before-the-public-launch\|7.5]] | Legal review before the public launch | in-progress |
| [[step-7.8l-website-download-link\|7.8l]] | Website download link (at the release) | todo |
| [[step-7.10-donations-choice\|7.10]] | The choice on donations | needs-decision |
| [[step-7.11-sourceforge-project\|7.11]] | SourceForge project | todo |

The steps' status is kept in their own notes; this table follows them. What moved to the next wave is in [[wave-2]],
never here.

## The owner's reports, in detail

50. **The website's header past the edge on a phone** (seen by the assistant, 2026-12-01, while checking the guide's PDF
   box on the German guide page at 390 px; the owner: record it and look at it now, [[step-7.8-website]]): the menu button
   ("Menü") at the right of the header seems to go a few pixels past the screen's edge.
   **Measured (2026-12-01, the built site in Chromium with a phone's width emulated, every language, every page: the header
   is the same everywhere):** the header needs 411 px (the margins 16 + 16, the wordmark 140, the gap 28, the buttons 211:
   languages 64, theme 36, "Menu" 91, gaps 10 + 10); below that the Menu button goes past the right edge, clipped: by 5 px
   at 390, 20 at 375, 35 at 360, 75 at 320 (almost hidden). Fine from 414 up. Not about one language: "Menu", "Menü" and
   "Menú" are as wide. The fix changes the approved header's look: the owner's choice first.
   Also found: the approved demo 7.8n brings the header's parts closer on a phone (`.nav` gap 12 px below 640 px), the site
   never did (28 px). **Owner's choice (2026-12-01):** below 640 px the Menu button keeps only its icon (as the languages'
   button keeps only its globe) and the buttons come closer; below 360 px the logo shows only its symbol. **Demo** (code
   commit d1e2e24, `design/demos/7.8n-website-home.html`): the Menu button a round 36 px icon (its name kept for
   screen readers), the buttons 8 px apart, the logo's symbol alone below 360 px; measured in Chromium at 320, 340, 359,
   360, 375, 390, 414, 640, 641 and 820 px, English and German: everything inside the screen. **Demo approved by the owner (2026-12-01).**
   **Fixed (website commit fa31c45 on `main`, not pushed):** the header as in the demo; `ng test` (17 tests: the Menu button
   keeps its name for screen readers), `npm run build` (31 pages); the built site measured in Chromium at the same ten widths,
   five pages in the five languages: everything inside the screen. To check on the owner's phone after the push.

## Decided, not built yet

Nothing at the moment.
