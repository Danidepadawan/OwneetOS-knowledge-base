---
type: decision
description: "The binding meaning of every button on every screen, keyboard fallback, OSK buttons, repeat timing."
area: ux
status: active
decided: 2026-10-03
updated: 2026-11-29
legacy: "PROJECT_RULES.md §9.1"
tags: [decision, ux, input]
---
# Controller input map (global, binding for every screen)

Every screen and component must follow this map. A button may never have two meanings on the same
screen. New bindings are added here (with the owner) before they are implemented.

| Button (Xbox / PlayStation) | Meaning |
|---|---|
| D-pad / left stick | Move selection (spatial navigation) |
| A / ✕ | Confirm / select |
| B / ○ | Back / close. Where there is nothing to go back to (Home, Library, the list of Settings sections): the **quick menu** (power options, controls and features) |
| X / □ | Secondary action on the selected item (e.g. Details, Install) |
| Y / △ | Page-level option (e.g. Sort, Search) |
| LB / RB (L1 / R1) | Switch top-level section (Home, Library, Settings, …) — **reserved, never used for anything else** (except inside the on-screen keyboard, where no section can be switched: its pages of keys) |
| LT / RT (L2 / R2) | Switch filter inside the current page (e.g. Library: All / Installed / Favorites — "Installed" was removed on 2026-10-11 and restored on 2026-10-14, [[game-library]]). There are no sub-tabs: tabs are only the sections on LB / RB |
| Menu / Options | Options menu for the selected item |
| View / Create | **In a web app and in the player: the legend of the app's buttons** (step 5.6a, owner 2026-11-18; see "The command legend" below). On the console's own screens: reserved (screenshots in a later wave, which will then take another gesture) |
| Guide / PS | **Owned by the system daemon**: home / quick menu from anywhere, including in games. Apps and themes must never bind it. Prompt label: "Home". **Exception, Steam** (2026-10-12): while Steam or a Steam game is on screen, a short press is Steam's (its menu; its overlay in games) and **holding it for 1 second** comes back to the console (Steam and the game keep running). **Exception, the emulation program** (owner, 2026-11-27; an optional app, [[optional-apps]]): while one of its games is on screen, **a short press opens its own menu** over the game (saves, options, quit; B closes it), **holding it for 1 second** comes back to the console (the game keeps running). The program never sees Guide: owneetd reads it and asks the program to open its menu (not built yet; that the program takes such a request is to be checked). See [[guide-button]]. On the home screen with nothing to go back to, owneetd tells the interface (`home.requested`): **the interface goes back to its Home section, the windows over its pages closed** (as B or Cancel would; the copy of games goes on behind its window, 6.6e; not during the first start or the installer) (owner, 2026-11-14: Guide did nothing while nothing ran). **The Home prompt shows only while nothing runs**: with a game, a media app or Steam running, Guide goes back to it, and the prompt is left out of the prompt bar (owner, 2026-11-14); **nor on the home screen itself** while no window is over it, where Guide does nothing (owner, 2026-11-17). |
| Right stick | Scrolls the page: fast scroll in long lists and grids, and the content of windows (e.g. Credits and licences) |

**On-screen keyboard** (demo 3.10, approved 2026-10-11; changed 2026-10-13): while it is open, A
types the selected key, X deletes, Y types a space, **LB / RB change the page of keys** (letters,
symbols, accented letters), **LT held = capital letters while it is held** (as on Steam's
keyboard), RT does nothing, Menu = Done, B closes the keyboard; the selection wraps around at
every edge. These meanings hold only inside the keyboard; Guide and the right stick keep theirs.

**Display area** (Settings → Display, [[screens-and-display]]; approved demo 3.9c-display-area,
owner 2026-11-12): while the adjustment is open, **D-pad / left stick left / right** make the area
narrower / wider, **up / down** taller / shorter (held, they repeat with this map's timing), **X** goes
back to the whole screen, **A** confirms, **B** cancels. Guide keeps its meaning.

**Lists that go round:** the library's grid and the Apps page's grid (left / right within a row,
down / up between the last and the first row, [[game-library]], [[step-5.7-apps-page]]) and the
list of Settings' sections (up on the first
section goes to the last, down on the last to the first; owner, 2026-10-16).

**The Apps section** (owner 2026-11-28, demo 5.7b, [[open-items]] 39; it replaces the Apps page of step 5.7, which had no
filters): a top-level section between Library and Settings, so **LB / RB go through four sections** (Home, Library, Apps,
Settings); "All apps" on the home opens it. The same buttons as the home's Apps grid: **A** opens the selected app, or installs
a missing one (its confirmation, then progress on the tile); **Menu** opens its options (Remove; on Steam's tile, close Steam
while it runs); **LT / RT** go through its filters (All, Games, Media, Local, Online), as on the Library; **B** opens the
quick menu ("Menu"), as on the Library and the home; the right stick scrolls; X and Y do nothing. (The demo 5.7b took B back
to Home, a shortcut of the demos; the prompt it shows, "Menu", and "as on the Library" are what was built.)
**The open app's options** (owner 2026-11-29, demo 5.7d, [[open-items]] 45): on the tile of the app that is open (a web app
or the emulation program, or Videos / Music while the player plays), in the Apps section and on the home, and on the home's
card of an open app (its Resume, Close and pointer buttons; not a game's), **Menu** opens its options: Resume (selected),
Close (as the card's Close) and, for a catalogue app, Remove (refused while it is open). On Steam's tile while Steam runs,
Menu opens Steam's options: Open (selected) and Close (the question "Close Steam?").

While a game or app is running, the system intercepts **only** the Guide button; every other input
goes to the game.

**Keyboard fallback** (optional, same meanings): arrows = D-pad, Enter / Space = A, Esc /
Backspace = B, X = X, Y = Y, Q / E = LB / RB, Z / C = LT / RT, M = Menu, Page Up / Page Down =
right stick, **Super (the Windows key) = Guide** (2026-10-15: owned by owneetd like Guide, also while
a game or app runs; for testing and PCs without a controller).

**Inside a web app** (step 5.2, 2026-10-15; the console's extension in Brave,
[[extension-design]]): D-pad / left stick move a ring between the page's targets (spatial
navigation); A presses the target (on a text field: the console's on-screen keyboard); B leaves full
screen, closes the page's open dialog, or goes back a page, and where there is nothing to go back to
asks to close the web app ("Close {name}?"); the right stick scrolls; **View opens or closes the
legend** (below). X, Y, Menu, LB / RB and LT / RT do nothing (sites may get their own meanings in
steps 5.3–5.5). Guide stays owneetd's.

**Inside YouTube** (step 5.3, 2026-10-18; YouTube's TV interface `youtube.com/tv`,
[[extension-design]]): the extension sends the TV interface its own keys and draws no ring
(YouTube draws its selection). D-pad / left stick = arrows (YouTube's selection; held directions
repeat with this map's timing); A = Enter (select; in the player YouTube's own pause / play);
B = Escape (YouTube's back), and where YouTube's back has nothing left (its "Welcome back" account
page, where Escape does nothing) asks to close the web app ("Close YouTube?"); View the legend;
LT / RT, X, Y, Menu and the right stick do nothing (no key of the TV interface seeks by 10 s: seeking is done
with YouTube's own progress bar, 2026-10-19); LB / RB are never used. Guide stays owneetd's. Other pages (e.g. Google's) keep the web-app bindings above.

**Inside Netflix** (step 5.4, 2026-10-22; Netflix's desktop site, its own navigation,
[[extension-design]]): on the **browsing pages** (Home, Series, Films, My list, search results)
D-pad / left stick move from row to row keeping about the same column, with Netflix's top menu
above the first row, and from tile to tile in a row, the row sliding on at the edge of what is
visible; A on a tile opens Netflix's title window and the selection goes into it; the right stick
scrolls the page. In the **title window** the D-pad moves between its buttons (Play / Resume, My
list, rating, the season, the episodes, "More like this"); B closes it and the selection goes back
to its tile. In the **player** any button brings up Netflix's controls and the D-pad moves between
them (back, play / pause, −10 / +10, volume, next episode, episodes, subtitles and audio, speed);
A presses the selected control, and pauses / plays while the controls are hidden; **LT / RT = −10
/ +10 s** (Netflix's own ← / →, repeating with this map's LT / RT timing); B closes an open menu,
otherwise leaves the player. B closes an open dropdown first (the Browse and profile menus, a
title's seasons; owner's test, 2026-10-22). Pages outside Netflix's main screens (start page, sign-in, the email
code, "Who's watching?") keep the web-app bindings above. **Y opens Netflix's search** on the
browsing pages (owner, 2026-10-22); View the legend; X and Menu do nothing; LB / RB are never used; Guide
stays owneetd's.

**Inside Spotify** (step 5.5; Spotify's desktop web player, drawn bigger on a TV, its own
navigation, [[extension-design]]; owner, 2026-10-28 and 2026-10-29): **D-pad / left stick move by
position only**, everywhere in Spotify (the page, the player bar, a menu, a window): the selection
goes to the nearest target in the pressed direction, with no rule of rows or columns; a card, a song
and a Your Library row are one target each; Spotify's sliders (the progress bar, the volume) are
not stops; the page scrolls to the selection. **A plays** the selected card, Your Library row or
song at once (its own play button); on anything else A presses it (a text field: the console's
keyboard). **Menu opens the selected item's page** (the album, playlist, artist or song; owner,
2026-10-29). **B** closes an open menu or window first (Spotify's windows keep the selection inside
them), then the player bar, otherwise goes back a page, and where there is nothing to go back to asks
to close the web app ("Close Spotify?"). **X adds the selected song, album or playlist to the queue**
(Spotify's context menu, "Add to queue"; owner, 2026-10-23). **Y moves the selection to the player
bar** (shuffle, previous, play / pause, next, repeat, lyrics, queue, devices, full screen…) **and Y
or B brings it back** where it was (owner, 2026-10-24). **LT / RT = −5 / +5 s** (Spotify's own
Shift+← / Shift+→, repeating with this map's LT / RT timing; owner, 2026-10-23). **LB / RB do
nothing** (owner, 2026-10-29: everything is reachable by position). The right stick scrolls.
"Install App", "Open in Desktop app" and "Open Miniplayer" are never reached: they open windows the
console cannot show. **R3 (the right stick pressed) folds or opens Spotify's right panel** ("Now
playing view", Spotify's own Alt+Shift+R; owner, 2026-10-29: Spotify opens it when a song starts,
the user closes it; the panel is out of the D-pad's reach). View the legend; L3 does nothing; Guide stays
owneetd's. Pages outside Spotify's
player (sign-in, Facebook / Google / Apple sign-in) keep the web-app bindings above.

**Inside the player** (step 5.6, local videos and music; mpv, which reads the controller itself,
[[local-media]]; owner, 2026-11-04): the same buttons for a video and a song. **A** pauses / plays.
**D-pad left / right = −10 / +10 s**, exact (not to the nearest keyframe), repeating with this
map's direction timing. **LT / RT = the previous / next video or song** (the videos of the same
folder; music: the folder or album that is playing), repeating with this map's LT / RT timing;
**LT goes back to the start first:** in the first 5 s of a video or song (before 0:05) it goes to
the previous one, from 0:05 on to the start of the one playing (owner, 2026-11-04); on the first
one it goes to its start. **Y switches Autoplay** for videos, as Y in the Videos page (the display
says whether it is on; [[local-media]]; owner, 2026-11-11, in place of Menu).
**X = the next audio track** (videos with more than one; it never goes through "no sound").
**Menu = subtitles:** off, then each track in turn (owner, 2026-11-11, in place of Y: Menu is the
options of what is selected or playing, on the page and in the player). What X and Menu choose
becomes the preferred audio and subtitle language of every video (owner, 2026-11-12,
[[local-media]]). **B leaves the player** and
goes back to the list it was opened from (a video's position is saved). Every press shows the
on-screen display for a moment (the title, the progress, the time); D-pad up / down and L3 / R3
only show it, and so do X, Y and Menu for a song. The sticks do nothing (a held stick sends bursts of presses); **View opens or closes the
legend** (below); **LB / RB** are not bound at all. **Guide stays owneetd's:** mpv never binds it (its name in
mpv is `GAMEPAD_MENU`, [[step-5.6-local-videos-and-music]]), and mpv's own default bindings are
off. The keyboard fallback keys have the same meanings; Q / E and the Super key are not bound in
the player. **The Videos and Music pages** keep this map as it stands: Music's two views (by folder,
by artist and album) are the page's filters on LT / RT, and **Y in the Videos page switches
Autoplay** (a page-level option, "Autoplay: On / Off").

**The command legend** (step 5.6a, owner 2026-11-18, [[step-5.6a-command-legend]]): **View**, in a
web app or the player, opens a legend of what each button does there, for the screen the user is on
(e.g. Netflix's browsing pages, its title window or its player; a video or a song in the player). The
app's own integration catches View (the console's extension, the player's script): the console still
intercepts only Guide. **gamescope:** the legend floats over the app, which keeps working under it
(every button but View goes on to the app); **only View closes it**, and Guide closes it on the way
to the home screen (demo 5.6a, approved 2026-11-18). **cage** (one window at a
time): a full-screen page of the console; **B or View closes it**, back to the app. Games get no
legend (the console cannot know their buttons). The console's own buttons stay in the quick menu's
"Controls and features".

The input map is **fixed**: it is not saved in the frontend's settings, so a change reaches every
system. **Held buttons:** a direction repeats after 360 ms, then every 140 ms; LB / RB and LT / RT
repeat after 720 ms, then every 360 ms; analog triggers count as pressed above half their travel
(released below a quarter); every other button acts once per press.

> [!warning] Waiting for the owner's confirmation
> On 2026-10-13, when `main` was merged into `refactor/ai-harness`, the guard [[product-invariants]]
> ("never use LB / RB for anything but switching top-level sections") gained the exception for the
> on-screen keyboard's pages of keys, matching this note. The edit was kept on that branch; guards
> change only with the owner's agreement, so the owner confirms it (or changes it) when reviewing
> the merge, and this box is then removed.

**Controller pointer** ([[step-4.7-controller-pointer]], owner 2026-10-19): for apps and
launchers made for a mouse (e.g. a Steam game's EA app or Ubisoft Connect, a game's start or
options window), **never left on a game** itself. **One case turns it on by itself (owner, 2026-11-19):** a window
of a game's install script that Steam runs before the game's first start (a publisher's installer, made for a mouse,
e.g. the Rockstar Games Launcher's), for every window of that script (its own file windows too) until the script
ends (owneetd 0.25.42). **A second case (owner, 2026-11-25, step 4.9, not built yet):** "Open the emulator" of the user's own
emulators ([[users-own-emulators]]) turns it on by itself, for every window of the emulator until it ends; never when it is
started with a game. While the pointer is on, Proton's Xalia (its own controller navigation for launchers) is paused, so the
same buttons do not act twice (owner, 2026-11-19; owneetd 0.25.44). Otherwise the user turns it on by hand from the console
(Guide, then "Resume with the pointer" on the running game or app: launchers belong to their
game, so it is offered there too), and off the same way; it holds for **one window**: it turns off
by itself when another window takes the screen (e.g. the game after its launcher) and when the
app closes. While it is on:
**left stick** moves the pointer, **D-pad** moves it in small steps, **A** = the mouse's left button, **X** = its
right button, each held down as long as the controller's button is (owner, 2026-11-19: a click with no time between
down and up was never seen by BioShock's menu; holding A drags, as with a real mouse; let go when the pointer goes off
or its window leaves the screen; the keyboard for a text field once A is let go), **right stick** = wheel (scroll), **Y** = type: the console's on-screen keyboard, then the
text goes to the window (a fallback: **A on a text field opens the keyboard by itself**, owner
2026-10-19, when the pointer has the text "I" shape after the click); Guide keeps its meaning. It intercepts nothing: the app still receives
every input (no grab), the pointer only adds a virtual mouse's movements and clicks (owner,
2026-10-19: compatible with the guard [[product-invariants]]).

**Inside the user's own emulators the console recognises** ([[users-own-emulators]], their cards, step 4.9): the console
writes the controller's controls into the emulator's own settings, only where they are the emulator's untouched first ones
(never the user's). The emulated controller gets the same place on the pad as the original's: face buttons A B X Y, the
shoulders and triggers, the sticks, the D-pad, Start on Menu. Two need a choice, agreed with the owner (2026-11-27; E2 and E10
of [[open-items]] 34, the same emulator):
- **A pad with a Z button and a second stick (E2):** A, B, X, Y as they are; Z = RB; L / R = LT / RT (pressed and analog); main
  stick = left stick; second stick = right stick; D-pad = D-pad; Start = Menu; rumble on both motors.
- **A remote with a pointer and an attachment with a second stick (E10), one setting for every game:** the attachment's stick =
  left stick; the pointer = right stick; D-pad = D-pad; A / B = A / B; 1 / 2 = X / Y; the attachment's C / Z = LB / LT; shake
  = RB; − / + = View / Menu; the remote's own Home = L3; **R3 turns the remote sideways and back** (for the games held
  sideways: there its main buttons are 1 / 2, that is X / Y; the D-pad turns with it). Guide stays the console's.

Implemented once for every screen in step 3.5 (`Nav`, `NavArea`: [[qml]]).

## History

Entries of the [[decision-log]] that shaped this note.

| Date | Decision |
|---|---|
| 2026-10-03 | Global controller input map adopted: LB/RB = sections, LT/RT = filters ([[controller-input-map]]). |
| 2026-10-08 | Demo 3.3 feedback: wordmark/logo provisional (final logo before the launch, roadmap 7.6); about twenty palettes (Tide in vivid "minty" cyan; new Ember, Espresso, Harbor and more) in a picker with live preview; language chosen from a list; the Guide prompt reads "Home" ([[design-direction]]). |
| 2026-10-08 | Step 3.4 approved. Input map implemented once for every screen (step 3.5): keyboard fallback keys, fixed map, repeat timing ([[controller-input-map]]). |
| 2026-10-09 | Interface sounds reduced to ten ([[interface-sounds-spec]]): one "click" (`nav-confirm`) for A, B, filters, switches, volume and on-screen keyboard; one sound for notices and successes, one for errors and warnings; game launch and Guide over a game share one; `startup` required. LT/RT switch filters only: no sub-tabs inside pages ([[controller-input-map]]). |
| 2026-10-09 | Demo 3.9 review: pairing drawings mark the real buttons (no drawing for "other controllers"); connected Bluetooth controllers can be turned off or forgotten; Display gets a brightness setting (where the screen allows it); the keyboard layout is chosen separately from the language; the right stick scrolls the page and windows ([[controller-input-map]]). |
| 2026-10-09 | Held LB / RB / LT / RT repeat after 0.72 s, then every 0.36 s (directions: 0.36 s, then 0.14 s) ([[controller-input-map]]). Demo 3.9 approved; the brightness setting is shown only on screens that allow it. |
| 2026-10-11 | Demo 3.10 (on-screen keyboard) approved, with the selection wrapping around vertically too. Inside the keyboard: X delete, Y space, LT / RT pages of keys, Menu Done ([[controller-input-map]]). |
| 2026-10-11 | Step 3.12 (interface sounds) done; the first sound after boot needs the sound output running first (a looped silence). Demo 3.13 approved: animated start-up from the boot splash's wordmark; a **quick menu** (side panel from the right, as on SteamOS) with power options and a read-only "Controls and features" guide, opened by **B where there is nothing to go back to** (an accidental press only opens the menu). View stays reserved for screenshots in a later wave ([[controller-input-map]]). |
| 2026-10-12 | After the owner's first Steam test (Guide fought over by owneetd and Steam): **while Steam or a Steam game is on screen, a short Guide press is Steam's; holding Guide for 1 second comes back to the console** (option A; [[controller-input-map]]). "Exit Steam" in Steam's menu also comes back. Steam's own screens that matter (login, a game's launch progress) are shown automatically ([[game-library]]). |
| 2026-10-13 | On-screen keyboard (owner's request): LT held = capital letters while it is held, as on Steam's keyboard; the pages of keys move to LB / RB (no section can be switched while the keyboard is open); RT does nothing there ([[controller-input-map]]). |
| 2026-10-15 | Keyboard fallback for Guide: the **Super (Windows) key**, handled by owneetd like Guide (also while a game or app runs). Chosen over G, which is used for typing and in games (owner's choice, assistant's advice). |
| 2026-10-15 | Inside a web app (step 5.2): D-pad moves a ring between the page's targets, A presses, B goes back and asks to close where there is nothing to go back to, the right stick scrolls; text fields open the console's keyboard; the other buttons do nothing ([[extension-design]]). |
| 2026-10-16 | The list of Settings' sections goes round: up on the first section to the last, down on the last to the first. |
| 2026-10-18 | Inside YouTube (step 5.3, its TV interface): the extension sends YouTube's keys and draws no ring: D-pad = arrows, A = Enter, B = Escape and "Close YouTube?" where YouTube's back has nothing left (its account page), LT / RT = ±10 s in the player if a key does exactly that; the other buttons do nothing ([[controller-input-map]]). |
| 2026-10-19 | Controller pointer (step 4.7): turned on by hand from the console, for apps and launchers, never on games; left stick moves, D-pad small steps, A click, X right click, right stick wheel, Y types with the console's keyboard; nothing intercepted (no grab: compatible with the guard). |
| 2026-10-19 | Pointer: A on a text field opens the console's keyboard by itself (the pointer's "I" shape after the click, read through XFixes); Y stays as the fallback. |
| 2026-10-19 | Inside YouTube: LT / RT stay unused (no key of the TV interface seeks by exactly 10 s; seeking the video directly from the extension rejected); seeking is done with YouTube's own progress bar ([[controller-input-map]]). |
| 2026-10-22 | Inside Netflix (step 5.4): Netflix's own navigation on its browsing pages (rows and tiles, rows sliding on, A into the title window), the title window (B back to the tile) and the player (any button shows the controls, D-pad between them, A presses or pauses, LT / RT ±10 s, B closes a menu or leaves); other pages keep the web-app bindings ([[controller-input-map]]). |
| 2026-10-24 | Inside Spotify (step 5.5, its desktop web player): its own navigation (shelves and cards, song lists, the left sidebar, the top bar); A clicks; B closes a menu or window, goes back, then "Close Spotify?"; X adds to the queue; Y to the player bar and back; Menu = Spotify's context menu; LT / RT −5 / +5 s; LB / RB Home → Search → Your Library, going round ([[controller-input-map]]). |
| 2026-10-26 | Inside Spotify redone for its player with an Android TV user agent: Y opens the full player (this view's player bar) and Y or B closes it; LT / RT press Spotify's progress bar ±5 s with the full player open, nothing elsewhere; LB / RB the bottom tabs; the footer, links leaving Spotify, "Get App" / "Open App" and the fixed bottom bars never reached by the D-pad. |
| 2026-10-28 | Inside Spotify back on its desktop web player (the Android TV view keeps Your Library in Spotify's app): the bindings of 2026-10-24, and the **D-pad moves by position only** (the nearest target in the direction, no rows or columns; owner), in Spotify's own code. |
| 2026-10-29 | Inside Spotify: **A plays** a card, Your Library row or song at once, **Menu opens its page**; LB / RB do nothing (everything is reachable by position); the D-pad moves by position in the player bar, menus and windows too, Spotify's sliders not stops. |
| 2026-10-29 | Inside Spotify: **R3 folds or opens Spotify's right panel** (its own Alt+Shift+R), replacing the automatic folding (owner: Spotify opens it when a song starts, the user closes it). |
| 2026-11-04 | Inside the player (step 5.6, mpv): A pause / play, D-pad left / right −10 / +10 s (exact), LT / RT the previous / next video or song (owner: in place of the proposed LT / RT seeking), X the next audio track (never "no sound"), Y subtitles, B leaves the player (a video's position saved); every press shows the on-screen display; View and LB / RB not bound, Guide never bound by mpv. Music's two views are the Music page's filters on LT / RT. |
| 2026-11-04 | Inside the player: **LT goes back to the start first** (in the first 5 s to the previous video or song, from 0:05 on to the start of the one playing); **Menu switches Autoplay** for videos, and so does **Y in the Videos page** ([[local-media]]). |
| 2026-11-10 | Guide on the home screen with nothing to go back to (it did nothing): owneetd sends `home.requested` and only the copy of games' window closes, the copy going on behind it (demo 6.6e). Not Home from every window: with an app open Guide goes back to it (owner). |
| 2026-11-11 | Inside the player (owner, after testing it): **Y switches Autoplay**, as in the Videos page, and **Menu cycles the subtitles** (off, then each track); X stays the audio track. Keyboard: Y Autoplay, M subtitles. |
| 2026-11-12 | The display area's adjustment (Settings → Display): D-pad left / right narrower / wider, up / down taller / shorter, X whole screen, A confirm, B cancel (owner: demo 3.9c approved). |
| 2026-11-12 | Inside the player: the audio track chosen with X and the subtitles chosen with Menu (a language, or off) become the preferred language of every video ([[local-media]]). |
| 2026-11-14 | Guide while nothing runs (`home.requested`): back to the interface's Home section, its windows closed; the Home prompt shown only while nothing runs (with a game, a media app or Steam, Guide goes back to it). Owner, no demo needed. |
| 2026-11-17 | No Home prompt on the home screen itself while no window is over it: there Guide does nothing (owner). |
| 2026-11-18 | **The command legend** (step 5.6a): **View** in a web app or the player opens a legend of that app's buttons for the screen on show; in gamescope it floats over the app, which keeps working, and only View closes it; in cage a full-screen page, B or View closes it; no legend for games. View stays reserved on the console's own screens (screenshots later take another gesture). |
| 2026-11-19 | The controller pointer turns on by itself for a window of a game's install script (a publisher's installer made for a mouse), for that window only (owner, option B; owneetd 0.25.41). |
| 2026-11-19 | Pointer: A and X are the mouse's left and right buttons, held down as long as A / X are (owner; owneetd 0.25.47): the click with no time between down and up was lost in BioShock's menu. |
| 2026-11-20 | **The Apps page** (step 5.7): the home's Apps grid buttons (A opens or installs, Menu options, B back to the home on "All apps", the right stick scrolls); X, Y and LT / RT do nothing; its grid goes round like the library's. |
| 2026-11-21 | Guide while nothing runs, on the Videos, Music or Apps page: back to the home page of the Home section, as from its windows (owner, after the merge of phase 5). |
| 2026-11-29 | Menu on the open app (its tile in the Apps section or on the home, or the home's card): Resume, Close, Remove; on Steam's tile: Open, Close (owner, demo 5.7d, open item 45). |
| 2026-11-25 | Pointer: on by itself when the user opens an emulator of theirs without a game, for all its windows until it ends (owner, step 4.9). |
| 2026-11-27 | Guide over the emulation program, as over Steam: a short press opens its menu (asked by owneetd; the program never sees Guide), holding 1 s comes back to the console (owner). |
| 2026-11-27 | The user's own emulators the console recognises: their controls written as the original controllers' (owner); the remote with a pointer and an attachment: one setting for every game, the pointer on the right stick, R3 turns it sideways (owner, open item 34). |
| 2026-11-28 | The Apps section between Library and Settings (LB / RB through four sections), LT / RT its filters, B the quick menu as on the Library (owner, demo 5.7b). |
