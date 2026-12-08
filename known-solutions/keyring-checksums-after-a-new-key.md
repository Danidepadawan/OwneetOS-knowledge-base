---
type: known-solution
description: "The release build (or any package build) stops at owneet-keyring with 'owneet.gpg ... FAILED', 'One or more files did not pass the validity check': the key's files changed and the PKGBUILD's sha256sums did not. Seen with the new signing key of 2026-12-08."
status: solved
seen: 2026-12-08
updated: 2026-12-08
tags: [known-solution, release, signing, packages]
---
# Keyring checksums after a new key

## Symptom

The GitHub run "Release" (job "Build and sign") turns red a few minutes after it starts, while it builds the
`[owneet]` packages, before any ISO or signature:

```
==> building owneet-keyring
==> Validating source files with sha256sums...
    owneet.gpg ... FAILED
    owneet-trusted ... FAILED
==> ERROR: One or more files did not pass the validity check!
error: build of owneet-keyring failed
```

`tools/lint` and `tools/release/check` pass: neither builds the packages.

## Cause

`tools/keys/create-signing-key` writes the new public key into `packages/owneet-keyring/owneet.gpg` and
`owneet-trusted`, but the `sha256sums` of `packages/owneet-keyring/PKGBUILD` stay those of the old files. With the
new key of 2026-12-08 ([[package-signing]]) the version was raised (20261208) and the sums forgotten, and the
release v0.1.0 was tagged without building the package first.

## Solution

The two sums written again (`sha256sum owneet.gpg owneet-trusted` in the package's folder), code commit 01cf351;
`tools/build-in-vm 'tools/build-packages owneet-keyring'` builds it. A one-off check of every PKGBUILD's local
sources against its sums found no other mismatch.

## How we found it

The run's log archive (the job's gear, "Download log archive"), unpacked in `out/ci-logs/`: the last lines before
`##[error]` name the package and the files. `sha256sum` of the two files against the PKGBUILD showed the old sums.

## Watch out

- Every time the keyring's files change (a new key, a renewed or revoked subkey: `owneet-revoked` too), write the
  sums again and build `owneet-keyring` in the builder VM in the same change.
- Before tagging a release, a test release build in the builder VM
  (`tools/build-in-vm 'OWNEET_SIGNING_TEST=1 tools/release/build VERSION'`) finds a package that does not build;
  with a local tag of that version already there, it stops at "not newer than": remove the tag in the VM's copy
  only (`git tag -d vVERSION && ...` inside the quoted command).
