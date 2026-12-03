# Ryze AI connector

Use the Ryze connector to read live Google Ads, Meta Ads, and Shopify data in Claude. The tools depend on the accounts you connect. Ryze also connects Microsoft Ads, LinkedIn Ads, TikTok Ads, Reddit Ads, GA4, Search Console, and Google Business Profile. The Ryze app can run ad and SEO checks and schedule reports.

## Connect

At the Claude Code prompt, after adding this repository's marketplace:

```
/plugin install ryze-connector@shopify-ads-skills
```

In Claude.ai or Claude Desktop, go to **Settings → Connectors → Add custom connector** and add `https://connector.get-ryze.ai/mcp`. Connect your accounts in Ryze, then start a new chat. [Ryze setup guide](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-shopify-ads-skills&utm_content=connector_readme_claude)

## Permissions

**No change on its own.** Only Shopify Ads ROAS can change a budget, one step at a time after you confirm the campaign and amount in chat. Set write and delete tools to **Needs approval**. [Ryze permissions](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-shopify-ads-skills&utm_content=connector_readme_permissions)

To remove the Claude Code plugin, run `/plugin uninstall ryze-connector@shopify-ads-skills`.
