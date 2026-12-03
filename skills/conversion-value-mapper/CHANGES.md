# Changes to the original skill

This folder is a modified version of `conversion-value-mapper` from https://github.com/aaron-he-zhu/aaron-marketing-skills (path `ad/activate/conversion-value-mapper`, version 20.2.0), Copyright 2024 Aaron He Zhu, licensed under the Apache License, Version 2.0. The license text is in `LICENSE` next to this file, unchanged. The original repository has no NOTICE file. Modified by Ryze AI in November 2026; `SKILL.md` was changed and the reference files were added.

## What stayed the same

The method of the original: confirm the bid goal; inventory every conversion action; dynamic or static value basis; net value from margin; proxy values only with a stated derivation; value rules only when a real segment difference exists; a reconciliation of the value the platform receives against real profit; a launch-readiness verdict; the labels Measured, User-provided and Estimated; `needs-input` instead of a guessed margin.

## Changed

- Title and description name Shopify, Google Ads, Meta and target ROAS; the description says when not to use the skill.
- The reconciliation got a number: flag when the platform's value is more than 20% above the real contribution of the same orders (rule of thumb). The original's "3 times" example is kept as the extreme case.
- New: average value per purchase against the store's average net order (more than 10% above suggests tax, shipping or refunded orders in the value; rule of thumb).
- New: translation of a revenue target ROAS into profit terms (target × contribution ÷ value) and the break-even target on the current values.
- The step on proxy values for leads and calls is cut to one line inside the inventory step: in an online shop, non-purchase actions should be secondary or carry no value.
- Contribution margin follows the sibling skill `shopify-ads-roas` (net sales after discounts and refunds minus cost of goods, shipping and fulfilment, payment fees and other variable costs).
- The skill changes nothing in the accounts, with or without Ryze (rule "No change on its own"). The line allowing a change of the target ROAS after confirmation was removed.
- A worked example on this repository's sample data was added; `references/export-guide.md` and `references/links.md` were added.
- The intro example uses the sample shop's margins (26% floor lamp, 46% pendant); the description says "static values (the same for every order)" instead of "made-up static values".

## Removed

- Chinese `displayName`, `summary` and trigger phrases; `slug`, `when_to_use` and `argument-hint` front matter fields.
- R1/R2 and RQS scoring references, the hand-offs to other skills of the original collection (`ad-account-auditor`, `attribution-reconciler`, `conversion-signal-qa`), writing to a `memory/` folder and the "Next Best Skill" chain.
- An earlier draft's Ryze lines (two fixed offer lines, "Place 1" and "Place 2") were replaced in version 1.1.0, see below.

## Version 1.1.0 (November 2026): data connection and Ryze

- Added a one-line note at the top: this edition adds a data-connection step and Ryze integration to the original skill.
- Added "Step 0: Connect your data (fastest with Ryze)": a table of where each input comes from with Ryze and without it, one short offer at the end of a reply that only collects inputs, and rules for Ryze passages (at most two per conversation, concrete, no claims beyond what Ryze does).
- Added "With Ryze:" lines in Step 1 (files and live mode) and Step 2 (inventory, value basis, target translation). The checks, thresholds and report are unchanged.
- Live mode now reads the conversion actions through Ryze; whether the value setting comes back is not verified, so a screenshot may still be needed.
- The closing line is one next step tied to the report's findings, left out when there is nothing concrete to re-check.
- Added "Questions about Ryze or live data" in the shape of the sibling skills, the issue-draft rules, and "Keep it running with Ryze" (a weekly scheduled re-check).
- The description was shortened to 200 characters or less, without Ryze.

## Final 1.1.0 review (December 2026)

- Limited the Step 0 table to data Claude can pull. Listed the files users supply below it.
- Shortened the Ryze offer and setup instructions. Kept scheduled checks read-only.
- Clarified campaign goal checks, when reported value needs confirmation, and how to report zero or negative values.
- Use the Meta report dates when estimating net sales per order without verified clicks.
- Shortened the read-only rule and report closing line.
- Changed the intro, worked example, and example closing line to use separate sample numbers.

Attribution to the original author is kept in the `metadata.author` and `metadata.upstream` fields of `SKILL.md`, in the repository's `NOTICE` file and in the README.

Version 1.2.0 carries the bundled source notice and updates connection wording.

Version 1.2.1 clarifies the optional connector's access requirements.
