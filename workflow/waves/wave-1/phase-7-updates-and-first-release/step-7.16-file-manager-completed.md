---
type: step
description: "The file manager completed for the web: copying and moving files between folders, extracting archives, and scanning downloads for malicious content (ClamAV) from the console."
phase: "[[phase-7-updates-and-first-release]]"
step: "7.16"
status: todo
tags: [step, phase-7]
---
# 7.16 The file manager completed *(added 2026-12-22)*

Up: [[phase-7-updates-and-first-release]] · Status: **todo** · Jira: `SCRUM-14`

- **Why (owner, 2026-12-22):** opening the web to the user ([[step-7.12-web-browser]], [[step-7.14-websites-saved-as-apps]])
  needs a complete file manager. Moves [[wave-2]] item 21 into Wave 1 and grows the simplified file manager of
  [[step-6.11-simplified-file-manager]].
- **Deliverables (owner, 2026-12-22):** copying files between folders, moving them, extracting archives (zip), and an
  antivirus for malicious content: **ClamAV**, driven from the console by actions of its own ("shortcuts") instead
  of the commands a user would type by hand. Wave 2's item 21 also listed downloading from the browser and renaming
  folders: whether they come here is to be agreed.
- **To agree before the work, against the guards:** ClamAV is large (its signatures are hundreds of MB and are
  updated online; its scanning service keeps them in RAM, about 1 GB). [[product-invariants]] allows no bloat and an
  idle RAM under 500 MB ([[hard-constraints]] C1). **Decided (owner, 2026-12-22, [[antivirus-signatures]]):** scanning
  on demand only (no service always running); the signatures downloaded the first time the antivirus is used,
  updated before each scan when online (offline, the last ones downloaded), never bundled in the ISO. The moves keep [[user-data]]: the original is
  never deleted before the copy is checked.
- **Demo before code:** the new screens need an approved mockup and interactive demo first ([[demo-before-code]]).
- **Done when:** (to be agreed with the owner when the step is planned)
- **Outcome:**
