<!-- ryze-readme-header-v7 -->

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-shopify-ads-skills&amp;utm_content=readme_logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/ryze-wordmark-dark.png">
      <img alt="Ryze AI" src="assets/ryze-wordmark-light.png" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Ryze AI - Shopify ads Claude skills</h1>

<p align="center">Match Shopify product IDs and costs to Google Shopping spend. Use the results to group products by margin, calculate break-even ROAS, and review product groups.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-ryze-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.get-ryze.ai/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=ryze-ai-agent-shopify-ads-skills&amp;utm_content=readme_badge"><img alt="Ryze AI" src="https://img.shields.io/badge/Ryze_AI-FF6B35"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-and-ryze.gif" width="1280" height="640" alt="Ryze AI - Shopify ads Claude skills workflow comparison"></p>

| Capability | Without [Ryze](https://www.get-ryze.ai/) | With [Ryze](https://www.get-ryze.ai/) |
| --- | :---: | :---: |
| Compare product margins against uploaded ad and cost data | ✅ | ✅ |
| Check custom labels from product and feed exports | ✅ | ✅ |
| Plan promotions using supplied product and campaign evidence | ✅ | ✅ |
| Read available connected Shopify order totals | ❌ | ✅ |
| Read available connected Google Ads or Meta Ads performance | ❌ | ✅ |
| Apply an eligible budget step after explicit approval | ❌ | ✅ |

These skills compare product margins and Shopping ad results from exports without Ryze. [Connect Ryze](https://help.get-ryze.ai/claude/connect) to save time pulling store and ad data from connected accounts.

## Quick start

Run the margin check with sample product costs and IDs from one snapshot and a Google Shopping item export in the same currency. This example calculates contribution at list price, before refunds and discounts.

```sh
python skills/shopping-custom-labels/check_labels.py examples/data/product-costs-and-map.csv examples/data/google-shopping-items.csv
```

`LO-PEND-OAK` matches its Shopify SKU, gets the label `margin-high`, and has a break-even ROAS of 2.13x. `LO-STRIP-5M` has 60.00 in spend and has no match. Review the ID before using the labels.

## Install in Claude Code

Copy the extracted skill folders into the project where you want to use them. From the repository root in PowerShell, replace the example path with your project:

```powershell
$project = '/path/to/your-project'
New-Item -ItemType Directory -Force "$project/.claude/skills" | Out-Null
Copy-Item -Path './skills/*' -Destination "$project/.claude/skills" -Recurse
Set-Location $project
claude
```

Open `/shopping-custom-labels` and provide the relevant input files or paths. Each ZIP contains one skill folder. Copy it into the same project directory. Review any files you share and remove secrets and customer identifiers. Claude Code runs local tools in the project and may send prompt and tool context to the configured model service. The standalone Python example reads local files without calling a model. [Claude Code skill discovery](https://code.claude.com/docs/en/skills)

## Five skills

- [conversion-value-mapper](skills/conversion-value-mapper/SKILL.md) · Reconcile purchase conversion definitions and value mappings.
- [product-feed-optimizer](skills/product-feed-optimizer/SKILL.md) · Prioritize feed and Merchant Center issues.
- [shopify-ads-roas](skills/shopify-ads-roas/SKILL.md) · Compare ad platform ROAS with store figures and contribution margin.
- [shopify-promo-planner](skills/shopify-promo-planner/SKILL.md) · Estimate the impact of a discount on contribution and break-even ROAS.
- [shopping-custom-labels](skills/shopping-custom-labels/SKILL.md) · Map costs and item IDs to margin, sales and stock labels.

## Optional hosted access

Provide your product ID map and the costs that applied during the period you're reviewing. Optional [Ryze](https://www.get-ryze.ai/) access can supply some Shopify orders and ad data. Review granted scopes and dates. Supply missing refunds, costs and feed diagnostics separately. A live budget change requires explicit confirmation of the campaign and amount. The [Ryze connector setup](connector/README.md) is separate from the local Python check. Review account scopes, service terms and data handling before authorizing a connection. Live data tools require an active [Ryze](https://www.get-ryze.ai/) plan or trial. Review the current [trial and billing terms](https://www.get-ryze.ai/refund-policy?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-shopify-ads-skills&utm_content=readme_access_terms).

For Claude.ai or Claude Desktop, enable code execution where available and open **Customize → Skills → + → Create skill → Upload a skill**. Upload one ZIP per skill. Files attached there are shared with the hosted service and subject to your workspace settings. [Anthropic's custom skills guide](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

[Google Merchant Center custom labels](https://support.google.com/merchants/answer/6324473) · [Sample inputs and reports](examples/README.md) · [License](LICENSE) · [Attribution and trademarks](NOTICE)

## Related [Ryze](https://www.get-ryze.ai/) repositories

- [Ryze AI - Shopify MCP and Claude skills for store analytics](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-shopify-mcp): Claude skills to analyze Shopify orders, refunds, customer cohorts and product performance, with an offline CSV path.
- [Ryze AI - Technical SEO Claude skills](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-technical-seo-claude-skills): Claude skills to audit crawl findings, indexing, internal links and Product schema with local examples.
- [Ryze AI - Google Ads Claude Skills for Audits, Search Terms, Smart Bidding, Performance Max, and Budget Pacing](https://github.com/Ryze-AI-Adgent/ryze-ai-agent-google-ads-skills): Google Ads Claude skills by [Ryze AI](https://www.get-ryze.ai/) for account audits, search terms, Smart Bidding, and Performance Max.

## License

[MIT](LICENSE)

See [NOTICE](NOTICE) for attribution.

---

<p align="center"><a href="https://www.get-ryze.ai/">Ryze AI</a> · <a href="https://help.get-ryze.ai/">Help Center</a></p>
