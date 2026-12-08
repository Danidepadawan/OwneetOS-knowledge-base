---
type: decision
description: "Two-level OpenPGP key: offline primary, expiring signing subkey, who signs, unsigned development builds."
area: distribution
status: active
decided: 2026-10-04
updated: 2026-12-08
legacy: "PROJECT_RULES.md §5 (Package signing)"
tags: [decision, distribution, security]
---
# Package signing

Two-level OpenPGP key:

- **Primary key** ("vault"): never used to sign packages; kept **offline by the owner**, with a
  backup outside the repository and outside everyday PCs. It certifies and revokes signing subkeys.
  Fingerprint `B3BD F4E3 E477 2D3F 7E86 1A87 8D02 23BC EE51 456E`.
- **Signing subkey** ("working stamp"): signs packages and the repository; **expires** (e.g. 2
  years) and is renewed with the primary key. Held by the owner and the second developer; from
  roadmap step 7.2 also stored as a protected GitHub secret for release builds.
- OwneetOS systems trust the primary key, so a compromised or expired subkey can be replaced
  without any action from users.
- The key's identity uses a **dedicated project e-mail address** (`owneet@proton.me`, public: it
  ships in every ISO), never a personal one.
- The primary key's backup lives in **two places**: a dedicated USB stick and the owner's password
  manager.
- Private keys never enter the repository or CI logs, and the assistant never reads or copies
  private key files. The owner created the key with `tools/keys/create-signing-key`.
- **Who signs:** every signature needs the passphrase, typed by a key holder
  (`tools/keys/install-working-key` once per builder VM, then `tools/sign-repo`). From roadmap step
  7.2, release builds are signed by CI with the subkey stored as a protected GitHub secret.
  **How (owner, 2026-10-28):** the owner exports the signing subkey **with its passphrase** into
  one secret and puts the passphrase in a second one (the key alone, if it leaked, could not
  sign); both belong to the GitHub environment `release`, whose jobs wait for an author's
  approval, so a tag alone never signs or publishes. The key lives only in a temporary GnuPG home
  of the job and is never printed.
- **The CI secret's subkey (owner, 2026-12-08):** exported by the owner from the secret key on the dedicated USB
  stick (it holds no copy of the subkey alone) in a temporary GnuPG home in RAM (`/dev/shm`) on the owner's PC,
  removed right after; never a GnuPG home on a disk. The second developer's copy of the subkey was lost with a home
  folder that was not restored; nobody else can have it (owner), so the subkey is not revoked. A new copy for him
  later, when needed.
- **New key before the first release (owner, 2026-12-08):** the passphrase of the key `B3BD…456E` is lost, so the
  owner creates a new key with `tools/keys/create-signing-key` before v0.1.0 (no user's console trusts the old one
  yet; the subkey export above is made from the new key). The old key's files stay on the USB stick in the
  sub-folder `owneet/old-B3BD`; the new key's fingerprints replace the old ones in `owneet-keyring`, the user guide
  (its PDFs made again), the website (`owneetos.asc` and the guide's texts), the guide's demo and this vault. The
  passphrases are also written in a paper notebook, kept apart from the stick, and in the password manager.
- **Development builds** may use the local `[owneet]` repository unsigned (packages are built and
  consumed inside the same builder VM); `tools/build-iso` prints a warning. A signed repository is
  always verified (`SigLevel = Required DatabaseRequired`). **Anything distributed to users must be
  signed.**
- **Tester systems** (installed by the tester installer) accept unsigned OwneetOS packages, and only
  from the OWNEETLOG USB stick; nothing is published online ([[test-pcs]]).

Guard: [[secrets-and-signing]].

## History

Entries of the [[decision-log]] that shaped this note.

| Date | Decision |
|---|---|
| 2026-10-04 | Package signing: two-level key (primary offline with the owner, expiring signing subkey for owner + second developer), dedicated project e-mail ([[distribution-and-updates]]). |
| 2026-10-04 | Signing key created (primary `B3BD F4E3 E477 2D3F 7E86 1A87 8D02 23BC EE51 456E`, `owneet@proton.me`). Key holders sign with their passphrase; development builds may be unsigned; distributed builds must be signed ([[distribution-and-updates]]). |
| 2026-10-13 | **Test PCs are installed**, not run from a stick: a tester installer (step 4.2a, boot entry "Install OwneetOS (testers)") and updates from a USB stick (step 4.2b: the `owneet-updates` folder on the OWNEETLOG stick, applied automatically at boot and from Settings → System), before step 4.3. Nothing is published online. Only systems installed by the tester installer accept unsigned OwneetOS packages, and only from that stick (option b). Test PC: "FrankenPC" (i7-6700, 16 GB, 96 GB SSD + 2 TB HDD, GTX 1660 Super); the NiPoGi stays a live-stick test PC. |
| 2026-10-28 | CI signing (step 7.2): the subkey exported with its passphrase in one secret, the passphrase in another, both in the GitHub environment `release` that needs an author's approval. |
| 2026-11-03 | The public half of the key is published on the website as `owneetos.org/owneetos.asc`, for users checking the ISO's signature ([[website]], [[step-7.3-user-guide]]). |
| 2026-12-08 | The CI secret's subkey exported from the USB stick's secret key in a temporary GnuPG home in RAM on the owner's PC, removed right after; the second developer's lost copy needs no revocation (nobody else can have it). |
| 2026-12-08 | **New signing key before v0.1.0**: the old key's passphrase is lost; its fingerprints replace the old ones everywhere (keyring, user guide and its PDFs, website, demo, vault); passphrases also on paper and in the password manager. |
