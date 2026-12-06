---
type: known-solution
description: "In a web app (YouTube) the controller does nothing at all, not even B's \"Close YouTube?\", while it works everywhere else: Brave gave the page no Nintendo Switch Pro Controller over Bluetooth (pads=[] in the test log), though it held its HID device. Fixed by taking the controller from owneetd."
status: solved
seen: 2026-12-06
updated: 2026-12-07
tags: [known-solution, extension, controllers, brave, bluetooth]
---
# Brave gives the page no Nintendo controller

## Symptom

On the NiPoGi (live, 7.4b, [[open-items]] 60): inside YouTube the controller did nothing, on YouTube's "Get started"
page and after it: no move of the D-pad, no A, and B did not ask "Close YouTube?". The same controller worked in the
console, in Steam and as the pointer ("Resume with the pointer" played a video). Not reproduced in the test VM, whose
virtual controller is Xbox-style. The controller: a Nintendo Switch Pro Controller over Bluetooth (kernel driver
`hid-nintendo`).

## Cause

The extension read the Gamepad API, and Brave reported no controller to the page: the test log's line "the page's
controllers" said `visible=true focus=true … pads=[]` the whole time YouTube was open, so the page had the focus and
nothing to read. Chromium does not read Nintendo controllers through the kernel's input devices but with a driver of
its own over HID; the report showed `/dev/hidraw2 "Pro Controller": brave`, so Brave held the device, and still gave
the page nothing. Why inside Chromium is not known (a web search found no matching report); the kernel's
`hid-nintendo` drives the same controller at the same time.

## Solution

The owner's choice (2026-12-07, [[architecture-stack]]): the web apps take the controller from owneetd, which already
reads every controller through the kernel's input devices and SDL's database (Guide, the pointer). **owneetd 0.31.6**
(`daemon/internal/webpad`) publishes `webapp.pad` while a web app is on screen and the pointer is off; `owneet-bridge`
passes it on; **owneet-base 0.0.99** (the extension) reads it instead of the Gamepad API; `pad.js` is gone
([[extension-design]]). Checked in the test VM (live, cage): YouTube's "Get started" passed with the first A, the D-pad
moves, B asks "Close YouTube?", the test log says `pad=owneetd flow=live`.

## How we found it

The OWNEETLOG-less test log of the seventh start (`out/test-logs/nipogi-20261206-194541`): the journal's lines "the
page's controllers" (the extension's own diagnostics, open item 36) and the report's "controllers: their devices and
who holds them". Earlier guesses (the page without the input focus in gamescope, a press lost before the first) were
ruled out by `focus=true` and an empty list.

## Watch out

- A controller that works in the console and not in a web app: read "the page's controllers" in the journal first;
  since 2026-12-07 it says `pad=owneetd` and whether states flow (`live`) or not (`waiting`: nothing came from owneetd).
- owneetd sends nothing while the pointer is on (one meaning per button) or while the home screen is in front.
