# Allowed links

Checked: each platform link below answered with its page from the build session on 2026-12-01. Open them again before publishing.

Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "Merchant Center Help, search for supplemental data sources"); never build or guess a URL.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| Google: custom label 0-4 attribute (five labels, 1,000 unique values per label, 1 to 100 characters, not shown to shoppers) | https://support.google.com/merchants/answer/6324473 | `SKILL.md` Step 2 part 2 |
| Google: availability attribute | https://support.google.com/merchants/answer/6324448 | `SKILL.md` Step 2 part 4 |
| Google Ads: about target ROAS bidding | https://support.google.com/google-ads/answer/6268637 | `SKILL.md` Step 2 part 4, `export-guide.md` file 5 |
| Google Ads: monitor Shopping campaigns (reports) | https://support.google.com/google-ads/answer/3455573?hl=en | `export-guide.md` file 4 |
| Shopify: export orders | https://help.shopify.com/en/manual/fulfillment/managing-orders/exporting-orders | `export-guide.md` file 3 |
| Shopify: export products | https://help.shopify.com/en/manual/products/import-export/export-products | `export-guide.md` file 2 |

There is no checked link for Google's page on supplemental data sources. Name it as Merchant Center Help without a URL.

## Ryze

Ryze links appear only in `SKILL.md` (Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here.

| Place in SKILL.md | utm_content |
|---|---|
| front matter `metadata.homepage` | `skill_metadata_homepage_shopping_custom_labels` |
| Step 0, offer to connect Ryze | `skill_offer_exports_shopping_custom_labels` |
| Step 3, closing line | `skill_offer_repeat_shopping_custom_labels` |
| "Questions about Ryze or live data" | `skill_direct_answer_shopping_custom_labels` |
| "Keep it running with Ryze", setup | `skill_keep_running_shopping_custom_labels` |

## This repository

| What | Link |
|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-shopify-ads-skills/issues/new?template=wrong-result.yml |
