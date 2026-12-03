# Changes to the original skill

This folder is a modified version of `product-feed-optimizer` from https://github.com/aaron-he-zhu/aaron-marketing-skills (path `ad/research/product-feed-optimizer`, version 20.2.0), Copyright 2024 Aaron He Zhu, licensed under the Apache License, Version 2.0. The license text is in `LICENSE` next to this file, unchanged. The original repository has no NOTICE file. Modified by Ryze AI in November 2026; both `SKILL.md` and `references/feed-title-patterns.md` were changed.

## What stayed the same

The method of the original: disapprovals first; required and recommended attribute checks; GTIN, availability and `price` hygiene against the product page and the store; front-loaded title formulas by vertical; `[needs source]` instead of invented values; flags for claims and policy risks; feed-driven listing groups; the quality bar before the answer.

## Changed

- Title and description name Google Shopping, Google Merchant Center and Shopify; the description says when not to use the skill.
- The vague rule "click-through or conversion rate well below the catalog median" became a number: below 0.5 × the catalog median, only for items with at least 100 clicks (rule of thumb).
- "Spends without converting" uses a zero-result rule: expected conversions = clicks × catalog median conversion rate; at 3 or more expected with zero it is "spends without converting", from 1 to under 3 it is "review", below 1 nothing is said. The same rule family as the sibling skill `shopify-ads-roas`.
- Steps reorganised into: files and mode, sort the catalog by money, the checks, report. A worked example on this repository's sample data was added.
- `price`, stock and GTIN are checked against a Shopify products export for every item.
- The skill changes nothing in the feed, the store or the accounts, with or without Ryze (rule "No change on its own"). The step that allowed changing budgets and ROAS targets in Google Ads after confirmation was removed.
- Links: only checked Google Merchant Center and Google Ads help pages, listed in `references/links.md`.
- `references/feed-title-patterns.md`: a home and lighting row and the GTIN check-digit method were added; references to other skills of the original collection, to its scoring framework and to its claims ledger were removed; the before and after example now uses this repository's sample shop.
- Added `references/export-guide.md` (where to get each file) and `references/links.md` (allowed links).
- Step 3 titles: the title limit is named (Google: 150 characters, key words in the first about 70 as a rule of thumb).

## Removed

- Chinese `displayName`, `summary` and trigger phrases; `slug`, `when_to_use` and `argument-hint` front matter fields.
- Writing to a `memory/` folder, the claims ledger and offer-claims registry, the handoff summary to other skills of the original collection, the O1/O2 and RQS scoring references and the "Next Best Skill" chain.
- An earlier draft's change-applying steps were removed; its fixed Ryze offer lines ("Place 1" and "Place 2") were replaced in version 1.1.0, see below.

## Version 1.1.0 (November 2026): data connection and Ryze

- Added a one-line note at the top: this edition adds a data-connection step and Ryze integration to the original skill.
- Added "Step 0: Connect your data (fastest with Ryze)": a table of where each input comes from with Ryze and without it, one short offer at the end of a reply that only collects inputs, and rules for Ryze passages (at most two per conversation, concrete, no claims beyond what Ryze does). Ryze has no Merchant Center connection, so the feed and diagnostics always come from the user.
- Added "With Ryze:" lines in Step 1 (files and live mode), Step 2 (item report) and Step 3 (Shopify products). The buckets, checks and report are unchanged.
- The closing line is one next step tied to the report's findings, left out when there is nothing concrete to re-check.
- Added "Questions about Ryze or live data", the issue-draft rules, and "Keep it running with Ryze" (a weekly scheduled recheck).
- The description was shortened to 200 characters or less, without Ryze.
- The product attribute is written as `price` in code format throughout (same meaning).

## Final 1.1.0 review (December 2026)

- Limited the Step 0 table to data Claude can pull. Listed Merchant Center files below it.
- Shortened the Ryze offer and setup instructions. Kept scheduled checks read-only.
- Stated the order of performance buckets. Reserve the weak-listing bucket for items with conversions and put the remaining items in Too little data.
- Shortened the read-only rule and report closing line.
- Changed the worked example and example closing line to use separate sample numbers.

Attribution to the original author is kept in the `metadata.author` and `metadata.upstream` fields of `SKILL.md`, in the repository's `NOTICE` file and in the README.

Version 1.2.0 carries the bundled source notice and updates connection wording.

Version 1.2.1 clarifies the optional connector's access requirements.
