---
type: known-solution
description: "Printing a page to PDF with the PC's Chromium (--headless --print-to-pdf) creates ~/.config/chromium/Crash Reports even with --user-data-dir inside the project: a file outside the project folder. Remove it after, or render in the builder VM."
status: solved
seen: 2026-12-08
updated: 2026-12-08
tags: [known-solution, host-safety, pdf]
---
# Chromium in headless mode writes in the home

## Symptom

After `chromium --headless --user-data-dir=<a folder in the project> --print-to-pdf=... file://...` on the PC, a new
folder `~/.config/chromium/` exists, with only `Crash Reports/settings.dat` (40 bytes) and empty sub-folders.

## Cause

Linux Mint's Chromium (a wrapper script) sets up its crash reporter's folder in the default place before it reads
`--user-data-dir`. The guard [[host-safety]] keeps every file inside the project folder.

## Solution

Removed right after (2026-12-08, it was born at the run: `stat -c %w`). When a PDF is made on the PC with Chromium,
point `HOME`, `XDG_CONFIG_HOME` and `XDG_CACHE_HOME` at a temporary folder inside the project for that run (and
remove the folder after): the second run of 2026-12-08 left nothing in the home. Still check `~/.config/chromium`
before and after, and remove it if the run created it. Documents of the project itself
are made in the builder VM (WeasyPrint, as `tools/user-guide`).

## How we found it

`ls -ld ~/.config/chromium` after the print showed it modified at the minute of the run; `stat -c %w` gave its birth at
the same second; `find` showed nothing but the crash reporter's settings.

## Watch out

Any browser run on the PC (Brave, Chromium) may create its folders in the home: give it a profile in the project and
check the home afterwards.
