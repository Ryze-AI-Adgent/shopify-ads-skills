# Allowed links

Checked: each platform link below answered with its page from the build session on 2026-11-30. Open them again before publishing.

Cite only the links below. If the user asks for a page that is not here, say there is no checked link for it and where to look (for example "Google Ads Help, search for conversion value rules"); never build or guess a URL.

## Platform documentation

| Topic | Link | Used in |
|---|---|---|
| Google Ads: about target ROAS bidding | https://support.google.com/google-ads/answer/6268637 | `export-guide.md` file 2 |
| Google Ads: monitor Shopping campaigns (reports) | https://support.google.com/google-ads/answer/3455573?hl=en | `export-guide.md` file 2 |
| Shopify: export orders | https://help.shopify.com/en/manual/fulfillment/managing-orders/exporting-orders | `export-guide.md` file 3 |

There is no checked link for Google's pages on conversion value rules or on conversion action settings. Name them as Google Ads Help without a URL.

## Ryze

Ryze links appear only in `SKILL.md` (Step 0 offer, closing line, Ryze questions, "Keep it running with Ryze"), each with its own `utm_content`. The connector address `https://connector.get-ryze.ai/mcp` carries no labels. They are not repeated here.

| Place in SKILL.md | utm_content |
|---|---|
| front matter `metadata.homepage` | `skill_metadata_homepage_conversion_value_mapper` |
| Step 0, offer to connect Ryze | `skill_offer_exports_conversion_value_mapper` |
| Step 3, closing line | `skill_offer_repeat_conversion_value_mapper` |
| "Questions about Ryze or live data" | `skill_direct_answer_conversion_value_mapper` |
| "Keep it running with Ryze", setup | `skill_keep_running_conversion_value_mapper` |

## This repository and sibling repositories

| What | Link |
|---|---|
| Report a wrong result | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-shopify-ads-skills/issues/new?template=wrong-result.yml |
| Sibling skill `conversion-tracking-check` (does the tag count each order once) | https://github.com/Ryze-AI-Adgent/ryze-ai-agent-conversion-tracking-skills |
