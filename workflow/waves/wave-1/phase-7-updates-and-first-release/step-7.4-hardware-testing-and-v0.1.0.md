---
type: step
description: "Test matrix (Intel / AMD / NVIDIA, old iGPU fallback, 4 GB RAM machine), bug fixing, RAM and boot-time measurements against the targets,…"
phase: "[[phase-7-updates-and-first-release]]"
step: "7.4"
status: in-progress
legacy: "ROADMAP.md 7.4"
tags: [step, phase-7]
---
# 7.4 Hardware testing and v0.1.0

Up: [[phase-7-updates-and-first-release]] · Status: **in-progress**

- **Split in four (owner, 2026-12-01):** [[step-7.4a-user-iso-and-test-iso]],
  [[step-7.4b-hardware-tests-and-measurements]], [[step-7.4c-fixes]], [[step-7.4d-release-v0.1.0]], in this order.
  The owner's answers before starting: no PC with 4 GB of RAM nor old graphics without Vulkan, the test VM stands
  in for both; the boot time measured and recorded, no target; the testers' part in a separate test ISO.
- **Order (owner, 2026-11-05):** this step ends with the release ready and is not published: the website's download button and the ISO on SourceForge come last, after the legal review ([[step-7.8l-website-download-link]], [[phase-7-updates-and-first-release]]).

- **Deliverables:** test matrix (Intel / AMD / NVIDIA, old iGPU fallback, 4 GB RAM machine), bug
  fixing, RAM and boot-time measurements against the targets, release **v0.1.0**.
  Before the release: the testers' boot entries ("diagnostics", "test games") and the test log on a
  USB stick labelled OWNEETLOG (`owneet-testlog`) leave the user ISO (or move to a separate test
  ISO).
