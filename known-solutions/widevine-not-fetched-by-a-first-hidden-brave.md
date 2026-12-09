---
type: known-solution
description: "A web app's first opening says \"Google Widevine could not be downloaded\" after 60 s, then works at the second try in about 20 s: a new profile's first hidden Brave may never fetch Widevine; a second Brave in the same profile does."
status: open
seen: 2026-12-06
updated: 2026-12-09
tags: [known-solution, brave, widevine, webapps]
---
# Widevine not fetched by a new profile's first hidden Brave

## Symptom

YouTube's first opening: "Google Widevine could not be downloaded" ([[open-items]] 59); owneetd: `web app's first
opening: Widevine not downloaded ... Widevine was not downloaded in time`. At the second try: `web app got Widevine
before its first opening ... took=18s`. Seen on the NiPoGi (live) and in the test VM (2026-12-06); in October the
first try took 20 s.

## Cause

owneetd gets Widevine before a web app's first opening with a hidden Brave (`--headless=new
--component-updater=fast-update`) until `WidevineCdm/latest-component-updated-widevine-cdm` appears
(`daemon/internal/catalog/widevine.go`). A new profile's first Brave sometimes registers and fetches Brave's other
components within seconds but never Widevine: in the test VM nothing in 240 s, three times in a row, then 19 s at
another start. A second Brave in the same profile, after a clean stop, fetches it in 18-21 s. Why the first Brave
does not (likely Widevine registered only after the first component check, then waiting for the next one) is Brave's
inside.

## Solution

`owneetd` 0.31.4 (commit `3beed48`): `fetchWidevine` stops the first hidden Brave cleanly after 25 s and starts it
once more in the same profile, within the same 60 s limit (owner, 2026-10-19). Test VM: Widevine in 19 s.

## How we found it

In the test VM, live, a script ran the hidden Brave as owneetd does with a fresh profile and timed the hint file:
240 s with nothing (with or without owneetd's seed); a first run of 20 s, SIGTERM, then a second run: Widevine in
21 s; a first run of 8 s was too short (nothing in 120 s after it).

## Seen again (2026-12-09, open)

FrankenPC, live from the release ISO (`owneetd` 0.31.6, with the fix above), Wi-Fi: Widevine not downloaded at the
first two tries, downloaded at the third ([[open-items]] 64). No log (the release ISO has no test log): the cause is not
known yet.

## Watch out

If the first opening still fails, look at owneetd's `took=` on the next try and at the profile's `WidevineCdm`
folder (empty: not fetched). A slow network may need more than 60 s: that limit is the owner's decision.
