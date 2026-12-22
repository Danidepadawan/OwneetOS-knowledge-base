---
type: step
description: "Licence notices in the UI ('About → Licences'), review of licences, third-party terms and privacy; the name's search done, no trademark registered."
phase: "[[phase-7-updates-and-first-release]]"
step: "7.5"
status: in-progress
legacy: "ROADMAP.md 7.5"
tags: [step, phase-7]
---
# 7.5 Legal review before the public launch

Up: [[phase-7-updates-and-first-release]] · Status: **in-progress**

- **Deliverables:** licence notices in the UI ("About → Licences"); review of licences,
  third-party terms and privacy ([[legal-compliance]]; by someone experienced in open-source licensing until
  2026-12-22, see "Without a paid lawyer" below); the name's trademark search (done, below). **No trademark is
  registered** (the authors, 2026-10-25: too costly for its worth): the step only makes sure
  everything the project does is legal.
- **Trademark search, preliminary (owner and Claude, 2026-10-24):** done by us, not by a
  professional, before buying the domain. Web: nothing named "Owneet" or "OwneetOS" (closest:
  OWNet, a 1-Wire library, not a trademark). TMview (EUIPO, UIBM, WIPO; exact names; classes 9
  and 42):
  - **OWNEETM**: USPTO only, class 21 (household containers), Nanjing Kuaiqueyi, registered
    2025-08-19. Not in conflict.
  - **OWN IT**: three EUIPO marks, all ended or expired (Pacaso 018676312, Argent Labs
    018637285, University of the Arts London 004442927). No rights left.
  - **OwnIT** (EUIPO 019194627, dedicom GmbH, figurative, registered 2025-09-14 until
    2035-05-28): class 9 **hardware only** (computers, peripherals, phones, audio, printers,
    storage), 35, 36 (leasing, financing). Low but real risk: same class 9, "Owneet" sounds like
    "own it"; against it, different goods (no software), the weak common word "own", a
    different look.
  - **ownet**: no result.
- **Outcome of the search:** the name can be used legally and the domain was bought (owneetos.org,
  [[step-7.8h-website-domain]]). Registering the trademark was weighed (a professional's opinion on
  dedicom's OwnIT first, then a filing) and **dropped by the authors on 2026-10-25**.
- **To include (2026-11-24, [[step-4.9-the-users-own-emulators]]):** whether starting the user's own emulators with the
  user's own games, with nothing shipped, downloaded, linked or named, and a notice once, is safe for the authors
  ([[users-own-emulators]], [[users-own-emulators-design]]).
- **To include (2026-10-18):** whether the console's Brave extension fits Netflix's Terms of Use
  §1.8(vi), "insert any code or product or manipulate the content of the Netflix service in any
  way": it adds one ring element (closed shadow root) to the page and clicks, scrolls and types
  only on the user's input ([[legal-compliance]], [[extension-design]]). If it does not, the ring
  can be drawn by the console in its gamescope overlay instead of in the page.
- **To include (2026-10-18):** whether opening YouTube's TV interface (`youtube.com/tv`) with a TV
  user agent fits YouTube's Terms of Service (no altering or modifying the Service, no
  circumventing; access "to the extent made available to you"). The owner's view: it does: the
  terms allow the modes the service makes available, the TV interface is one of them, and a user
  agent alters neither the app nor its content. The string, approved by the owner on 2026-10-18 (YouTube's line
  of `packages/owneet-base/apps.json`, brand-neutral, [[step-5.3-youtube]]): `Mozilla/5.0 (Linux; SMART-TV) AppleWebKit/537.36 (KHTML, like Gecko) Safari/537.36`.
- ~~**To include (2026-10-26):** the same question for **Spotify**, opened with a TV user agent too~~
  **Dropped (2026-10-28):** Spotify went back to its desktop web player without a user agent of
  its own ([[step-5.5-spotify]]); nothing to review for Spotify's agent.
- **To include (2026-10-31):** Spotify's "no modifying or altering the Services" (Terms of Use §3)
  against the extension's ring element in the page and Brave's zoom for Spotify (drawn as on a
  screen about 1280 px wide), with Netflix's §1.8(vi) above ([[step-5.5-spotify]]).
- **To include (2026-10-18):** Brave's Shields block ads by default, and the managed policies
  (`packages/owneet-base/brave-policies.json`) do not turn them off, so YouTube's and Spotify's ads
  are blocked in the web apps. Kept as it is (owner, 2026-10-18); the review decides whether the
  policies must turn ad blocking off for the web apps ([[legal-compliance]]). Seen on 2026-10-19:
  an ad played on YouTube's TV interface with Shields on.
- **To include (2026-10-19):** the console asks for consent to Google's Widevine terms once and at
  every new Widevine version ([[step-5.4-netflix]]); whether that is enough, since a change of
  Google's terms without a new Widevine version cannot be seen by the console without asking a
  server ([[legal-compliance]]). Also: the wording of the console's consent ([[step-5.4-netflix]]);
  Widevine's own `LICENSE` ("You may not use … the Software without a separate license agreement
  with Google"): whether Brave's agreement with Google covers its users on OwneetOS; Brave's help
  page says that turning Widevine on means agreeing to Google's Terms of Use and that Brave is not
  liable for it.
- **To include (owner, 2026-11-04):** whether the names of third-party products may appear in the
  console and in the pictures of the website and the user guide, with no logos and no sign of
  endorsement ([[legal-compliance]]):
  - the names of the apps, "Netflix", "YouTube", "Spotify" and so on, on the console's tiles (a letter
    in place of the logo) and in the screens shown by the guide and the site: the owner would like to
    keep them;
  - the disks' makers and models, "Samsung SSD 980", "Crucial MX500", "Kingston SSD", invented
    examples of the preview in the installer's screens of the guide: kept or replaced with invented names
    according to the answer ([[step-7.3-user-guide]]).
- **To include (2026-11-04):** whether the logo's symbol ([[step-7.6-final-logo-and-brand]], demo
  `design/demos/7.6-logo.html`) can be used: a disc with a generic gamepad cut out of it, a D-pad and four
  buttons. Two resemblances found in a first search, not by a professional: the Super Famicom / Super Nintendo
  controller (Nintendo filed its image and its four-button layout as trademarks) and Discord's "Clyde"
  (a registered trademark, a rounded form that suggests a gamepad). Also a search by image in the
  registers (EUIPO, TMview, WIPO), classes 9, 28 and 42, which has not been done. The symbol stays as
  it is until then (owner, 2026-11-04); if the answer asks for a change, ways to move it away from both:
  two thumbsticks in place of the D-pad and the buttons, or small shoulder buttons on top.
- **To include (owner, 2026-11-05):** whether OwneetOS can replace Brave, which is being sued over its
  search and AI business (New York, 2026-11-02; News Corp in California, July), with **Chromium**, using
  Widevine: Chromium does not include it, and is not known to download it by itself. The question: may the
  console take Widevine from Google's own Chrome on the user's PC, with the user's consent and nothing
  redistributed by the project, given Widevine's licence ("a separate license agreement with Google")?
  **If the lawyer agrees, the console moves to Chromium** ([[architecture-stack]]); [[legal]] holds it back until
  then. For the lawyer's comparison, tried in the test VM on 2026-11-05: Firefox 157, LibreWolf 157 and Zen 1.24b
  each download Widevine by themselves, the same file, into a new profile; playback was not tried.
- **When (owner, 2026-11-05):** one document, one round of review, sent by the owner after [[step-7.11-sourceforge-project]] and before anything is published
  ([[phase-7-updates-and-first-release]]). The document also covers what is planned for the following steps, the choice on donations ([[step-7.10-donations-choice]]), and the Chromium and Widevine
  question. Any tests on Chromium are Danidepadawan's.
- **The document for the lawyers (owner, 2026-12-08):** the owner changed law firm, which asked for every point in
  detail. Written in Italian (guard [[collaboration]], exception edited by the owner on 2026-12-08), in plain words
  for lawyers, every question of this note plus the project's liability (the EU Cyber Resilience Act and the new
  product liability directive), the licences and the source archive, the third-party programs in the ISO (Steam's
  package, Brave, the emulation program), the users' game installers, the donations ([[donations-setup]]) and
  privacy: `legal/2026-12-08-quesiti-legali-owneetos.pdf` (and its `.html`) in the workspace folder, outside the
  repositories. Sent by the owner.
- **Without a paid lawyer (owner, 2026-12-22):** the law firm answered that its €500 fee would not cover these
  questions, and the authors cannot afford more. The authors are trying to resolve this step **without a lawyer's
  service**, above all by removing what raises the questions: the generic web browser in place of the dedicated
  Netflix, YouTube and Spotify apps ([[step-7.12-web-browser]], [[step-7.13-remove-web-app-shortcuts]],
  [[step-7.14-websites-saved-as-apps]], [[optional-apps]]). How each question above is closed is still to be agreed
  with the owner, question by question.
- **To include (2026-11-17):** the patents on the audio and video formats FFmpeg decodes (H.264,
  HEVC, AAC…) in a console that is distributed: Arch ships FFmpeg and mpv with these decoders, the
  console plays the user's own files with them (the Videos and Music pages,
  [[step-5.6-local-videos-and-music]]); whether that is enough for OwneetOS, and in which
  countries ([[legal-compliance]]).
