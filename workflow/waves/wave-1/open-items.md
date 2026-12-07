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
| 62 | The pointer cannot be turned off in a web app: the home's card offers "Resume with the pointer" again | built (`owneet-frontend` 0.49.4); the NiPoGi's journal (2026-12-07) shows it turned off by the user: waits for the owner's confirmation |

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

62. **The pointer cannot be turned off in a web app** (owner, 2026-12-06, NiPoGi, live, YouTube): the pointer turned on
   from the home's card ("Resume with the pointer") could not be turned off; it went off only when YouTube closed. The
   journal: "pointer on" at 19:54:43, "back to the app" again at 19:54:55, never "pointer off" by the user.
   **Cause:** the home's card shows "Turn the pointer off" only when the pointer belongs to the running **game**
   (`pointerOn` in `theme.qml` compares with `runningGame`); for a web app it always offers "Resume with the pointer",
   which resumes with the pointer still on. Fix for [[step-7.4c-fixes]]: compare with the app the card shows (game,
   web app, player or Steam).
   **Built (2026-12-07):** `owneet-frontend` 0.49.4: the card compares with the app it shows. Preview
   `tools/preview-steps/web-app-pointer.txt`: with the pointer on, YouTube's card shows "Pointer on" and "Turn the
   pointer off". Waits for the owner's test.
   **NiPoGi (2026-12-07, live, the test ISO of 01:01):** the journal has "pointer on" at 22:06:31 and "pointer off …
   reason=user" at 22:06:35 (turned off from the card), then the page's controller again (`flow=live`). Waits for the
   owner's confirmation.
## Decided, not built yet

Nothing at the moment.
