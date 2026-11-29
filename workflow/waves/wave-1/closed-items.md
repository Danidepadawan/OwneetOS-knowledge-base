

43. **Videos and music copied from a USB stick** (owner, 2026-11-28; demo 6.6f approved the same day). **Built: owneetd 0.30.0,
   owneet-frontend 0.48.6** (2026-11-29): owneetd copies a disk's videos and music folders as its "Other" (the "kept folders":
   staging copy, check, files merged into the destination's folder of the same kind, a new one named in the console's
   language); the interface lists them in the USB disk's window and in "What to copy?", one question for the same names of all
   the folders, the Videos and Music pages read again after the copy. Go and C++ tests; preview `media-folders-copy.txt`.
   **Works in the owner's test** (2026-11-29): videos and music copied from DATA, one question for the same names; a game copied
   from a stick as before. **Closed** (2026-11-29, owner).

44. **Removing a disk safely** (owner, 2026-11-28; demo 6.12 approved the same day). **Built: owneet-base 0.0.95, owneetd
   0.30.0, owneet-frontend 0.48.6** (2026-11-29): Settings → Advanced → "Remove a disk safely"; owneetd starts the root unit
   `owneet-eject@<kernel name>.service` (polkit: the console user, start only), which unmounts the USB disk without force
   (`owneet-mount eject`) and waits for its end; the notice "You can unplug …"; no "disk unplugged" notice for it. Not in the
   demo, said to the owner: when something else still uses the disk (e.g. a video playing from it) it stays mounted and a
   toast says "… cannot be removed now: something is still using it". Go tests; preview `remove-disk.txt`.
   **Owner's test** (2026-11-29): the row, the list (DATA only, not the internal disks), the notice, the disk back when plugged in
   again, "No disk to remove" without a stick: work. Put off: a disk in use (a video playing from it). The toast: asked, no
   answer yet.
   **Works in the owner's test** (2026-11-29): a disk in use (a video playing from it) stays, with the toast; the owner found it
   correct. **Closed** (2026-11-29, owner).

45. **Closing an app from the Apps section** (owner, 2026-11-29): "add the possibility to close the app from the apps page too"
   (today an open app is closed from the home screen). Recorded only: the owner said not to start it now. **Then (owner,
   2026-11-29): build it now.** It changes an approved screen: **demo 5.7d** (`design/demos/5.7d-apps-close-app.html`): Menu
   on the open app's tile offers Resume (selected), Close, Remove; Close asks first as the home's Close, the selection then on
   its tile. **The owner (2026-11-29):** "OK, but add the option (with the Options prompt) in the Apps section too"; asked
   where: **both**: every open app (web apps, the emulation program, Steam, Videos / Music while the player plays) shows
   Options on its tile, and the home's card of the open app too. **Demo 5.7d redone:** Menu offers Resume, Close and, for a
   web app, Remove. To approve; Menu on the home's card is a new binding, written in [[controller-input-map]] before the code.
   **Approved (owner, 2026-11-29). Built: owneet-frontend 0.48.8:** Menu on the open app's tile (Apps section and home) and on
   the home's card: Resume (only where Resume exists, the gamescope session), Close (the player at once, a web app or the
   emulation program with its question, as the card's Close), Remove for a catalogue app (while it is open: "… is open: close it
   first"); Steam's tile while Steam runs: Open, Close (Steam may run hidden, so "Open", the label of its A, rather than the
   demo's "Resume"). Written first in [[controller-input-map]]. Preview `open-app-options.txt`.
   **Works in the owner's test** (2026-11-29): the card's and the tiles' options, Close for a web app, the player, the emulation
   program, Steam's Open and Close. **Closed** (2026-11-29, owner).

46. **The library keeps a removed disk's games** (owner, 2026-11-29, during test 15): "once the disk is removed safely, the list of
   games does not update: the ones on the external disk still seem to be there".
   **Cause** (log of 2026-11-29 11:03): the disk was unmounted, but the interface did not read the games again: to leave out
   the "disk unplugged" notice for a removed disk (item 44), the disk was left out of the disks gone, and with it the reading.
   **Fixed: owneet-frontend 0.48.7:** a removed disk counts as gone (its games read again, a window about one of them closed),
   only its notice is left out. Preview `remove-disk.txt`: the library without the removed disks' games, only the two notices
   "You can unplug". The disk listings of that test: no files left behind (no staging folder).
   **Works in the owner's test** (2026-11-29, owneet-frontend 0.48.8): the removed disk's games leave the library, only the
   notice "You can unplug". **Closed** (2026-11-29, owner).
