---
type: meta
description: "Everything left before the first release (v0.1.0): the owner's open reports, agreed work not built, put-off tests and the roadmap steps not done, at a glance and then in detail. Read it at the start of a session; update it in the same change as any report or fix."
tags: [wave, open-items]
---
# Wave 1 — open items

What separates OwneetOS from its first release: the owner's reports and agreed work that are not
done yet, so that none is lost (owner, 2026-11-09: "do not lose track of the others"), and the
roadmap steps left. **Every report of the owner goes here at once**, in the same change that
records it in its step note; an item leaves this list only when the owner has confirmed it (or
dropped it): it then moves, with its whole history and its number, to [[closed-items]] (owner,
2026-11-13). The table at the top is kept in step with the details below. Order of work: the
owner's.

## At a glance

### Waits for the owner: a test, a look or an approval

| # | What | Where it stands |
|---|---|---|

### Waits for the owner's decision

| # | What | Where it stands |
|---|---|---|

### To build or prepare (assistant)

| # | What | Where it stands |
|---|---|---|
| 30 | Step 4.9: an emulator starts its game but does not read the controller | Cause found: its own first settings are for a keyboard. Demo 4.9c approved, built: owneet-frontend 0.43.0, to test |
| 31 | Step 4.9: an emulator does not start its game, perhaps a wrong setting | Our rule gave it the wrong folder: built, owneet-frontend 0.43.0, to test; the closing stays as it is |
| 32 | Step 4.9: the user's own emulators are too little intuitive, not plug and play | Way B: demo 4.9d approved and built (owneet-frontend 0.44.0, owneetd 0.28.1, four cards out of git), on OWNEETLOG: to test |
| 33 | Step 4.9: no sound in three emulators; one not full screen, its textures flicker | Full screen asked (0.44.2); the sound: the test log now records the streams (owneet-base 0.0.89), next test |
| 34 | Step 4.9: fourth test, twelve emulators: sound, controller, bars, starts | Sixth test (2026-11-27): sound in every emulator; another game of E3's console does not flicker. E10 starts and is heard, its controls not read (no card): to propose |
| 35 | A console game started while Steam is open: Steam comes in front and takes A (it started the last Steam game, twice) | owneetd 0.29.1 works in the owner's test (2026-11-27): to confirm |
| 36 | While Steam is open behind the console, the controller does not work in a web app (only the pointer) | Cause found (the page read Steam's virtual controller); fixed: owneet-base 0.0.94, to test |

### Others

| # | What | Where it stands |
|---|---|---|

### Roadmap steps left before the first release

| Step | What | Status |
|---|---|---|
| [[step-4.9-the-users-own-emulators\|4.9]] | The user's own emulators (owner, 2026-11-25: the user brings everything; built 2026-11-25, owneet-frontend 0.42.0 and owneetd 0.28.0: waits for the test on the FrankenPC) | in-progress |
| [[step-5.0.1-optional-gaming-apps\|5.0.1]] | Gaming programs as optional apps: the emulation program built and tested (2026-11-27); Steam's part later | in-progress |
| [[step-7.3-user-guide\|7.3]] | User guide | in-progress |
| [[step-7.4-hardware-testing-and-v0.1.0\|7.4]] | Hardware testing and v0.1.0 | todo |
| [[step-7.5-legal-review-before-the-public-launch\|7.5]] | Legal review before the public launch | in-progress |
| [[step-7.8k-website-more-languages\|7.8k]] | Website in German, French and Spanish | in-progress |
| [[step-7.8l-website-download-link\|7.8l]] | Website download link (at the release) | todo |
| [[step-7.9-console-more-languages\|7.9]] | Console in German, French and Spanish | in-progress |
| [[step-7.10-donations-choice\|7.10]] | The choice on donations | needs-decision |
| [[step-7.11-sourceforge-project\|7.11]] | SourceForge project | todo |

The steps' status is kept in their own notes; this table follows them. What moved to the next wave is in [[wave-2]],
never here.

## The owner's reports, in detail


30. **An emulator of the user's starts its game but does not read the controller** (owner, 2026-11-25, first test of step 4.9 with
   three emulators; one works perfectly). "The matter of the inputs to remap is not a small one." Log read (2026-11-25): the emulator was started well and its game
   was on the screen; with no settings of the user's, its own source maps the first controller to the keyboard (the emulator of item
   31 maps none). The working one recognises the controller by itself. The assistant had taken the pointer's going off at a second
   window for a hindrance: **it was not, the pointer did its work (owner, 2026-11-25)**: its rule stays as it is. Agreed
   (owner, 2026-11-25): the notice before an emulator's first start says where the controller is set, and can open the emulator.
   Demo `4.9c-first-start-of-an-emulator` approved (owner, 2026-11-25), built: owneet-frontend 0.43.0.
31. **An emulator of the user's does not start the game**, "perhaps a wrong setting" (owner, 2026-11-25, same test). Log and the emulator's source read (2026-11-25): the game's folder holds a text file
   and one folder, the game is in the latter; our rule gave the outer folder, where the emulator looks for the game's program in
   fixed places only and does not find it. **Built (owner's OK, 2026-11-25): owneet-frontend 0.42.1:** a single folder with
   the game's name is looked into, one with another name is asked about once; tiny files beside folders that hold a big one
   do not stand for the game ([[users-own-emulators-design]]). To test. Whether other settings are missing too is not known until it is given the right folder. Remarks of the same log:
   (a) two emulators closed from the console did not end in 10 s and were killed, a save could be lost: one, in its own
   source, answers the request to close with a question on the screen (by default), which nobody could see; the other's
   library takes the request, and the emulator does not read what it makes of it; asked as a window is closed, it ends by itself (its
   source). The change is proposed to the owner;
   (b) an emulator built for another kind of processor is listed as any other, and cannot start: demo 4.9c approved, built: owneet-frontend 0.43.0;
   (c) an emulator asked for a higher limit of locked memory than the system gives.
   **The owner (2026-11-25): stop, nothing that damages what is built so far.** Asked: on what the console decides whether to ask the
   user; how many of these problems one program for many consoles would solve. Nothing more is built until the owner chooses. Of
   owneet-frontend 0.42.1 (not on OWNEETLOG) two points change what starts today, found by the assistant: a folder with one folder of
   another name is asked about (it was given as it is); tiny files beside big folders give the folder (the file was given),
   and some emulators want that very file. To correct or take back, the owner's choice.
   **Chosen (owner, 2026-11-25):** corrected, so that what starts today stays identical: only a single folder with the game's own name is
   looked into, and what to start is asked once when that has files and folders side by side; the rest as before 0.42.1
   (owneet-frontend 0.43.0). The closing stays as it is, until a test shows that a save is lost.

32. **The user's own emulators are too little intuitive** (owner, 2026-11-25, second test of step 4.9): "Owneet was made to be plug and play".
   One asks for its system files, one for its controller (not clear how, nor whether it works), one starts but asks to create a
   profile and it is not clear how. Solutions asked: researched and proposed (2026-11-25): A as today, B the console recognises some emulators and
   prepares them, C one program for many consoles. **B chosen (owner, 2026-11-26)**, names in the code only after the legal review,
   a fourth emulator added by the owner. The fourth one did not read the controller either (owner, 2026-11-26): its source binds only the
   stick and the directions by itself; and an emulator makes its own settings at its first start, so "only where it has none"
   would never act on a console where it ran once. **Built:** owneet-frontend 0.44.1, the controller's own button numbers in the
   cards, the emulator's untouched first settings replaced (never the user's). Not tested yet: the wrong processor
   (next test), moving a console with its original removed (the owner makes a backup first).

33. **Third test of the user's own emulators** (owner, 2026-11-26, owneet-frontend 0.44.1): one starts with its profile made and reads the
   controller, but its window is not full screen (a toolbar at the top), its textures flicker (loaded at times, at times not) and
   there is no sound; two more start with **no sound**; the one for another kind of processor is said as it should. One system
   file not copied yet (the owner gets it). Log read (2026-11-26): the screenshots show the emulator's own menu bar at the top
   (it was not asked for full screen: its card now asks, owneet-frontend 0.44.2). The sound: one emulator says its sound
   driver started; none of the three was ever silenced behind the home screen, as a stream of theirs would have been (on
   2026-11-25 one was): which streams they play, and where to, is not in the log. **The test log now records the outputs and
   the playing streams with their programs** (owneet-base 0.0.89), to see it at the next test. The flickering: nothing in the log,
   to research. The disk listing (taken before the emulators ran): nothing unusual.
   The owner (2026-11-26): the controller works in the two that did not read it before; the system file is now copied;
   more emulators added by the owner for the next test.

34. **Fourth test of the user's own emulators** (owner, 2026-11-26, evening; twelve emulators, numbered E1-E12 in the private research note,
   four of them recognised by a card). A Steam game: sound works. The recognised ones: three full screen with the controller but
   **no sound** (E1, E2, E3); one starts, full screen, with sound, but **does not read the controller** (E4, its system file now
   installed). The others, without a card: one works fully by itself (E8); two start with sound but show a bar or two and read
   **only the pointer, as touch** (E6, E9); two **do not start** (E7, E10); one says **a file is missing** (E5); two **need setting
   up** (E11, E12). Log read (2026-11-26): the three silent ones never played a stream the console could see (the ones with
   sound did); the cause is in how they are built, to be looked into. The one without controller: its emulator had made an
   **empty** controller file at its first start, which the console took for the user's own. Two that do not start say a system
   file is missing; one stops on a setting that asks for a Bluetooth adapter of its own. Two show their menu bars and bind no
   controller (no card yet).
   The owner (2026-11-27): the fixes in the proposed order (first the empty controller file, the two cards and a longer sound
   section in the test log; then the sound; then a demo for system files with several names and the card of E12); the silent
   ones may be inspected in the builder VM; the Bluetooth setting of E10 was probably turned on by the owner.
   Built (2026-11-27): owneet-frontend 0.45.0 (the empty file, two more cards), owneet-base 0.0.90 (the sound in the test
   log). The silent ones unpacked in the builder VM, not run: what they need for sound is all there; the next log says more.
   The update stick could not be made at first (the Arch archive timed out); made at the second retry (34 packages).
   **Fifth test** (owner, 2026-11-27, owneet-frontend 0.46.0, owneetd 0.29.0, owneet-base 0.0.91): E4 now reads the controller and
   works; E6 works fully (full screen, controller, the pointer as touch); E9 too, but **without sound now** (it had sound in the
   fourth test); E1, E2, E3 still **no sound**, E1 opened by itself and its game started from its own menu too; **E8 has no
   sound now** (it had it); E10: the owner did not find the setting, so he did not change it: it is the emulator's own (to
   research); E3's textures still flicker. Moving a console works, nothing lost; the pointer's card says the right text. The
   emulation app works fully ([[step-5.0.1-optional-gaming-apps]]).
   Log read (2026-11-27): every silent emulator played a running stream to the HDMI output; owneetd silenced only the ones
   heard, never the silent ones, already muted at start. **Cause:** WirePlumber remembers a program's mute and gives it back at
   its next start; the console mutes a game behind the home screen and it is mostly closed from there
   ([[program-silent-after-closing-from-the-home-screen]]). Reproduced and fixed in the builder VM. **Built:** owneet-hardware
   0.0.7 (WirePlumber no longer gives back a program's volume and mute), owneet-base 0.0.92 (each stream's mute in the test log).
   The two heard in this test (E4, E6) were closed muted: without the fix they would be silent next time.
   Researched (2026-11-27, owner: first these two, then one stick): **E10** stops because its emulator's Bluetooth
   passthrough is on: off by default in its source, turned on by nothing but its own controller window (the option is greyed
   while a game runs); on the console it can never work (the adapter belongs to the system's Bluetooth, the console user may
   not open it). A card could turn it off, but cards never touch the user's own settings ([[users-own-emulators]]): asked.
   **E3's flickering:** the emulator's compatibility report of that game says it needs the stricter occlusion-query mode
   (default "fast") against flickering geometry. The emulator takes it for one game (its own per-game file, by the game's id)
   or for all (a start option); a fix for one game would name it in the console, which the rules forbid; for all, a global
   change with a cost in speed not known: asked.
   **Chosen (owner, 2026-11-27):** the card does not touch the Bluetooth setting: the owner turns it off in the emulator's own
   controller window (steps given); for the flickering nothing changes, another game of that console is tried. Update stick made
   (2026-11-27, 98 packages checked): to test with the numbered list.
   **Sixth test** (owner, 2026-11-27, owneet-hardware 0.0.7): every emulator is heard, also after the home screen and after
   closing from there and starting again; the one opened by itself too. Another game of E3's console starts, does not flicker
   and is heard: the flickering was that game's. E10: started twice, Steam's last game came instead (item 35). The interface
   sounds, the volume, the emulation app: as before. A Steam game: at its start it needed the pointer (mouse and keyboard),
   then the controller worked again. A web app: heard, but the controller only as the pointer (item 36). The player not
   tried yet (the owner loads files first).

35. **A console game started while Steam is open brings Steam in front** (owner, 2026-11-27, sixth test): starting E10's game
   twice (from the library, then the emulator by itself) started Steam's last game instead. Steam was open behind the console
   since a Steam game had ended. Log read (2026-11-27): one second after the console's game was started, Steam's controller log
   activates the layout of its own window (app 769): gamescope had given Steam's window the focus; the next A reached Steam's
   page of that game, on "Play". A console game is shown alone, without the home screen behind it, so that gamescope keeps its
   last picture between its windows (2026-11-09, [[step-4.5-windows-games-proton]]); until the game's first window nothing in the
   list has a window, and with Steam open gamescope falls back on Steam's window (hypothesis: gamescope's own choice, not
   logged). Not from the changes of 2026-11-27 (sound, test log, Guide over the emulation program).
   **Approved (owner, 2026-11-27) and built: owneetd 0.29.1:** until its first window a console game has the home screen behind
   it; at its first window it goes alone, as before (`front`, `checkWindows`; `programEnded` counts both as "in front"). Go tests
   pass (race detector on the apps). To test.

36. **The controller does not work in a web app while Steam is open** (owner, 2026-11-27, sixth test): in the video app only the
   pointer worked. Log read (2026-11-27): from the moment the Steam game ended (16:56:54) and the console came in front, Steam's
   controller log activates its desktop layout (app 413080) for the controller, which Steam turns into a mouse and keys while no
   Steam window is in front; Steam reads the controllers itself (Steam Input on for every controller, [[steam-integration]]).
   **Researched (2026-11-27), three hypotheses ruled out:** (1) Steam's desktop layout sends keys and mouse: no, it is Steam's
   empty layout (`controller_base/empty.vdf`, its console log); (2) Brave reads Steam's virtual controller instead of the real
   one: no, Brave knows no layout for it (vendor 28de, product 11ff) and the extension takes the first one with the standard
   layout, the real controller (Chromium's lists of controllers); (3) Steam's window keeps the input with its
   `STEAM_INPUT_FOCUS = 1` (seen on it from 16:48 on): no, gamescope reads it only for Steam's overlay window or for the window
   in front (its source). Still possible: which window has the keyboard focus while the web app is in front (the extension
   reads the controller only while its page has the focus; a click of the pointer gives it). The probe's snapshots (every
   ~20 s) never caught the web app in front. Asked the owner: whether the controller came back after a click in it, and whether
   it worked in the same app this morning after the Steam game.
   The owner (2026-11-27): a click did not bring the controller back; this morning it worked after a Steam game, Steam open; after
   a restart the app works perfectly: not the app. So the focus is ruled out too. **Built (2026-11-27):** the extension tells
   owneet-bridge what the page sees of the controllers (the pads, whether their data flows, the page's focus, its own pauses for
   the keyboard and the legend, whether its frame loop runs), only when it changes, and the bridge writes it in the journal;
   owneet-base 0.0.93: the test log lists each controller's devices and the programs that hold them. Update stick made
   (2026-11-27, with owneetd 0.29.1, 66 packages checked): the targeted test.
   **Targeted test (owner, 2026-11-27):** with Steam open behind the console, the controller did nothing in the web app again.
   **Cause found** in the page's log: with Steam closed it sees one controller, the real one, its data flowing; with Steam open
   it sees two, first Steam's virtual controller ("Microsoft X-Box 360 pad 0", vendor 28de, product 11ff) **in the standard
   layout**, never giving anything, then the real one with its data flowing. The extension took the first one in the standard
   layout: Steam's. Hypothesis (2) above was ruled out wrongly: Chromium's lists did not match what Brave reports here.
   **Built:** owneet-base 0.0.94: the page never reads Steam's virtual controller while another one is there
   (`OwneetPad.choose`, tested). The console's interface and the emulators read the controllers through SDL and worked with
   Steam open (hypothesis, not checked in SDL's source: SDL leaves Steam's virtual controller out by itself). To test.
   The same test, item 35: E10's game started with Steam open behind the console, and Steam did not come in front (its
   controller log: its own window's layout never activated).
   E10 (the same test): with the emulator's Bluetooth setting turned off by the owner, its game starts and is heard, but its
   controls are not read: no card sets the emulated remote of that console (its emulator's own first settings are for a
   keyboard and a mouse). A card for it: to propose to the owner.

## Decided, not built yet

Nothing at the moment.
