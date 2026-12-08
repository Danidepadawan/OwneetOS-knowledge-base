---
type: step
description: "The SourceForge account and project the ISO is published on: created by the owner, before the legal review."
phase: "[[phase-7-updates-and-first-release]]"
step: "7.11"
status: done
tags: [step, phase-7]
---
# 7.11 SourceForge project *(added 2026-11-05)*

Up: [[phase-7-updates-and-first-release]] · Status: **done**

- **Deliverables (owner input):** the SourceForge account, with the project address only ([[secrets-and-signing]]), and the project; their names and SSH key as in the checklist of [[step-7.2-release-pipeline]]. Only the owner creates them; nothing is published here.
- **When:** after [[step-7.10-donations-choice]] (owner, 2026-11-05).
- **Started (owner, 2026-12-08)** while [[step-7.4d-release-v0.1.0]]'s build runs and [[step-7.10-donations-choice]]
  waits for who receives the donations; both stay in progress ([[step-workflow]]: an author asks to move on).
- **Account and project (owner, 2026-12-08):** account `owneet` (`SF_USER`) on the project address, its public name
  "OwneetOS" (no personal name); project "OwneetOS" at `sourceforge.net/projects/owneetos` (`SF_PROJECT` =
  `owneetos`), with only the file downloads (no Git, tickets, wiki or forums: code and reports stay on GitHub). No
  file uploaded.
- **SSH key for the releases (owner, 2026-12-08):** a dedicated ed25519 key without passphrase
  ("owneet-release-github-actions"), made in RAM (`/dev/shm`) and removed after: its public half in the account's
  SSH settings, its private half the secret `SF_SSH_KEY` of the GitHub environment `release`, with the variables
  `SF_USER` = `owneet` and `SF_PROJECT` = `owneetos`. Checked with `sftp` and the pinned host key of
  `tools/release/sourceforge-known-hosts`: `/home/frs/project/owneetos` is there and empty. If lost, a new key
  replaces it.
- **Two-factor sign-in not now (owner, 2026-12-08):** the account `owneet` stays with its password alone for the
  time being; to be weighed again before the publishing of [[step-7.4d-release-v0.1.0]].
- **Picture (owner, 2026-12-08):** the account's and the project's picture is the logo's symbol on a square Dusk
  tile, 512 px (the website's touch icon, larger), drawn with a temporary copy of the website's icon script
  (`out/owneetos-profile-512.png` in the code repository, not committed). The script itself is broken: [[open-items]] 63.
- **Outcome (approved by the owner, 2026-12-08):** the SourceForge account `owneet` and the project `owneetos` are
  ready for the publishing of [[step-7.4d-release-v0.1.0]]: the release key checked, `SF_SSH_KEY`, `SF_USER` and
  `SF_PROJECT` in the GitHub environment `release`, nothing uploaded. Left for later: the two-factor sign-in (to be
  weighed again before the first publishing) and [[open-items]] 63.
