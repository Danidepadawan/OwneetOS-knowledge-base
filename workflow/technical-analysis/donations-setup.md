---
type: technical-analysis
description: "How the donations of [[donations]] are switched on legally: questions for the accountant, the two authors' agreement, GitHub Sponsors' requirements, tiers without rewards, the profile text, privacy, then the Sponsor button and the website's link, in this order."
tags: [technical-analysis, donations, legal]
---
# Donations: setting them up

From [[donations]] (GitHub Sponsors on the owner's personal account, paid to his bank account, shared equally with
Danidepadawan; on the website and GitHub only). Nothing is switched on before every point below is done and
[[step-7.5-legal-review-before-the-public-launch]] has reviewed it. Prepared 2026-12-08 (owner's request: "prepare
everything possible before making them possible").

## What GitHub Sponsors asks (its documentation, 2026-12-08)

- **A personal account**: sponsorships of a personal account carry **no fee** (an organisation's up to 6 %).
- **Two-factor sign-in on the GitHub account**: required to join (unlike SourceForge, where the owner put it off).
- **Bank and tax data**: payouts by bank transfer (SEPA) or Stripe Connect; **no PayPal**. Outside the US, the
  **W-8BEN** form (individual) before the profile can be published, with a foreign tax number (the Italian codice
  fiscale; never "not applicable").
- **Taxes are the developer's**: GitHub withholds nothing and does not charge VAT for the developer; the yearly
  export of the transactions shows each sponsor's location and VAT status.
- A profile, at least one tier, then a request to join; the profile can be prepared before it is published.

## 1. Questions for the accountant (owner)

1. How are donations received through GitHub Sponsors (a US company, paid to an Italian bank account) taxed for a
   private person: redditi diversi, lavoro autonomo occasionale, or a partita IVA if they recur?
2. VAT: monthly tiers can look like a sale of services to consumers. Are tiers **without any reward** donations out
   of VAT's scope? If not, is the EU one-stop shop (OSS) needed?
3. The W-8BEN: the codice fiscale as the foreign tax number; whether to claim the Italy-US treaty.
4. Sharing with Danidepadawan: how half is passed to him (a gift, a payment, a written agreement), and what he
   declares on his side.
5. If payouts go through Stripe Connect (Ireland): does a balance held there need the RW section of the tax return?
6. GitHub's matching fund (up to 5,000 USD in the first 12 months, when offered): the same treatment?
7. What to keep, and for how long: GitHub's transaction exports, bank statements, the transfers to Danidepadawan.

## 2. The two authors' agreement (owner and Danidepadawan)

A short written agreement, signed by both: the donations arrive on the owner's account; after the taxes the
accountant names, the rest is split 50 / 50; how often (e.g. every three months); who keeps the records; what
happens if one of them leaves the project. Kept privately, not in the repository.

## 3. Tiers: donations, never purchases

- Tiers **without rewards**: no features, no priority support, no access, no names or logos in the console, the
  website or the repository (a name shown would be personal data, and a reward makes it a sale).
- Amounts chosen by the owner (e.g. a few monthly tiers and the custom one-time amount).

## 4. The profile text (draft, English; the owner approves it)

> OwneetOS turns a PC into a game console you use with a controller only: free, open source, with no ads and no
> data collected. It is made by two people in their spare time. Sponsoring helps us pay for test hardware and for
> the time it takes. A sponsorship is a donation: it buys no features, no support and no place in the console.

## 5. Privacy

What GitHub passes to the owner: each sponsor's GitHub username, and their e-mail only if they choose to share it.
The website's privacy notice gets a line: the "Support" link leads to GitHub Sponsors, under GitHub's privacy
statement; the authors use what GitHub passes them only for the accounts and keep it as long as the tax law asks.
Checked in [[step-7.5-legal-review-before-the-public-launch]].

## 6. Only then: the button and the link

- `.github/FUNDING.yml` in the code repository (`github: [ACCOUNT]`): GitHub's "Sponsor" button. Committed only
  after the profile is published.
- The website's "Support OwneetOS" link: a website screen, so mockup and demo first ([[demo-before-code]]),
  texts in the five languages ([[ui-text-and-i18n]]).
- Never anything in the console ([[donations]]).

## Order

Accountant (1) → agreement (2) → GitHub's two-factor sign-in, profile, tiers and text prepared, not published
(3, 4) → privacy line (5) → legal review → W-8BEN and bank data, profile published → button and link (6).
