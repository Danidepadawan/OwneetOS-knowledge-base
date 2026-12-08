---
type: step
description: "Version 0.1.0 in owneet-updates, the release notes in every language, the tag, the signed build approved and its ISO tested; publishing waits for 7.5."
phase: "[[phase-7-updates-and-first-release]]"
step: "7.4d"
status: in-progress
tags: [step, phase-7]
---
# 7.4d Release v0.1.0

Up: [[step-7.4-hardware-testing-and-v0.1.0]] · [[phase-7-updates-and-first-release]] · Status: **in-progress**

- **Deliverables:** `owneet-updates` at 0.1.0, the release notes in every console language (drafted by the
  assistant, approved by the owner), the owner's setup of the GitHub environment `release` and its signing
  secrets ([[step-7.2-release-pipeline]]), the tag `v0.1.0`, the build approved and its ISO tested from the run.
  **Not published:** the publishing approval waits for [[step-7.5-legal-review-before-the-public-launch]] and
  [[step-7.8l-website-download-link]] (owner, 2026-11-05).
- **Release commit (2026-12-07):** the release notes in the five languages, approved by the owner (the Italian text
  is the owner's: a first line and four "•" points; the other languages translated from it), and `owneet-updates`
  0.1.0, code commit 2b31e60; `tools/release/check 0.1.0` passes in the builder VM. `tools/release/build` turns the
  "•" lines into a Markdown list for the GitHub Release's page (4ff1ea6).
- **User guide PDFs (owner, 2026-12-07):** at first kept as they were (the screens changed since, open items 56 to
  62, not worth a new PDF); made again all the same with the new signing key, since the guide prints its fingerprint.
- **New signing key (owner, 2026-12-08):** the old key's passphrase is lost: a new key before the tag
  ([[package-signing]]), then a new release commit (2b31e60 is not tagged).
- **Done when:** the signed release is built and its ISO works on the owner's hardware.
- **Outcome:**
