---
type: decision
description: "OwneetOS takes donations through GitHub Sponsors on the owner's account, shared equally with Danidepadawan; shown on the website and GitHub only, never in the console."
area: product
status: active
decided: 2026-12-08
updated: 2026-12-08
tags: [decision, product, legal]
---
# Donations

- **OwneetOS takes donations** (owner, 2026-12-08, [[step-7.10-donations-choice]]).
- **Through GitHub Sponsors**, the "Sponsor" button of the code repository. GitHub keeps the donors' data:
  OwneetOS collects none and needs no server of its own ([[product-invariants]], [[legal-compliance]]).
- **Shown only on the website and on GitHub, never in the console**: a request for money inside the interface would
  be close to advertising.
- **Who receives them (owner and Danidepadawan, 2026-12-08):** the owner's account receives them, and the two
  authors share them equally between themselves. The owner asked about PayPal: GitHub Sponsors does not pay out to
  PayPal (only a bank account, Stripe Connect or a fiscal host): **the payouts go to the owner's bank account**
  (owner, 2026-12-08). The owner sets up GitHub Sponsors (bank details, tax data) himself.
- **Taxes:** donations received by a person are income in Italy; the project's accountant is consulted before they
  are switched on, and the legal review covers them ([[step-7.5-legal-review-before-the-public-launch]]).

## Why

The alternatives were GitHub Sponsors, Open Collective, Liberapay and Ko-fi / Buy Me a Coffee. GitHub Sponsors
was chosen because the code already lives on GitHub and it needs no new account to run. Open Collective, the one
made for groups, was turned down: the owner found that its good reviews read as written by AI, while people's own
reviews are poor.

## Creates

- Guards: none.
- Best practices: none.
- Technical analysis: [[donations-setup]] (how they are switched on legally).
- Steps: [[step-7.10-donations-choice]] (this choice); the Sponsor button and the website's link come after the
  recipient is chosen; [[step-7.5-legal-review-before-the-public-launch]] reviews them.

## History

| Date | Decision |
|---|---|
| 2026-12-08 | Donations through GitHub Sponsors, on the website and GitHub only, never in the console; the recipient still open; the accountant consulted. |
| 2026-12-08 | The owner's account receives the donations, shared equally with Danidepadawan; GitHub Sponsors pays no PayPal account, so the payout method is still open. |
| 2026-12-08 | The payouts go to the owner's bank account (GitHub Sponsors, no PayPal). |
