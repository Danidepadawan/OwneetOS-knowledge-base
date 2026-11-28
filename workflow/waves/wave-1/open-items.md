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
| 41 | A USB stick with videos and music: the console does not offer to copy them; the stick taken out while mounted | The owner's answers (2026-11-28): items 42-44; more folder names: built (owneet-frontend 0.48.3), to test |
| 42 | The Apps section: the disks and a sort, as in the Library | Demo 5.7c approved (2026-11-28); built: owneet-frontend 0.48.6 (seen in the preview): to test |
| 43 | Videos and music copied from a USB stick, as games and "Other" | Demo 6.6f approved (2026-11-28); built: owneetd 0.30.0, owneet-frontend 0.48.6 (seen in the preview): to test |
| 44 | Settings → Advanced: remove a disk safely, confirmed by a notice | Demo 6.12 approved (2026-11-28); built: owneet-base 0.0.95, owneetd 0.30.0, owneet-frontend 0.48.6 (seen in the preview): to test |
| 37 | Step 5.0.1: the emulation program's system files (BIOS) must be loadable inside the console, perhaps through a folder "Other" that takes every kind of file | Direction approved (2026-11-27): a folder "Other" on every disk, copied from a stick by the console; demo 5.0.1a approved; built (owneetd 0.29.2, owneet-frontend 0.47.0): to test without system files |
| 38 | On a video or a song, A's prompt says "Play" as for a game (Italian "Gioca"), not "Play" for media ("Riproduci") | Built: owneet-frontend 0.47.1 (seen in the preview); update stick ready: to test |
| 40 | The Videos page: the selected video's last detail line (its subtitles) runs under the prompts | The owner's choice (2026-11-28): the picture smaller; built: owneet-frontend 0.48.1; update stick ready: to test |
| 39 | The apps need their own section, after the Library and before the Settings, like the games' with filters (All, Media, Games, Local, Online) | Built: owneet-frontend 0.48.0 (2026-11-28); update stick ready: to test |

### Others

| # | What | Where it stands |
|---|---|---|

### Roadmap steps left before the first release

| Step | What | Status |
|---|---|---|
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



37. **The emulation program's system files** (owner, 2026-11-27, after closing step 4.9): "the BIOS must be loadable inside
   Owneet, perhaps with a folder called Other (or Altro / Otro, etc.) that takes every kind of file" ([[step-5.0.1-optional-gaming-apps]]).
   Researched (2026-11-27): the program's shipped settings name no system folder (`# system_directory =`); its documentation
   says the content's folder then, or a "system" folder of its own (not verified which); the console's settings
   (`emulation.cfg`) set none. Its parts look for their files by name, some in sub-folders (`dc/`, `kronos/`, `dolphin-emu/`);
   most are optional, a few required for some systems. To agree with the owner (where the folder is, how files get in, how the
   program finds them); a demo if the console shows something new.
   **Approved (owner, 2026-11-27):** the direction proposed: a folder **"Other"** at the top of every disk and stick, as Videos and
   Music, taking every kind of file and sub-folders; the console copies it from a stick to its own disk with its copy between disks;
   the emulation program is told, when it starts, that the "Other" folder of the console's disk is its system folder; no new page,
   "Other" shows in the copy (a demo first). Names (owner: "both, else your choice"): recognised `Other`, `Altro`, `Autre` /
   `Autres`, `Otro`, `Andere` / `Sonstiges`; made by the console as `Other`, `Altro`, `Autres`, `Otro`, `Sonstiges` (the
   assistant's choice). **Tested in the VM only** (owner): taking the system files of a console one does not own is illegal, so
   the owner will not test it on the PC; the VM test uses files made up with the right names. Order: this first, then items 38 and
   39 (owner).
   **Demo** `design/demos/5.0.1a-other-folder.html` (2026-11-27). The owner's corrections (2026-11-27): no word on what the folder
   is for ("OwneetOS does not handle the files in this folder by itself"; the user guide says it); the disk chosen as for games
   (the emulation program still reads only the console disk's one: the guide says so); a question for files with the same names,
   "Keep both" (a new name) or "Replace them"; "Remove the original" as for games. Remade on the approved demo 6.6c with them.
   **Approved (owner, 2026-11-28).** **Built (2026-11-28): owneetd 0.29.2, owneet-frontend 0.47.0.** owneetd copies a USB disk's
   "Other" as a game into the destination's own: first into a hidden folder on the same disk, checked there, then each file put
   in place (replacing one with the same name, or beside it with a new name, "name (2).ext"); a stopped or failed copy never
   touches what was there; `POST /v1/moves/same` tells the files with the same names (Go tests). The owner (2026-11-28): system files on another disk (the SATA one) should work too: proposed, a folder of links
   made at each start of the program from every disk's "Other" (the console's disk first). The owner (2026-11-28): yes, as
   he had asked before (the choice of the disk was meant for the program too). **Built: owneetd 0.29.3:** at each start a
   folder on the console's disk (`~/.local/share/owneet/emulation-system`) gets a link to every file of every disk's "Other",
   sub-folders kept; the console's disk first, then the other disks by name; links of disks no longer there go; what the
   program writes there stays; tried with a pretend program (three disks, a name on two, a disk taken out).
   **Test (owner, 2026-11-28), step 2:** "in the file manager I see nothing". The console's file manager has no place for
   "Other" (6.11, 4.9: games folders, Windows data, logs, Steam's leftovers, Emulation): the test asked something it cannot
   show (the assistant's error, not checked before writing it). To check through the test log's disk listing at the next
   start. The log (2026-11-28): both copies to the SATA disk worked ("folder Other copied", the second keeping both).
   **The owner: fix it all** (2026-11-28). **Built: owneet-frontend 0.48.2:** each disk's "Other" is a place of the file
   manager ("Other · disk"), opened as the games and Emulation folders are, its items deleted after the question (as the
   Emulation folder was added in 4.9, no demo of its own; preview `file-manager-other.txt`). Update stick made again (2026-11-28,
   owneetd 0.29.3, owneet-frontend 0.48.2, 66 packages checked): every test of items 37-40 again.
   **Test (owner, 2026-11-28):** steps 1-4 and 6 passed (the copy to the SATA disk, keep both, replace, removing the original,
   the file manager's place and its deletion). Step 5 (the program's system folder): the owner could not find the setting;
   its path given more precisely (the program's own labels checked in its shipped binary: "System/BIOS", "Sistema/BIOS").
   The owner (2026-11-28): the link folder cannot be browsed (it is in a hidden folder, which the program's file browser does
   not show). Step 5 changed: an empty made-up file named as one of a part's optional system files (its list in the shipped
   part descriptions) on each disk's "Other"; the program's part information should show them present, the others missing.
   **Taken back (owner, 2026-11-28): "let's be content with the BIOS on the internal disk".** **Built: owneetd 0.29.4:** the
   console disk's "Other" only, as at 0.29.2; the link folder 0.29.3 made is emptied of its links and removed once empty;
   with no "Other" there the program gets "default" (its own choice; its documentation), also over the folder an earlier start
   had saved in its settings. Update stick made again (2026-11-28, owneetd 0.29.4, 66 packages checked). `owneet-emulation-run` gives the
   emulation program the console disk's "Other" as its system folder (its own help: several settings files joined by "|").
   The interface: the USB disk's window and "What to copy?" with "Other", a disk with only "Other", the question for the same
   names, five languages (a C++ test; previews `other-folder.txt`, `other-folder-xl.txt` in German XL). No system file is ever
   used to test it: the copy can be tried with any files, and the program's own settings show its system folder.

38. **A's prompt on a video or a song** (owner, 2026-11-27, a fix left from phase 5): it says "Gioca" (play a game); it should say
   "Riproduci" (play media). In every language. **Built (2026-11-28): owneet-frontend 0.47.1:** the Videos and Music pages' own key
   (`prompt.play.media`: Play, Riproduci, Lire, Reproducir, Abspielen); seen in the preview (German, "Abspielen").

39. **A section for the apps** (owner, 2026-11-27, a fix left from phase 5): after "Library" and before "Settings", laid out like
   the games' library, with the filters "All", "Media", "Games", "Local", "Online" (their order: the assistant's choice). A demo
   first ([[demo-before-code]]); LB / RB switch the sections ([[controller-input-map]]).
   It replaces a choice of 2026-11-20 ([[step-5.7-apps-page]]: "no filters", the Apps page reached from the home). **Demo**
   `design/demos/5.7b-apps-section.html` (2026-11-28, on the approved demo 5.7): a section "Apps" between Library and Settings;
   the 5.7 page with the Library's row of filters, LT / RT through All, Games, Media, Local, Online with their counts (the
   assistant's order: what an app is, then where it works); Games: Steam, the emulation program; Media: Videos, Music, the
   streaming apps; Local: Videos, Music, the emulation program; Online: Steam, the streaming apps. B: back to Home, as on the
   Library; X and Y do nothing; the home keeps its Apps grid, "All apps" opens the section. **Approved (owner, 2026-11-28).**
   The update stick waits for it (owner: everything tested together).
   **Built (2026-11-28): owneet-frontend 0.48.0.** The section with the Apps page and the filters (an app's kinds from the
   catalogue's kind: a program is local games, a web app online media); the selection kept when the app is still shown; Videos
   and Music opened from it come back to it; "All apps" opens it. **B opens the quick menu** with the prompt "Menu", as on the
   Library and the home (the demo had B back to Home, a demo shortcut; its prompt "Menu" and "as on the Library" were built):
   said to the owner. Node tests; previews `apps-section.txt`, `apps-section-xl.txt` (German, larger text).

40. **The Videos page's details run under the prompts** (found by the assistant, 2026-11-28, preview of item 38 in German): in
   a season's list, the selected video's details (its length, audio and subtitle languages) end below the column, and the last
   line ("Untertitel: Englisch, Italienisch") is drawn under the prompts at the bottom. Not from item 38. Asked the owner.
   Checked (2026-11-28): at text size M everything fits (preview `media-details-it.txt`); it happens at the larger sizes (XL).
   Explained to the owner with both screenshots, three ways proposed: the picture smaller when the text is large (recommended,
   nothing lost), the lines cut with "…", or the season's lines hidden at the larger sizes.
   **Chosen (owner, 2026-11-28): the first way.** **Built: owneet-frontend 0.48.1:** the picture's height is what is left
   above the title, facts and details, at most its usual size, its shape kept; at the usual text size the page is as before
   (previews: the larger text in German fits; the usual size unchanged).

41. **A USB stick with videos and music** (owner, 2026-11-28): "I plugged in the stick DATA twice and Owneet did not ask me to
   copy the files". The stick holds `Movies` (a video) and `Music` (a sound file). Logs read (2026-11-28): at 23:10 the stick was
   mounted read-write and nothing was offered, as built: the USB disk's window offers games, consoles and "Other" only
   ([[step-6.6-moving-games-and-media-between-disks]]: "Menu on a game (later on media)", not built); and `Movies` is not one of
   the videos folder's names ([[local-media]]: `Videos` or the console's language's, e.g. `Video`), so its video is not shown
   at all; `Music` is, its song plays from the stick. Seen too: at both insertions "Volume was not properly unmounted", and at
   23:11 a write lost ("device offline error ... lost async page write"): the stick was taken out while the console had it
   mounted (the FAT damage the owner repaired earlier the same day may come from that). Asked the owner: whether media should be
   offered for copy (a new feature, a demo first), whether `Movies` (and other common names) should count as a videos folder,
   and how a stick is taken out safely on the console.
   **The owner (2026-11-28):** (1) the disks and a sort in the Apps section, as in the Library (item 42); (2) videos and music
   copied too, "otherwise there is no sense in having them local" (item 43); (3) Settings → Advanced: remove a disk safely,
   confirmed by a notice (item 44); (4) `Film`, `Movies` count as a videos folder and `Songs` as a music folder, with their
   translations. **(4) built:** videos `Videos`, `Video`, `Vidéos`, `Vídeos`, `Movies`, `Film`, `Films`, `Filme`, `Películas`;
   music `Music`, `Musica`, `Musik`, `Musique`, `Música`, `Songs`, `Canzoni`, `Brani`, `Chansons`, `Canciones`, `Lieder` (the German,
   French and Spanish names of Videos and Music were missing too); a C++ test. (1)-(3): demos first ([[demo-before-code]]).

42. **The Apps section's disks and sort** (owner, 2026-11-28; demo 5.7c approved the same day). **Built: owneet-frontend
   0.48.6** (2026-11-29): the Library's disks at the right of the title (up from the first row; A their window), Y the sort's
   window (Default order, Name, Most used), the sort at the right of the filters, kept in the theme's memory; a new sort
   selects the first app. Node test of the sorts; preview `apps-disks-sort.txt`.

43. **Videos and music copied from a USB stick** (owner, 2026-11-28; demo 6.6f approved the same day). **Built: owneetd 0.30.0,
   owneet-frontend 0.48.6** (2026-11-29): owneetd copies a disk's videos and music folders as its "Other" (the "kept folders":
   staging copy, check, files merged into the destination's folder of the same kind, a new one named in the console's
   language); the interface lists them in the USB disk's window and in "What to copy?", one question for the same names of all
   the folders, the Videos and Music pages read again after the copy. Go and C++ tests; preview `media-folders-copy.txt`.

44. **Removing a disk safely** (owner, 2026-11-28; demo 6.12 approved the same day). **Built: owneet-base 0.0.95, owneetd
   0.30.0, owneet-frontend 0.48.6** (2026-11-29): Settings → Advanced → "Remove a disk safely"; owneetd starts the root unit
   `owneet-eject@<kernel name>.service` (polkit: the console user, start only), which unmounts the USB disk without force
   (`owneet-mount eject`) and waits for its end; the notice "You can unplug …"; no "disk unplugged" notice for it. Not in the
   demo, said to the owner: when something else still uses the disk (e.g. a video playing from it) it stays mounted and a
   toast says "… cannot be removed now: something is still using it". Go tests; preview `remove-disk.txt`.

## Decided, not built yet

Nothing at the moment.
