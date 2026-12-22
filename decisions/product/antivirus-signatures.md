---
type: decision
description: "The file manager's antivirus (ClamAV): scanning on demand only, its signatures downloaded at the first use, updated before each scan when online, never in the ISO."
area: product
status: active
decided: 2026-12-22
updated: 2026-12-22
tags: [decision, product, files, antivirus]
---
# Antivirus signatures

The antivirus of [[step-7.16-file-manager-completed]] (ClamAV) and its signature database (owner, 2026-12-22):

- **Scanning on demand only:** no scanning service always running.
- **The signatures are downloaded the first time the user uses the antivirus**, not at install.
- **They are updated before each scan when the console is online**; offline, the scan uses the last signatures
  downloaded.
- **They are never bundled in the ISO.**

## Why

- ClamAV's always-running service keeps the signatures in RAM, about 1 GB: against [[product-invariants]] (no
  bloat, idle RAM under 500 MB, [[hard-constraints]] C1).
- The signatures are hundreds of MB and change every day. Bundled in the ISO they would make it larger, be out of date
  from the first boot, and their licence would need checking first ([[legal]]).
- Downloading them only at the first use keeps the room on the disk for those who never use the antivirus; updating
  before a scan keeps them current without anything running in the background.

## Creates

- Guards: none.
- Best practices: none.
- Steps: [[step-7.16-file-manager-completed]].

## History

| Date | Decision |
|---|---|
| 2026-12-22 | Scanning on demand; signatures downloaded at the first use, updated before each scan when online, the last ones used offline, never in the ISO (owner). |
