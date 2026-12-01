---
type: step
description: "Illustrated guide: the website's guide page (download, the USB stick, Secure Boot, first boot) and the complete user guide in PDF, good to print, in five languages."
phase: "[[phase-7-updates-and-first-release]]"
step: "7.3"
status: done
legacy: "ROADMAP.md 7.3"
tags: [step, phase-7]
---
# 7.3 User guide

Up: [[phase-7-updates-and-first-release]] · Status: **done**

- **Deliverables:** illustrated guide: download, write the USB stick (balenaEtcher / Ventoy),
  disable Secure Boot (per-brand pointers), anti-cheat warning for Windows games, first boot.
- **Started (owner, 2026-11-01)**, after [[step-7.1b-going-back-to-any-version]]. Owner's choices
  ([[website]]):
  - the guide is the website's guide page ([[step-7.8b-website-pages]]) grown into the whole
    guide, in the site's languages; the code repository links to it;
  - pictures: real screens of OwneetOS (from `tools/frontend-preview`) and simple drawings of our
    own for the steps on the PC; no screenshots of other programs (their logos, [[legal]]);
  - also: trying OwneetOS from the stick without installing ([[step-6.2-live-vs-installed-mode]]),
    what to do when the PC does not start from the stick, checking the download (checksum and
    signature), and the first steps with the console (Guide, updates, going back, USB disks);
  - website branch `feature/step7_8k_languages`: the guide comes in German, French and Spanish
    too, drafts reviewed with the rest of [[step-7.8k-website-more-languages]].
  Next: the demo of the page ([[demo-before-code]]), then the Angular page.
- **Demo (2026-11-01, code commit 7db0ec4 on `feature/phase7`):** `design/demos/7.3-user-guide.html`,
  on the approved site demo 7.8m, English and Italian: a list of the nine parts, then check the PC
  (`msinfo32` for UEFI or Legacy, the erase warning), download (checking the ISO, folded: the
  `.sha256` and `.sig` files, the primary key's fingerprint), write the stick (balenaEtcher;
  Ventoy, Windows and Linux only), start from the stick (a table of keys for Acer, ASUS, Dell, HP,
  Lenovo, MSI, Gigabyte, ASRock and Microsoft Surface, from the makers' and common published lists;
  Windows' Advanced startup; Secure Boot and Legacy / CSM; the anti-cheat warning), try it from
  the stick, install, first start, first steps, and five problems with their answers. Thirteen
  real screens (WebP, made with `tools/frontend-preview`, steps `user-guide-*.txt`), opening full
  size when clicked, and three drawings of our own (the ISO to the stick, a boot menu, a firmware
  page). Waiting for the owner's approval.
- **Demo, owner's corrections (2026-11-03, in progress):** no line under the title; "Check your PC"
  becomes **Requirements**, Minimum and Recommended side by side as on Steam's store pages, one
  aligned row per requirement (graphics: any card, with the "reduced mode" explained; storage: 32 GB
  plus the space the games need; the USB stick and the controller among them); "Does your PC start
  in UEFI mode?" as steps; the download as steps ("Download the file": the button at the top right,
  SourceForge, the name `owneetos-X.Y.Z-x86_64.iso`) and the optional checks split in two; no
  e-mail address; the public key `owneetos.asc` on the site; step 3 "Write the downloaded image",
  the programs given as examples ("such as", no Rufus or other added); the stick in the boot menu
  said accurately (its name or its maker's; the entry with "UEFI" when it shows twice); the keys
  table by motherboard maker; "Dual boot is currently not supported"; no word on the Xbox wireless
  adapter; "write the stick again" last among the answers. **Every correction goes to every
  language of the final page** (German, French and Spanish too, owner).
- **Demo approved by the owner (2026-11-03)** with these corrections (code commits from feb848a to
  617bea2 on `feature/phase7`). Next: the guide page in Angular on the website's branch
  `feature/step7_8k_languages`, in the five languages, with the console's screens in each language
  and `owneetos.asc`.
- **Order (owner, 2026-11-03):** the guide page is built now in the Angular site and seen locally
  (development server), not published; its console screens are made again after the final logo
  ([[step-7.6-final-logo-and-brand]], next) and Danidepadawan's apps page
  ([[step-5.7-apps-page]]); the guide is published after both. 7.3 stays in progress until then.
- **Order changed (owner, 2026-11-04):** the guide goes online now with the site's branch, its screens
  still the old ones (before the final logo and the apps page). They are made again afterwards: 7.3
  stays in progress until then.
- **The page in Angular (2026-11-03, website commit 843bdbe on `feature/step7_8k_languages`, not
  published):** the guide page's parts in `guide.data.ts` (blocks of texts, procedures, pictures,
  drawings, the requirements, the keys, the problems), the texts in the five message files under
  `guide.` (English and Italian as approved; German, French and Spanish drafted, reviewed with
  [[step-7.8k-website-more-languages]]); `shared/components/rich-text` (**bold**, `code` and
  [links](name) in translated texts, without HTML); `core/components/guide-drawing` (the three
  drawings); the screens in `public/guide-pictures/` (English for now); `public/owneetos.asc`
  (the public half of the signing key, exported from `packages/owneet-keyring/owneet.gpg`). Found
  while exporting it: the key's name is "OwneetOS Package Signing", so gpg says "Good signature from
  "OwneetOS Package Signing"" (the guide and the demo say so, still without the e-mail address).
  The page frame shows the line under a title only when the page has one; the guide's
  `guide.description` is for search engines. Checked: `ng test` (15 tests, the guide's parts,
  columns, keys, key link, no e-mail address, every text in every language), `npm run build` (31
  pages, no warning), the Italian page in a browser from the development server. **Left:** the
  screens made again in each language after [[step-7.6-final-logo-and-brand]] and
  [[step-5.7-apps-page]] (publishing came first, owner, 2026-11-04).
- **The complete user guide (owner, 2026-11-30):** besides the website's guide page, a **complete guide of the system in PDF,
  good to print**: a cover with the logo on the Dusk background, pages with the contents (chapters and sections, with their
  pages), the guide itself with screenshots, and a last page as the back cover. The screenshots in English, made again on the
  latest version of OwneetOS (`tools/frontend-preview`); the text in the **five languages**, one PDF each. Built with
  **WeasyPrint in the builder VM** from sources in the code repository (texts, styles, the console's fonts), so that it is made
  again at every version; installed in the VM with the owner's approval. Published on the website (the guide page) and with the
  GitHub releases. Next: sample pages (cover, contents, one chapter, back cover) for the owner's approval, then the whole guide.
- **Sample pages (2026-11-30):** `tools/user-guide` (WeasyPrint in the builder VM, installed with the owner's approval; the VM
  updated with it, `pacman -Syu`) builds `out/user-guide/OwneetOS-User-Guide-LANG.pdf` from `docs/user-guide/LANG.md` and
  `docs/user-guide/guide.css`: A4 for printing on both sides; the cover and the back cover in Dusk with the final logo (the
  symbol and "OS" in the accent); the contents with leaders and page numbers; each chapter on a right page with a Dusk band;
  sections numbered; the console's buttons drawn as in its prompts; notes; screens with captions, made again by the interface
  previews of `docs/user-guide/screens.txt` (`--screens`). Sample: "Welcome" and "Apps", English and Italian. To approve, with
  the outline of the whole guide.
- **Owner's correction (2026-11-30):** the cover and the back cover in one colour (Dusk's background), without the glows. Done.
  Also from the owner: no title in parentheses in the contents; the back cover mentions emulation. Then "go ahead".
- **The whole guide, five languages (2026-12-01; code commits d4848ca, English and Italian, and de5919f, German, French
  and Spanish):** 13 chapters, 55 sections, 46 pages in every language: Welcome; Before you start; Installing OwneetOS; The
  first start; Home; Library; Games; Apps; Videos and Music; Disks and USB sticks; Settings; Updates; Problems and answers.
  The console's labels exactly as its message files say them, in each language; the install chapters and the answers from
  the website's guide texts (German "du", French "vous", Spanish "tú"); the folder names in each language; French
  punctuation and German abbreviations with no-break spaces. Screens in English from 19 preview scenarios
  (`docs/user-guide/screens.txt`); several older scenarios fixed for the Apps section and the other-disks page, and
  `user-guide-settings.txt` added; screens showing the names of real games left out. **Left:** the owner's review; the PDFs
  on the website's guide page and with the GitHub releases.
- **The owner's review (2026-12-01, open item 49):** "everything else is fine", apart from a few words, the folder "at the
  top of a disk" (now the disk's main folder) and the Apps screens showing apps OwneetOS does not offer (now only the real
  catalogue). Fixed in code commit b025f13 (owneet-frontend 0.49.1, the French console's "tu" made "vous" too). **Confirmed by
  the owner (2026-12-01):** "everything is correct"; item 49 closed. **Left:** the PDFs on the website's guide page and with
  the GitHub releases.
- **The PDFs on the website (owner, 2026-12-01):** in a box right under the guide's list of parts, the files in the site
  itself (`public/`), on the site's `main` ([[website]]). **Demo** (`design/demos/7.3-user-guide.html`, English and Italian):
  "The complete guide in PDF", "The whole system, chapter by chapter, with its screens: good to print.", the button
  "Download the PDF (4 MB)" with the download icon (code commit 70508b6). **Approved by the owner (2026-12-01).**
- **The PDFs on the guide page (2026-12-01, website commit ac22b39 on `main`, not pushed):** the box under the list of
  parts, in the five languages (French "Mo"), the button downloading `user-guide/OwneetOS-User-Guide-LANG.pdf` in the
  page's language, the Lucide download icon; the five PDFs in `public/user-guide/` (copied from `out/user-guide/` at every
  version of the guide), their size on the button from `USER_GUIDE_MB` in `links.data.ts`. Checked: `ng test` (17 tests;
  the PDF's link and button, and every file's size against the button, which fails on a wrong size), `npm run build` (31
  pages, the PDFs in the output), the French and German pages from the built site in a browser (the box, the phone
  width, the PDF served). **Left:** the PDFs with the GitHub releases.
- **The PDFs with the GitHub releases (owner, 2026-12-01, [[distribution-and-updates]]; code commits ae4beb4 and 409f900,
  not pushed):** the five PDFs committed in `docs/user-guide/pdf/` (the website's files); `tools/release/build` signs them
  and puts them in the GitHub Release `vVERSION`; `tools/release/publish` checks their signatures with the rest;
  `tools/release/check` stops a release whose PDFs are missing, not for its MAJOR.MINOR or older than their texts;
  `*.pdf` binary in `.gitattributes`. Checked in the builder VM: `tools/release/check 0.1.0` (the guide's checks pass),
  and on a throwaway clone it stops for 0.2.0, for a text changed after its PDF and for a missing PDF; the PDFs signed with
  the throwaway test key; `tools/lint` (two double blank lines left by commit b025f13 in `en.md` and `it.md` removed, the
  guide's HTML unchanged). The whole release job runs at the first release. Every deliverable of the step is done:
  waits for the owner's approval.
- **Approved by the owner (2026-12-01): step done.**
