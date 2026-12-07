---
type: step
description: "The faults found by the hardware tests of 7.4b, fixed and tested again."
phase: "[[phase-7-updates-and-first-release]]"
step: "7.4c"
status: done
tags: [step, phase-7]
---
# 7.4c Fixes

Up: [[step-7.4-hardware-testing-and-v0.1.0]] · [[phase-7-updates-and-first-release]] · Status: **done**

- **Deliverables:** the faults found in [[step-7.4b-hardware-tests-and-measurements]], each one an item of
  [[open-items]], fixed and confirmed by the owner.
- **Checked on hardware (owner, 2026-12-04):** on FrankenPC with its GTX back, for good; nothing may need it out again
  ([[test-pcs]]): a fix that can only be checked on its Intel graphics is checked before the card goes back.
- **Brought forward (owner, 2026-12-04):** the fix of [[open-items]] 54 (the start-up logo lost when the screen arrives
  late, seen on Intel), made while [[step-7.4b-hardware-tests-and-measurements]] is still in progress, so that it is
  checked on FrankenPC's Intel graphics before the GTX goes back ([[step-workflow]]: an author asks to move on).
  Not reproduced at test 2b (2026-12-04): the owner closed the item without a fix; nothing was built.
- **Brought forward (owner, 2026-12-04):** the fixes of [[open-items]] 52 (Steam's tile without its green dot), 53
  (the same emulator unpacked twice) and 55 (the ported program's unpacked copy on FrankenPC), made while
  [[step-7.4b-hardware-tests-and-measurements]] is still in progress and checked on FrankenPC with its GTX before the
  NiPoGi's cell of 7.4b ([[step-workflow]]: an author asks to move on).
- **Brought forward (owner, 2026-12-06):** the fixes of [[open-items]] 56 (the start-up logo missing), 57 (the
  interface's crash after the Wi-Fi connection), 58 (no pacman keyring on the live system), 59 (Widevine's first
  download past the time limit) and 60 (YouTube's "Get started" page), made while
  [[step-7.4b-hardware-tests-and-measurements]] is still in progress, then a new test ISO for the NiPoGi's cell
  ([[step-workflow]]: an author asks to move on).
- **Brought forward too (owner, 2026-12-06):** the fix of [[open-items]] 61 (Steam's first download with nothing on
  screen), with the preparation screen the console already has and no notification, after the NiPoGi's sixth start.
- **Brought forward too (owner, 2026-12-07):** the fix of [[open-items]] 62 (the pointer cannot be turned off in a web
  app), together with 60, now fixed by giving the web apps the controller's buttons from owneetd
  ([[architecture-stack]]).
- **Done when:** none of them is left open for v0.1.0 (or the owner moves it to [[wave-2]]).
- **Outcome (approved by the owner, 2026-12-07):** every fault of [[step-7.4b-hardware-tests-and-measurements]] is
  closed ([[closed-items]] 52 to 62), all made while 7.4b was in progress (the lines above); none moved to
  [[wave-2]]. 54 closed without a fix (not reproduced); 52, 53, 55 checked on FrankenPC with its GTX; 56 to 62 checked
  on the NiPoGi live from the test ISO. [[open-items]] holds no report left from the tests.
