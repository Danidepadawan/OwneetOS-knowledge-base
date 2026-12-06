---
type: known-solution
description: "On a live system every install fails at once (\"Steam was not installed\", a web app not installed) and the journal is full of SQUASHFS errors and I/O errors on loop0: the OwneetOS USB stick was disconnected for a moment, often by plugging another USB device into the same hub."
status: solved
seen: 2026-12-04
updated: 2026-12-06
tags: [known-solution, testing, live, usb]
---
# The live system loses its USB stick during a session

## Symptom

On the NiPoGi, live from the test ISO (7.4b test 3, 2026-12-04): installing Steam and a web app failed at once,
about 0.3 s after A on "Install" ("Steam was not installed", "YouTube was not installed"), again at every try. The
journal: `optional app failed ... state=failed` from owneetd, and thousands of kernel lines
`I/O error, dev loop0` and `SQUASHFS error: Unable to read fragment cache entry`. The console itself kept running
(what it had already read stays in memory).

## Cause

A live system reads its programs from the image on the USB stick (`airootfs.sfs`, through `loop0`; the ISO boots
with `copytoram=n`, [[boot-experience]]). The stick was disconnected and connected again
(`usb 3-4.1: USB disconnect`, `Cannot enable. Maybe the USB cable is bad?`, then the same stick back under a new
name): `loop0` stays tied to the old device, so every file not read yet can no longer be read. The stick sat on the
same USB hub as a Bluetooth adapter, a wireless receiver and the OWNEETLOG stick; the disconnection came while a
Bluetooth adapter was being plugged into that hub. The stick itself was fine: on the developer's PC its image
matched its checksum (`sha512sum -c airootfs.sha512`).

## Solution

Nothing in OwneetOS: a live system cannot outlive its stick. For tests from a stick: plug every USB device in
(adapters, receivers) **before** power-on, the OwneetOS stick if possible straight into the PC rather than a hub,
and plug nothing in or out during the session except the OWNEETLOG stick once Linux runs (see Watch out).

## How we found it

The OWNEETLOG stick's journal: the first `I/O error, dev loop0` came seconds after `usb 3-4.1: USB disconnect`;
the kernel's USB lines (`grep -E "kernel: usb [0-9]-"`) showed the stick, the Bluetooth adapter and the receiver on
one GenesysLogic USB 2.1 hub, and the adapter appearing right after the stick's disconnection.

## Watch out

- "Steam was not installed" at once on a live system has a second cause, with the stick fine: no pacman keyring on the
  live system (`Public keyring not found` in the journal, [[open-items]] 58, 2026-12-06). Look for SQUASHFS errors
  before blaming the stick.

- The two test sticks are the same model, so the PC's boot menu names both "UEFI: VendorCo ProductCode…": with
  both plugged in it may start the OWNEETLOG stick, which cannot start (the screen only redraws). Start with the
  OwneetOS stick alone.
- Plugging the OWNEETLOG stick in while OwneetOS's own boot menu (systemd-boot) is shown made the PC lose the
  OwneetOS stick too: systemd-boot said "Failed to ... random seed ... Volume corrupted" and the PC went back to its
  boot menu after 5 s (the stick's files were intact). Plug it in once the start-up animation shows: the test log
  waits a minute for it.
