---
type: step
description: "The test matrix on the owner's PCs and the test VM (4 GB of RAM, the reduced mode without Vulkan), RAM and boot time measured and recorded."
phase: "[[phase-7-updates-and-first-release]]"
step: "7.4b"
status: in-progress
tags: [step, phase-7]
---
# 7.4b Hardware tests and measurements

Up: [[step-7.4-hardware-testing-and-v0.1.0]] · [[phase-7-updates-and-first-release]] · Status: **in-progress**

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
- **Outcome:**
