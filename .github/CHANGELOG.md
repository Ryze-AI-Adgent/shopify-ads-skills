# Changelog

## 1.2.1 (2026-12-02)

- Clarified when optional Ryze access requires an active plan or trial.

## 1.2.0 (2026-12-02)

- Added a reproducible offline first run and project-local skill installation.
- Bundled licenses and notices with individual skills.

## [1.1.0] - 2026-12-01

### Added

- Shopping Custom Labels builds a supplemental feed from product margins, sales, and stock. It shows where the campaign target falls below break-even.
- Shopify Promotion Planner checks how discounts change product and campaign break-even ROAS.
- Added sample data, run reports, and checks for both skills.

### Changed

- Each skill starts with the files Claude can pull through Ryze and the files you supply. Each ends with a way to repeat the check.
- Shopify Ads ROAS can apply one budget step after you confirm the campaign and exact amount. Scheduled checks and the other four skills read account data.
- The budget check now tests whether the proposed amount moves the current budget in the intended direction.
- The conversion value check uses orders from the Meta report period for its estimate. Campaign goals and the source of the purchase value are marked for confirmation.
- The feed, label, and promotion skills now handle missing data and zero contribution explicitly.
- Updated the README, the comparison animation, the release archives, and the five sample runs.

## [1.0.1] - 2026-11-30

Short descriptions for the Claude.ai archives:
- `shopify-ads-roas`: Shopify ads ROAS skill for Claude: profit and break-even ROAS by product from Shopify, Google Shopping and Meta exports. Read only.
- `product-feed-optimizer`: Google Shopping feed skill for Claude: Merchant Center disapprovals, `price` and stock against Shopify, better titles. Read only.
- `conversion-value-mapper`: Shopify conversion values for target ROAS: checks that Google Ads and Meta bid on profit, not revenue. Read only.

### Added
- One recorded run of each skill on the sample data (`examples/real-run.md`, `examples/real-run-feed.md`, `examples/real-run-values.md`), entries in `tests/<skill>/runs.md` and `expected.py` scripts that recompute every number.
- A worked example with numbers from the sample data in each `SKILL.md`.

### Changed
- Skill titles and descriptions name Shopify, Google Shopping, Merchant Center, Meta and Claude, and say when not to use each skill.
- README rewritten in plain, short English: title and first lines name Shopify, ads, ROAS and Claude; one install section for Claude Code and Claude.ai; the animation sits above the "On your own or with Ryze AI" table; a short FAQ.
- `shopify-ads-roas`: when refunds are not mature and only the restocked return scenario keeps the ratio above 1.20, the increase is a conditional test (raise only after the user confirms returns can be resold). The sample pendant is now a conditional test.
- `product-feed-optimizer`: the title step names Google's 150-character limit.
- Intro examples use the sample shop's real margins (26% floor lamp, 46% pendant).
- Maintainer notes name only the tested agents (Claude Code, Claude.ai and Claude Desktop); unused Cursor and Gemini logos removed.

## [1.0.0] - 2026-11-30

Short description for the Claude.ai archive: Shopify ads skills: ROAS by product, Google Shopping feed fixes and conversion values for target ROAS, from your exports. Read only.

### Added
- `shopify-ads-roas`: ROAS and contribution by Shopify product, with a fast path from standard exports and a store-reconciled view with budget decisions. Based on Ryze AI's earlier Shopify ads ROAS plugin skill (MIT).
- `product-feed-optimizer`: Merchant Center disapproval triage, `price`, stock and GTIN checks against Shopify, title rewrites ordered by spend. Adapted from Aaron He Zhu's Apache-2.0 skill.
- `conversion-value-mapper`: conversion action inventory, margin-based purchase values, reconciliation of platform value with real contribution, profit-equivalent targets. Adapted from Aaron He Zhu's Apache-2.0 skill.
- Sample exports for an invented lighting shop and expected results in `tests/`.
- Plugin for Claude Code, extension for Gemini CLI, install through `npx skills` for Cursor and Codex (Codex not tested).
- `ryze-connector` plugin in the same marketplace: the Ryze AI connector.
