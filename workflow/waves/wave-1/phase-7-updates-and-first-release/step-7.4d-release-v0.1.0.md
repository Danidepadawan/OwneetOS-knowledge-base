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
  ([[package-signing]]), made by the owner, its two backups and the GitHub environment `release` with its two
  secrets set up the same day. Code commit 3ed032d: `owneet-keyring` 20261208 with the new public key, the new
  fingerprint in the user guide (PDFs made again with the screens of 2026-12-01), its demo and
  `packages/README.md`; website commit b3944a4 (`owneetos.asc`, the guide's texts and PDFs, not published).
  `tools/release/check 0.1.0` passes on 3ed032d, which is the commit to tag (2b31e60 is not tagged).
- **Tag and build (2026-12-08):** the owner pushed `main` (3ed032d) and the tag `v0.1.0`; the run "Release #1"
  started and the owner approved its job "Build and sign". The job "publish" is not to be approved before
  [[step-7.5-legal-review-before-the-public-launch]] and [[step-7.8l-website-download-link]]. The website's
  commit b3944a4 stays unpushed until then.
- **Release #1 red (2026-12-08):** "Build and sign" stopped at `owneet-keyring`, whose sha256sums were still the
  old key's ([[keyring-checksums-after-a-new-key]]). Fixed in code commit 01cf351; nothing was signed or published.
  The tag `v0.1.0` (on 3ed032d) is to be moved to the fixed commit. A whole test release build of 01cf351 in the
  builder VM (the throwaway test key) went through: packages, ISO, signatures, the source archive (511 of Arch's
  sources), the list of releases.
- **Release #2 (2026-12-08):** the owner moved the tag `v0.1.0` to 01cf351 (the old one deleted on GitHub, the
  new one pushed); "Build and sign" approved and green (35 min). "Publish" is left waiting, neither approved
  nor rejected (GitHub gives up a waiting job after 30 days: if that happens, the release is run again later).
- **Done when:** the signed release is built and its ISO works on the owner's hardware.
- **Outcome:**
