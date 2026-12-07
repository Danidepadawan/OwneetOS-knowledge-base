---
type: step
description: "The test matrix on the owner's PCs and the test VM (4 GB of RAM, the reduced mode without Vulkan), RAM and boot time measured and recorded."
phase: "[[phase-7-updates-and-first-release]]"
step: "7.4b"
status: done
tags: [step, phase-7]
---
# 7.4b Hardware tests and measurements

Up: [[step-7.4-hardware-testing-and-v0.1.0]] · [[phase-7-updates-and-first-release]] · Status: **done**

- **Deliverables:** the test matrix with the test ISO: NVIDIA (FrankenPC, GTX 1660 Super), AMD (NiPoGi E3B),
  Intel (the desktop's UHD 770); the 4 GB machine and the old graphics without Vulkan (the reduced mode) in the
  **test VM**, the owner having no such PC (owner, 2026-12-01). Measured: RAM at idle with Steam and Brave
  closed against the 500 MB target ([[hard-constraints]] C1), and the boot time, **measured and recorded only**,
  no target (owner, 2026-12-01).
- **Done when:** every cell tested, the numbers recorded here, the faults found in [[open-items]].
- **The Intel cell on FrankenPC (owner, 2026-12-02):** after its NVIDIA test, FrankenPC is tested again without its
  GTX 1660 Super, on the i7-6700's own Intel HD Graphics 530 (2015, Vulkan through Mesa): the desktop stays
  untouched. `owneet-gpu-select` chooses the driver at every start, so the installed system needs no change.
- **Measuring (2026-12-01):** the test log (`owneet-tester` 0.0.3) records, once per start, the start-up time
  (`systemd-analyze`, the seconds from the kernel's start to the interface's process, the session) and, in every
  report, the RAM in two readings: **used** as `free` shows it (total - available, which also counts the kernel's
  reserves and the cache it would not give back) and what is really held (**programs**: their own memory and the
  shared memory; **kernel**: what it cannot free), with whether Steam or Brave runs and the biggest processes. The
  project never fixed which reading C1's 500 MB means (1.5 and 3.2 gave "used" and per-process numbers): the
  owner chooses on the hardware's numbers.
- **The test VM (2026-12-01; 4 GB of RAM, 4 CPUs; installed with the testers' installer of the test ISO):** its
  graphics have no hardware Vulkan, with or without 3D, so it always runs the **reduced mode** (cage): the 4 GB
  case and the reduced mode are the same test there. The console starts and shows its first set-up. Start-up:
  kernel 0.9 s + userspace 2.6 s = 3.6 s; the interface's process 4 s after the kernel's start. RAM at idle on the
  first set-up (Steam and Brave closed): used 690 MiB; programs 276 MiB, kernel 77 MiB (about 350 MiB held);
  the biggest: owneet-frontend 184, Xwayland 94, cage 90, pipewire 26, NetworkManager 26, owneetd 22 MiB RSS.
  Not measurable in the VM: the normal session (gamescope), the home screen after the set-up (no controller).
  The same test ISO live in the VM: used 825 MiB, programs 391, kernel 83 (a live system keeps its changed files
  in RAM: C1 is measured on an installed system); start-up 16.8 s (reading the image), the interface at 24 s.
- **Test 1, FrankenPC with its GTX 1660 Super (owner, 2026-12-04; installed, 16 GB, gamescope):** updated from the
  OWNEETLOG stick (`owneet-base` 0.0.96 to 0.0.97, then `owneet-tester` at the next start, the test log from the
  start after), then the round of the test: idle, a game from the games folder (Guide, Resume, Close the game), Steam
  (open, Guide held, closed from its tile), a web app (a video, Guide, closed from its tile), idle again, shut down.
  Every step as written except one: **Steam's tile shows no green dot while Steam is open** ([[open-items]] 52; the
  screenshot shows the home's card not showing Steam open either). **Start-up:** firmware 12.0 s + loader 1.0 s +
  kernel 2.1 s + userspace 6.2 s = 21.3 s; the interface's process 14 s after the kernel's start. **RAM, first idle**
  (Steam and Brave closed): used 1015-1067 MiB; programs 318-362, kernel 181-195; the biggest: owneet-frontend 357,
  gamescope 179, Xwayland 95 MiB RSS. **RAM, second idle** after the round (nothing left open; 15 minutes, flat):
  used 1350-1387 MiB; programs 485-497, kernel 229-237; gamescope 258 and Xwayland 125 MiB RSS keep the graphics
  memory the game and the apps used. While open: Steam, used 2342 / programs 1359; the web app, used 1859 /
  programs 952. **The disks' listings:** the top of every disk clean (only the console's folders and Steam's
  library); in the console's own data, a ported program's unpacked copy (1.1 GB) left by the attempts of open item
  51, and two emulators unpacked twice each (274 and 61 MiB: the same program in two console folders gets a copy
  for each).
- **Test 2, FrankenPC without its GTX, on the Intel HD 530 (owner, 2026-12-04; installed, 16 GB, gamescope, a
  1366 × 768 screen over HDMI):** the driver chosen by itself, no change to the system. The same round as test 1
  (the owner first started a Steam game by mistake, closed it and Steam, and went on from the games folder's game).
  Every step as written; one new fault: **the start-up animation shows the slogan but not the logo** ([[open-items]]
  54). **Start-up:** firmware 10.7 s + loader 1.2 s + kernel 2.2 s + userspace 3.6 s = 17.7 s; the interface's
  process 11 s after the kernel's start. **RAM, first idle** (one reading): used 1079 MiB; programs 511, kernel 134;
  the biggest: owneet-frontend 242, gamescope 142, Xwayland 100 MiB RSS. **RAM, second idle** after the round
  (nothing left open; 2 minutes, flat): used 1296-1320 MiB; programs 689-697, kernel 176-178; owneet-frontend 305,
  gamescope 143, Xwayland 108 MiB RSS. While open: a game from the games folder, used 2186-2344 / programs
  1555-1726; Steam, used 2300-2766 / programs 1605-1955; a Steam game, used 3875 / programs 3124. The web app was
  open 74 s between two reports (the test log's round took up to 106 s on this PC), so it has no reading here.
  The kernel's part is lower than with the NVIDIA driver (134-178 against 181-237 MiB).
- **Test 2b, FrankenPC on Intel again (owner, 2026-12-04):** open item 54 tried again (the screen's USB power plugged
  in after power-on, then a restart): the logo showed every time, not reproduced, the item closed. The web app on
  Intel, a video for 2 minutes: used 1512-1570 MiB, programs 905-975, kernel 150-159; after closing it, used 1027,
  programs 449, kernel 137. Start-up: firmware 11.4 s + loader 1.0 s + kernel 2.2 s + userspace 3.5 s = 18.2 s.
  FrankenPC's tests without its GTX are over: the card goes back for good ([[test-pcs]]).
- **Paused for fixes (owner, 2026-12-04):** before the NiPoGi's cell, the fixes of [[open-items]] 52, 53 and 55 are
  brought forward from [[step-7.4c-fixes]] and checked on FrankenPC with its GTX; this step stays in progress.
- **Paused for fixes again (owner, 2026-12-06):** after the NiPoGi's fifth start, the fixes of [[open-items]] 56 to 60
  are brought forward from [[step-7.4c-fixes]], then the NiPoGi is tested again with a new test ISO.
- **Test 3, the NiPoGi E3B (AMD), live from the test ISO of 2026-12-04 (owner, 2026-12-04), in progress:** the PC's
  boot menu shows both USB sticks (the same model) by the same name; started from the ISO's stick alone. At the start,
  the slogan without the logo ([[open-items]] 56), at both starts. At the second start (screen 1440 × 900 at 75 Hz, HDMI)
  the OwneetOS stick was disconnected for a moment 1.5 minutes in, when a Bluetooth adapter was plugged into the same
  USB hub: the live system could no longer read its image, and Steam and YouTube could not be installed
  ([[live-stick-lost-during-a-session]]). The test is to be done again, every USB device plugged in before power-on.
  A third start (every USB device in before power-on): the logo missing again, Steam not installed, YouTube's install
  started after ten tries and never ended; no log at all, the OWNEETLOG stick plugged in after the test log's first
  minute. **The test log fixed (owner, 2026-12-04: "it must be done"):** `owneet-tester` 0.0.5 waits for the
  OWNEETLOG stick for the whole session and moves the log onto it, the system log whole from the start (checked in
  the test VM); a new test ISO of 2026-12-04 with it. The test is to be done again with it.
  **Fourth start (owner, 2026-12-06), the new test ISO (`owneet-tester` 0.0.5):** the same (no logo, Steam and YouTube
  not installed) and again no log, neither on the OWNEETLOG stick nor on the OwneetOS stick, though the same ISO
  logged in the test VM. Likely cause (not proven): the OwneetOS stick drops off the NiPoGi early (as seen at the
  second start: `error -71`, "Cannot enable"), after which a live system can run nothing it has not read yet, the
  test log included. Not the stick itself (owner, 2026-12-06): the same OwneetOS stick started the NiPoGi live in
  October without trouble.
  Editing the boot options by hand failed (the editor showed no line), so the test ISO of 2026-12-06 has a boot
  entry "OwneetOS (system in RAM)" ([[test-pcs]]); checked in the test VM.
  **Fifth start (owner, 2026-12-06), "OwneetOS (system in RAM)" of the test ISO of 2026-12-06:** the session ran
  whole and logged: the OWNEETLOG stick never appeared (no USB event after the start), so the test log wrote onto the
  OwneetOS stick's own boot partition, as designed. No USB fault and no read error this time. Start-up: firmware
  14.7 s + loader 15.8 s + kernel 1 min 36 s (copying the 2 GB image into RAM) + userspace 17.8 s; the interface about
  2 minutes after the kernel's start (not comparable with a start that reads the stick; RAM not comparable either:
  the image itself sits in RAM). Found: the logo missing again ([[open-items]] 56); the interface crashed (SEGV)
  2 s after the first setup's Wi-Fi connection and the session restarted, so the language and the network were asked
  again ([[open-items]] 57); Steam not installed, at once, both tries: the live system has no pacman keyring
  ([[open-items]] 58); YouTube installed, Widevine's first download stopped at owneetd's 60 s limit, the second took
  18 s ([[open-items]] 59); YouTube's "Get started" page could not be passed with the controller, only with the
  pointer ([[open-items]] 60); a minute of video played, then YouTube closed from its tile.
  **Sixth start (owner, 2026-12-06), "OwneetOS (system in RAM)" of the rebuilt test ISO of 2026-12-06** (the fixes of
  [[closed-items]] 56 to 59): the logo shown, the first setup asked once, Steam installed, Widevine at the first try:
  those four closed. Two faults left: Steam's first download ran in the background with nothing on screen to say so
  ([[open-items]] 61), and YouTube read no input from the controller ([[open-items]] 60). **No logs:** the OWNEETLOG
  stick was not plugged in, and the test log wrote nothing on the OwneetOS stick (its boot partition had no `owneet-…`
  file; the fifth start, with the same entry and `owneet-tester` 0.0.5, had them). The cause is not known: when its
  mount failed, the test log waited for the OWNEETLOG stick in silence. `owneet-tester` 0.0.6 (2026-12-06, commit
  `8b6bbc0`) looks for the stick's partition among real devices only (never a `loop` device's copy: in the test VM a
  CD's partitions seen through a loop device could not be written), tries again every 5 s and says in the journal
  where the log goes or why it cannot; checked in the test VM (the log on the USB stick's `/dev/sda2`). The owner
  does not want the OWNEETLOG stick plugged in again during these tests (2026-12-06: it caused other trouble).
  A new test ISO of 2026-12-06 (17:12) with `owneetd` 0.31.5 and `owneet-tester` 0.0.6. In the test VM, the
  "system in RAM" start with the ISO both as a CD and as a USB stick (the same label twice) copied the image from the
  emulated USB stick and took more than 25 minutes; with the CD alone, 21 s: a test VM matter, the NiPoGi has one stick.
  **Seventh start (owner, 2026-12-06), "OwneetOS (system in RAM)" of the test ISO of 2026-12-06 (17:12):** the test log
  wrote on the OwneetOS stick (`out/test-logs/nipogi-20261206-194541`). Steam's first opening showed "Preparing Steam"
  until Steam was ready ([[closed-items]] 61). YouTube: Widevine at the first try (43 s); the controller did nothing on
  its "Get started" page, again: Brave gave the page no controller at all ([[open-items]] 60); the pointer, turned on
  from the home's card, could not be turned off ([[open-items]] 62).
  **Eighth start (owner, 2026-12-07), "OwneetOS (system in RAM)" of the test ISO of 2026-12-07 (01:01; `owneetd`
  0.31.6, `owneet-base` 0.0.99, `owneet-frontend` 0.49.4):** YouTube with the Pro Controller over Bluetooth works: the
  controller from owneetd ([[closed-items]] 60, passed); the pointer turned on and off from the home's card
  ([[closed-items]] 62, passed). Widevine at the first try (19 s). Start-up: firmware 20.7 s + loader 7.2 s +
  kernel 1 min 36 s (the image copied into RAM) + userspace 17.1 s; the interface 122 s after the kernel's start.
  Logs: `out/test-logs/nipogi-20261207-220343`.
- **Outcome (approved by the owner, 2026-12-07):** every cell tested. NVIDIA: FrankenPC with its GTX 1660 Super,
  installed (test 1). Intel: FrankenPC on its HD 530, installed (tests 2, 2b). AMD: the NiPoGi E3B, live from the test
  ISO only ("OwneetOS (system in RAM)", eight starts); the owner closed its cell on the live test (2026-12-07), so its
  RAM at idle against C1 is not measured on an installed system (a live system holds its image in RAM). The 4 GB
  machine and the reduced mode: the test VM. RAM at idle with Steam and Brave closed, installed: FrankenPC NVIDIA used
  1015-1387 MiB (programs 318-497), Intel used 1027-1320 MiB (programs 449-697); the test VM used 690 MiB (programs
  276). Start-up, kernel to interface: FrankenPC 11-14 s, the test VM 4 s. Faults found: [[closed-items]] 52 to 62,
  all fixed and confirmed by the owner (with the fixes brought forward from [[step-7.4c-fixes]]); the test log made
  sturdier on the way (`owneet-tester` 0.0.5 and 0.0.6, the "system in RAM" entry). Which RAM reading C1's 500 MB
  means is still the owner's choice (see Measuring above).
