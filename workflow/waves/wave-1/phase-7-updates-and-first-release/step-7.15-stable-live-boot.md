---
type: step
description: "OwneetOS fully usable from the USB stick without installing it: chosen game disks, cached library, faster boot, less RAM (moved from Wave 2, item 10a)."
phase: "[[phase-7-updates-and-first-release]]"
step: "7.15"
status: todo
tags: [step, phase-7]
---
# 7.15 Stable live boot *(added 2026-12-21)*

Up: [[phase-7-updates-and-first-release]] · Status: **todo** · Jira: `SCRUM-13`

- **Deliverables:** OwneetOS fully usable when booted from the USB stick, without installing it: the user chooses
  the disks where games are saved; the game library is cached; the boot is faster; RAM is saved wherever possible.
  Moved from [[wave-2]] (item 10a, owner, 2026-10-19) into Wave 1 by the owner on 2026-12-21.
- **To agree when the step is planned:** the details, together with what the live system does today: Steam and the
  web apps only with 12 GB of RAM ([[steam-integration]], [[optional-apps]]), a writable space in RAM of up to 75 %
  (`cow_spacesize=75%`, [[step-4.2-steam-integration]]), no copy of the image to RAM (`copytoram=n`,
  [[boot-experience]]), the slow boot from a USB stick ([[step-1.5-hardware-support-set]]), a stick that drops off
  during a session ([[live-stick-lost-during-a-session]]). The user's disks: [[disks]], guard [[user-data]].
- **Done when:** (to be agreed with the owner when the step is planned)
- **Outcome:**
