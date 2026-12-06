---
type: decision
description: "Test PCs are installed with a tester installer and updated from the OWNEETLOG USB stick; only they accept unsigned OwneetOS packages."
area: process
status: active
decided: 2026-10-13
updated: 2026-12-04
legacy: "PROJECT_RULES.md §13 (2026-10-13)"
tags: [decision, process, testing]
---
# Test PCs are installed

- Test PCs are **installed**, not run from a USB stick: a tester installer
  ([[step-4.2a-tester-installer]], boot entry "Install OwneetOS (testers)") and updates from a USB
  stick ([[step-4.2b-updates-from-a-usb-stick]]: the `owneet-updates` folder on the OWNEETLOG
  stick, applied automatically at boot and from Settings → System), before step 4.3.
- The **test VM** is updated the same way, from an OWNEETLOG stick *image*
  (`tools/make-update-stick --image`), instead of a new ISO and a reinstall: planned as
  [[step-7.0-update-stick-image-for-the-test-vm]] (2026-10-16).
- **Nothing is published online.** Only systems installed by the tester installer accept unsigned
  OwneetOS packages, and only from that stick (option b; [[package-signing]]).
- Test PCs: **"FrankenPC"** (i7-6700, 16 GB, 96 GB SSD + 2 TB HDD, GTX 1660 Super), installed; the
  **NiPoGi** stays a live-stick test PC.
- **A separate test ISO** (owner, 2026-12-01, [[step-7.4a-user-iso-and-test-iso]]): the user ISO has nothing for
  testers; the test ISO is the user ISO plus the boot entries "diagnostics", "test games" and "Install OwneetOS
  (testers)" and the package `owneet-tester` (the report, the test log, the testers' installer). The test PCs and the
  owner's hardware tests use the test ISO; it is never published. The updates from the OWNEETLOG stick stay in
  `owneet-base`, for systems with the tester mark only, and bring `owneet-tester` to the test PCs installed before.
  The user installer stays steps 6.3 and 6.4.
- **After 7.4b (owner, 2026-12-04):** the NiPoGi is tested live from the test ISO's stick in
  [[step-7.4b-hardware-tests-and-measurements]], then installed for good after the release, from the user ISO, as an
  end user would; FrankenPC stays installed with the test version. **Its GTX 1660 Super goes back for good** once the
  tests that need FrankenPC without it are done, while it is out (owner, 2026-12-04: "if there are tests to do on
  FrankenPC without the GTX, let us do them now"): the owner is never asked to take it out again.

- **A boot entry "OwneetOS (system in RAM)" in the test ISO** (owner, 2026-12-06): the normal session with the
  system copied into RAM at start-up, so that a USB stick dropping off during a live test (the NiPoGi, 7.4b) no longer
  stops the system; its RAM readings are not comparable with the others'.

- **The test log takes a screenshot every 30 seconds** (owner, 2026-11-12): `owneet-testlog` saves
  what the screen shows to the OWNEETLOG stick every 30 seconds while the stick is in, so faults of the
  look (parts cut off, open item 3w) can be seen as the tester saw them; only on test PCs. Built in
  owneet-base 0.0.67: gamescope's own screenshot, the last 240 kept in `owneet-<start>.screens/`.

Guide for testers: `docs/tester-install.md` (code repository).

## History

Entries of the [[decision-log]] that shaped this note.

| Date | Decision |
|---|---|
| 2026-10-13 | **Test PCs are installed**, not run from a stick: a tester installer (step 4.2a, boot entry "Install OwneetOS (testers)") and updates from a USB stick (step 4.2b: the `owneet-updates` folder on the OWNEETLOG stick, applied automatically at boot and from Settings → System), before step 4.3. Nothing is published online. Only systems installed by the tester installer accept unsigned OwneetOS packages, and only from that stick (option b). Test PC: "FrankenPC" (i7-6700, 16 GB, 96 GB SSD + 2 TB HDD, GTX 1660 Super); the NiPoGi stays a live-stick test PC. |
| 2026-10-16 | The test VM is updated in place from an OWNEETLOG stick image made by `tools/make-update-stick --image` in the builder VM: a new step 7.0 at the start of phase 7. |
| 2026-11-12 | The test log (`owneet-testlog`, OWNEETLOG stick) takes a screenshot every 30 seconds (owner). |
| 2026-12-01 | A separate test ISO: the user ISO has nothing for testers; the test ISO adds the testers' boot entries and the package `owneet-tester`; never published (step 7.4a, owner). |
| 2026-12-04 | The NiPoGi tested live now, installed for good after the release as an end user would; FrankenPC stays with the test version (owner). |
| 2026-12-04 | FrankenPC's GTX goes back for good once the tests that need it out are done now; never ask to take it out again (owner). |
| 2026-12-06 | A boot entry "OwneetOS (system in RAM)" in the test ISO, for live tests whose USB stick drops off (owner). |
