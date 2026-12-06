---
type: known-solution
description: "The start-up animation shows the slogan but not the logo, on some PCs and not others, with no error: a QML Canvas drops paints asked before it is available and paints by itself then only if visible."
status: solved
seen: 2026-12-04
updated: 2026-12-06
tags: [known-solution, frontend, qml, canvas]
---
# The start-up logo stays blank: a Canvas never painted

## Symptom

At the start-up animation the slogan's three words appear, the logo above them does not ([[open-items]] 56,
[[closed-items]] 54). Seen on the NiPoGi (AMD, live) at every start, once on FrankenPC (Intel) and not again; never in
the test VM. No error in the journal; the animation runs to its end. The logo in the top bar shows.

## Cause

The logo is a QML `Canvas` (`Logo.qml`) that asked for a paint only when its width or colours changed. In Qt 5.15 a
Canvas ignores `requestPaint()` until it is `available` (the scene graph ready for it); when it becomes available it
paints by itself **only if it is visible at that moment**. The animation's logo is made while the animation is still
hidden (`visible: false` until `show()`), so whether it ever got painted depended on which came first, the scene
graph or `show()`: a race, different on each PC.

## Solution

`owneet-frontend` 0.49.3 (commit `a125654`): `Logo.qml` asks for a paint when it becomes available, when it becomes
visible and when its size changes. The interface logs "The start-up logo is drawn" (`Intro.qml`) the first time the
animation's logo is painted, so a test log shows it.

## How we found it

The logs showed nothing wrong, and the item could not be reproduced on demand ([[closed-items]] 54). Reading the code:
the only paints came from `onWidthChanged`, set once while the item was hidden; Qt's Canvas drops paints made before
it is available. The new log line confirmed the paint in the test VM.

## Watch out

Any other `Canvas` made inside something hidden needs the same repaints. If the logo is missing again, look for
"The start-up logo is drawn" in the journal: present means painted (the cause is elsewhere, e.g. opacity).
