---
type: step
description: "The website in German, French and Spanish: a JSON file and an address per language; published without a review, the community corrects it through GitHub issues."
phase: "[[phase-7-updates-and-first-release]]"
step: "7.8k"
status: done
tags: [step, phase-7, website]
---
# 7.8k Website in more languages *(added 2026-10-23)*

Up: [[phase-7-updates-and-first-release]] · Status: **done** · Part of the website: [[step-7.8-website]]

- **Deliverables:** the site's texts in **German**, **French** and **Spanish** (owner,
  2026-10-25), each a JSON file in `src/i18n/` and its address (`/de`, `/fr`, `/es`), with the
  language links in the header, the `hreflang` links and the sitemap; the slogan stays in English.
- **Review:** the translations are drafted, then checked by people the authors know who speak
  each language (owner, 2026-10-25); a language is published once its check is done.
- **Order changed (owner, 2026-11-04):** the three languages go online with the site's branch as drafts,
  before their check. The check is still to be done, on the published site.
- **Note:** [[languages]] still lists Italian and English for Wave 1; the console's languages are a
  separate decision with the owner.
- **When:** after the website's merge (owner, 2026-10-23); the merge was done on 2026-10-24.
- **Built (2026-10-26, website commit fc84483 on `feature/step7_8k_languages`, owner's branch for this
  step, merged into `main` only after the reviews):** `de.json` ("du"), `fr.json` ("vous", « »
  quotes), `es.json` ("tú", words valid in Spain and Latin America where possible); `/de`, `/fr`,
  `/es` with their not-found pages, `hreflang` (6 per page), sitemap (30 addresses) and
  `og:locale`; the slogan in English. On a phone (below 640 px) the five languages move into the
  menu. The requirements' figures moved from the code into the message files ("4 Go" in French,
  "64 bit" in Italian). 11 tests pass. **Open:** the reviews by people the authors know (no
  review material asked for yet, owner 2026-10-26), then the merge.
- **Review material (owner, 2026-11-05):** a spreadsheet per language for the people who check it, also English, not Italian (`tools/translation-review export`,
  `out/translation-review/`): the instructions, each text beside the English, a yellow column for corrections, 217 texts (those identical in every language are left
  out). `import` checks a returned file and writes it with `--apply`. Tried with a file saved by LibreOffice, on copies of the message files; not yet in Excel or Google Sheets.
  The owner asked for this and [[step-7.9-console-more-languages]] together; the guard [[collaboration]] allows one step per prompt, so 7.9 came next, in the same workbooks (done the same day).
  **Open:** the reviews, then their corrections.
- **Waiting for Danidepadawan (owner, 2026-11-05):** the workbooks are **not sent yet**: the apps page, Spotify and the local media ([[step-5.7-apps-page]], phase 5) are still to come, and their texts must be in the review. After that merge, every text in the five languages, `tools/translation-review export` again: the files made on 2026-11-05 are not to be used.
- **Done (owner, 2026-11-29):** the translators are not available; the translations ship as they are, and the community
  corrects them through GitHub issues ([[languages]]). The review workbooks (`tools/translation-review`) are not sent.
