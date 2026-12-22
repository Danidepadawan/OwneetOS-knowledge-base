---
type: step
description: "The command legend (the buttons' guide shown inside an app) for every feature that lacks one, emulation first, on one shared design for coherence."
phase: "[[phase-7-updates-and-first-release]]"
step: "7.18"
status: todo
tags: [step, phase-7]
---
# 7.18 The command legend everywhere *(added 2026-12-22)*

Up: [[phase-7-updates-and-first-release]] · Status: **todo** · Jira: `SCRUM-16`

- **Deliverables (owner, 2026-12-22):** the command legend that the web apps and the player show with a dedicated
  button ([[step-5.6a-command-legend]], [[owneetd-api-legend]]) is given to every feature that lacks one, emulation
  first; one shared design for all of them ("more coherence in the architecture").
- **To agree before the work, against the guards and the decisions:**
  - Today the legend opens with **View** in web apps and the player only; on the console's own screens View is
    reserved, and **games have no legend** ([[controller-input-map]], 2026-11-18). Any new use of a button is added to
    the [[controller-input-map]] with the owner first ([[collaboration]]).
  - **While a game or an app runs, the console intercepts no input but Guide** ([[product-invariants]]): in the
    emulation program (a native program, not a web page) View cannot be taken by the console; its legend would have
    to open another way, for example from Guide's quick menu.
  - The list of features that lack a legend (to make from the interface with the owner).
- **Demo before code:** mockup and interactive demo first ([[demo-before-code]]).
- **Done when:** (to be agreed with the owner when the step is planned)
- **Outcome:**
