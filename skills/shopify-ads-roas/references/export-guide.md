# Shopify ads ROAS export guide

How to give the user the export instructions, and which columns each file needs. Use one period for every file: the click period (default 30 complete days that ended at least one attribution window ago). Order lines and visits cover the click period plus the attribution window (default 14 days), so late orders are in.

Column names can differ slightly from the names below. Map them by meaning.

## File 1. Shopify order lines

Shopify admin > Orders > Export, "Export orders by date", CSV. Shopify's help page: https://help.shopify.com/en/manual/fulfillment/managing-orders/exporting-orders. Large exports may be emailed to the store owner.

| Column | Why |
|---|---|
| Name (order number) | join key with refunds and visits |
| `Paid at`, `Created at` | period and click-to-order time |
| Financial Status, Payment Method | keep orders with captured payment, drop voided and test orders |
| Lineitem sku, Lineitem name, Lineitem quantity, `Lineitem price`, Lineitem discount | net sales by product |
| Currency | one currency per report |

Remove emails, names, phone numbers and addresses before uploading; the order number is enough.

## File 2. Ad spend by product

**Google Shopping, by Item ID.** Google Ads > Campaigns > Insights and reports > Report editor, or the predefined Shopping reports, then add Item ID and download. Google's help page on Shopping reports: https://support.google.com/google-ads/answer/3455573?hl=en. Columns: Item ID, Campaign, Impressions, Clicks, Cost, Conversions, Conv. value. Segment or filter by conversion action so the Conversions column holds purchases only.

**Meta Ads, by campaign.** Ads Manager > Campaigns tab, set the date range, columns Campaign name, Amount spent, Purchases, Purchases conversion value, Attribution setting; then export the table (Meta's help page, may need a login: https://www.facebook.com/business/help/205067636197240). Spend from a catalog campaign is mapped to products only if the report really splits spend by product; otherwise the campaign stays unallocated unless it advertises exactly one product.

## File 3. Product costs and ID map

Usually a spreadsheet the merchant keeps. One row per SKU:

| Column | Example |
|---|---|
| Variant SKU | LO-PEND-OAK |
| Unit cost (cost of goods at the time of sale) | 48.00 |
| Shipping and fulfilment per unit | 12.00 |
| Payment fee rate | 3% |
| Other variable cost per unit or per order | 0.00 |
| Google item ID (as in the feed) | LO-PEND-OAK |
| Meta campaign that advertises only this product (if verified) | Pendant Lamps - Prospecting |
| Map version and dates in force | v4, from 2026-10-01 |

Shopify stores a "Cost per item" on each variant; it can be used for unit cost if it is kept up to date.

## File 4. Refunds by line

The standard order export puts the refunded amount on the order, not on the line. Ask for a list from the store's records or the order pages: order number, SKU, refunded quantity, refund amount, refund date, restocked yes or no.

## File 5. Order-linked visits (for decisions)

For a few orders, open the order in Shopify and use the conversion summary to see the visits before the purchase (https://help.shopify.com/en/manual/fulfillment/managing-orders/analytics/conversion-summary). For a full audit, use first-party logs that join visits to orders. Columns: order number, visit time (UTC), utm_source, utm_medium, utm_campaign, utm_content (the item ID), and whether the ad click was verified (its click ID matched the ad platform's click report). A UTM tag alone is not verification. The worksheet in `order-to-click.md` shows the matching.

Shopify's marketing reports (https://help.shopify.com/en/manual/reports-and-analytics/shopify-reports/report-types/default-reports/marketing-reports) are a useful cross-check by campaign, but they cannot replace order-level matching.

## File 6. Google Ads campaigns (for budget steps)

Campaigns tab, same period. Columns: Campaign, Budget, Cost, Avg. daily cost, Search lost IS (budget), Bid strategy type, Target ROAS.

To reconcile totals with Shopify's own figures, use Analytics > Reports > Total sales by product variant (https://help.shopify.com/en/manual/reports-and-analytics/shopify-reports/report-types/default-reports/sales-report).
