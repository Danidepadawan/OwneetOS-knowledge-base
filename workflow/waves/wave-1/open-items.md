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
| 49 | The PDF guide's review: wording, the folder at the top of a disk, invented apps | fixed (b025f13): to check in the PDFs |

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

49. **The PDF guide's review** (owner, 2026-12-01, [[step-7.3-user-guide]]): "everything else is fine", apart from:
   the French console says "n'éteins pas" (tu) once while it says "vous" everywhere else: "n'éteignez pas"; section 5.1 in
   Italian, "la scheda mostra loro" becomes "la scheda li mostra"; sections 7.2, 7.4, 7.5 and chapter 9: "in cima a un
   disco" (at the top of a disk) "does not make much sense"; chapter 8: "are all those apps included in Owneet? If they are
   not, remove them, they are misleading" (the Apps screens showed three apps the preview invents).
   **Fixed (code commit b025f13, owneet-frontend 0.49.1):** every French console text that still said "tu" (updates,
   copies, the emulator's windows: 22 texts) now says "vous"; the folder said as the disk's main folder in every guide and
   in the console's English, Italian and German texts that said "at the top" / "radice" (French and Spanish keep "racine" /
   "raíz", their usual words, already in their console); "la scheda li mostra"; the preview's catalogue as the real one (the
   emulation program added with its own engine; `apps-disks-sort.txt` without the invented apps). The five PDFs made again
   with new screens: the Apps section shows Videos, Music, Steam, Netflix, YouTube, Spotify and Emulation; with seven apps
   the home shows "All apps", as the console does. To check in the PDFs.


## Decided, not built yet

Nothing at the moment.
