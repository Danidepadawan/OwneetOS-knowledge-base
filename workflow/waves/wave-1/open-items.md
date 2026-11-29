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
| 48 | After Steam's removal ("keep the games") and its reinstallation the sign-in is lost | Fixed: owneetd 0.31.2 (Steam's folder left whole); update stick ready: to test |
| 47 | Steam does not open after being removed (keeping the games) and installed again | Fixed: owneetd 0.31.1 (an address handed over during Steam's self-update); update stick ready: to test |

### Others

| # | What | Where it stands |
|---|---|---|

### Roadmap steps left before the first release

| Step | What | Status |
|---|---|---|
| [[step-5.0.1-optional-gaming-apps\|5.0.1]] | Gaming programs as optional apps: the emulation program built and tested (2026-11-27); Steam's part later | in-progress |
| [[step-7.3-user-guide\|7.3]] | User guide | in-progress |
| [[step-7.4-hardware-testing-and-v0.1.0\|7.4]] | Hardware testing and v0.1.0 | todo |
| [[step-7.5-legal-review-before-the-public-launch\|7.5]] | Legal review before the public launch | in-progress |
| [[step-7.8l-website-download-link\|7.8l]] | Website download link (at the release) | todo |
| [[step-7.10-donations-choice\|7.10]] | The choice on donations | needs-decision |
| [[step-7.11-sourceforge-project\|7.11]] | SourceForge project | todo |

The steps' status is kept in their own notes; this table follows them. What moved to the next wave is in [[wave-2]],
never here.

## The owner's reports, in detail



47. **Steam does not open after its reinstallation** (owner, 2026-11-29, test 7 of step 5.0.1's Steam part): removed from its
   tile with "Remove, keep the games", installed again (its games came back): "Steam does not open". Tests 1, 2, 4, 5, 6 work
   (test 3 was badly written: with Steam open its options have no Remove, which is right).
   **Cause** (journal of 20:38-20:41): Steam, without its program files, updated itself for two minutes and restarted; the page
   asked for was handed to it in the gap of the restart and started a second Steam outside the console's service; both ended
   ([[steam-killed-by-an-address-during-its-first-update]]). **Fixed: owneetd 0.31.1:** on a first start the page waits for Steam's
   interface (and is not given without an account). Go tests; to test.

48. **Steam's sign-in lost after its reinstallation** (owner, 2026-11-29, after the fix of item 47): Steam opened again, but not
   signed in ("I lost the sign-in"), although "Remove, keep the games" promised the sign-in stays (owner's choice of the same day).
   **Likely cause (hypothesis, to check):** the cleaning keeps only `steamapps`, `userdata`, `config` and `compatibilitytools.d` and
   deletes every other entry of Steam's folder; sign-in data also live in other files at its top (the `ssfn*` files of Steam
   Guard, named next to `config.vdf` and `loginusers.vdf` by account switchers; not proved on Linux). The way out: delete only
   Steam's program folders, by name, keeping every other file; their names and sizes to be read from FrankenPC's file list.
   **Checked (log of 2026-11-29 21:11):** on Linux Steam has no `ssfn*` file nor `local.vdf`; its sign-in files (`config/`,
   `~/.steam/registry.vdf`) were kept, untouched by the cleaning. The cause is not proved: most likely the broken first start of
   item 47 (two Steams at once during their self-update, both ended), whose Steam logs are gone. **Fixed: owneetd 0.31.2:**
   "keep the games" leaves Steam's whole folder (only its package goes): installed again, Steam starts as it was, no download,
   the sign-in untouched; its program files (about 2.4 GB) stay. Go tests; to test.

## Decided, not built yet

Nothing at the moment.
