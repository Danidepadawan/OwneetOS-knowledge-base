---
type: step
description: "The testers' boot entries, test log and installer leave the user ISO for a separate test ISO (package owneet-tester); the test PCs keep updating from their stick."
phase: "[[phase-7-updates-and-first-release]]"
step: "7.4a"
status: done
tags: [step, phase-7]
---
# 7.4a User ISO and test ISO

Up: [[step-7.4-hardware-testing-and-v0.1.0]] · [[phase-7-updates-and-first-release]] · Status: **done**

- **Deliverables:** two ISOs from one profile (owner, 2026-12-01, [[test-pcs]]): the **user ISO**, what the
  releases publish, with only the "OwneetOS" boot entry and nothing for testers; the **test ISO**, the user ISO
  plus the boot entries "diagnostics", "test games" and "Install OwneetOS (testers)" and the testers' package
  (the diagnostics report, the test log on an OWNEETLOG stick, the testers' installer). The test PCs already
  installed keep updating from their OWNEETLOG stick and get the testers' package from it.
- **Done when:** both ISOs built and checked in the test VM (the user ISO without any testers' part, the test
  ISO with all of it), a test PC updated from the stick keeps its test log, and the owner approves.
- **Outcome (2026-12-01, code commit df13160, not pushed):**
  - **The package `owneet-tester` 0.0.1:** the diagnostics report, the test log and the testers' installer (their
    scripts, services and the tty1 drop-in), moved from `owneet-base` (now 0.0.97). The updates from the OWNEETLOG
    stick stay in `owneet-base` (systems with the tester mark only) and also install `owneet-tester` when a test
    system lacks it.
  - **Two ISOs:** `iso/` is the user ISO (only the "OwneetOS" boot entry); the ISO script's `--test` adds
    `iso/testers/` (the three testers' boot entries, `owneet-tester`) and names it `owneetos-test-VERSION-x86_64.iso`;
    each ISO replaces only its own earlier builds. A release builds the user ISO only (`--test` refuses a release
    version) and leaves `owneet-tester` out of its repository. Docs: `iso/README.md`, `docs/tester-install.md`.
  - **Checked in the test VM:** the user ISO (2134 MiB) starts live with one boot entry, no `owneet-tester`, no
    testers' file or service, nothing written to its stick; the test ISO (2134 MiB, the packages the same plus
    `owneet-tester`) has the four entries, the test log active, the console reaching its first set-up. **The
    test PCs' path:** a system installed with the testers' installer of the 2026-11-08 test ISO (`owneet-base`
    0.0.56) updated from an OWNEETLOG stick image: its old updater installed `owneet-base` 0.0.97 (the testers'
    part gone), the next start with the stick installed `owneet-tester` ("from none"), and the start after wrote
    the test log to the stick again with nothing more to update. Also seen: a system that old needs internet for
    the new packages, and at start-up the network was not up yet (the update said so and stopped); it worked from
    Settings' update once online. FrankenPC is recent (0.0.96): its update needs nothing new. `tools/lint` and
    shellcheck pass.
  - **My mistake during the test:** stopping the VM by force right after an update left its boot partition
    damaged ("Volume Corrupt"); the test was made again from blank disks with clean restarts.
  - **For the owner:** FrankenPC gets the change with the next update stick: restart once more with the stick in,
    and the test log comes back. Waits for the owner's approval.
- **Approved by the owner (2026-12-01): step done.**
