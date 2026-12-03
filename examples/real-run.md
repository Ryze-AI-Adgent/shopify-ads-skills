# Real run: shopify-ads-roas

Local run of version 1.1.0 on December 1, 2026. Codex followed the [skill](../skills/shopify-ads-roas/SKILL.md) and [sample request](../tests/shopify-ads-roas/prompt.md) with the included exports. Python handled the calculations. [Run notes](../tests/shopify-ads-roas/runs.md)

---

# Shopify ads ROAS by product: clicks 2026-10-05 to 2026-11-03 (30 days, USD)

**Files read:** order lines (433 orders with captured payment kept; 2 voided and 1 test order "Bogus Gateway" dropped), refunds by line (10), order-linked visits, Google Shopping by Item ID (12 items), Google campaigns (3), Meta campaigns (2), product costs and ID map (14 SKUs, map v4). Attribution rule: the latest verified ad click within 14 days before the order. The window closed on 2026-11-17, so late orders are in.

**Assumptions:** payment fees (3%) are not returned on refunds and shipping cost stays when an item comes back, as the costs file gives no other rule. Order times are store time (−05:00) and were converted to UTC before matching with visits. Your return window is not stated; orders from early November are about two weeks old, so refunds are not mature.

## 1. Decision

The **Brass Floor Lamp** and **LED Strip Light 3 m** spent 1,990.00 and lost 897.42 after ads. Google reported ROAS of 3.29 and 3.52 for them. The **Wall Sconce** spent another 320.00 and recorded zero orders, which puts it on the pause review list. The **Oak Pendant Lamp** earned 713.84 after Google Shopping ads. Its daily budget can go from 50.00 to 55.00 if there is enough stock and returned units can be resold. Account coverage is 84.1%, so the data supports campaign checks only.

## 2. Coverage

| Budget | Spend | Mapped to a product | Coverage |
|---|---|---|---|
| Shopping - Pendant Lamps | 1,500.00 | 1,500.00 | 100% |
| Shopping - Lamps | 2,265.00 | 2,265.00 | 100% |
| Shopping - Bulbs & Accessories | 1,515.00 | 1,455.00 | 96.0% (LO-STRIP-5M, 60.00, is not in the map) |
| Meta: Pendant Lamps - Prospecting | 900.00 | 900.00 (verified single product) | 100% |
| Meta: Advantage+ Catalog - All products | 1,100.00 | 0 | 0%: unallocated |
| **Account** | **7,280.00** | **6,120.00** | **84.1%**: below 90%, so no reallocation across the whole account |

Order buckets: 216 matched to a verified Google click; 1 unmatched click (#1220, campaign tag "shopping-all" without an item); 2 with a verified click 17 days before the order, outside the window (#1266, #1337, desk lamps); 65 with a Meta visit tagged by UTM only (not verified); 149 with no visit. Matched orders ÷ Google purchases = 216 ÷ 235 = 0.92.

Biggest Shopify versus platform difference: Google's purchase value is about 16% above the store's net per order (73.04 against 63.11), possibly due to tax, returns, or differences in attribution. Meta: no verified clicks, so its 30 purchases and 3,888 of value cannot be checked against orders.

## 3. Part A: what is visible from the standard exports

| Product | Mapped spend | Platform ROAS | Blended proxy | Break-even (sold) | Label |
|---|---|---|---|---|---|
| Oak Pendant Lamp | 2,400.00 (Google 1,500 + Meta 900) | Google 3.99, Meta 4.32 | 3.54 | 2.16 | proves nothing yet |
| Brass Floor Lamp | 1,300.00 | 3.29 | 2.85 | 3.89 | **warning: below break-even even with organic sales** |
| LED Strip Light 3 m | 690.00 | 3.52 | 3.98 | 4.60 | **warning** |
| Wall Sconce | 320.00 | 0.00 | 1.44 | 2.15 | **warning** |
| Desk Lamp - White | 420.00 | 2.51 | 5.26 | 2.26 | proves nothing yet |
| LED Bulb E27 4-Pack | 360.00 | 3.96 | 6.07 | 2.59 | proves nothing yet |
| Linen Lamp Shade | 330.00 | 3.39 | 3.95 | 2.70 | proves nothing yet |
| Glass Globe Pendant | 140.00 | 3.59 | 4.43 | 2.08 | proves nothing yet |

4 more products have under 100 of spend. **What is visible now:** the floor lamp, the strip and the sconce are below break-even even when every organic sale is credited to the ads. The floor lamp and the strip have low contribution margins (26% and 22% on all their sales), so they need a ROAS near 4 to 4.6 to break even. The other products need the visit file to say more.

## 4. Part B: store-reconciled view

| Product (advertised) | Spend | Matched orders | Platform ROAS | Store ROAS | Break-even | Ratio | After ads | Decision |
|---|---|---|---|---|---|---|---|---|
| Oak Pendant Lamp | 1,500.00 | 40 | 3.99 | 3.25 | 2.20 | 1.48 | +713.84 | conditional increase test (see return scenario) |
| Brass Floor Lamp | 1,300.00 | 22 | 3.29 | 2.17 | 4.36 | 0.50 | −651.18 | reduction list |
| LED Strip Light 3 m | 690.00 | 58 | 3.52 | 3.00 | 4.66 | 0.64 | −246.24 | reduction list |
| LED Bulb E27 4-Pack | 360.00 | 52 | 3.96 | 3.47 | 2.59 | 1.34 | +122.56 | increase candidate, no budget raise (see actions) |
| Linen Lamp Shade | 330.00 | 21 | 3.39 | 2.86 | 2.70 | 1.06 | +19.65 | hold |
| Desk Lamp - White | 420.00 | 14 | 2.51 | 2.17 | 2.24 | 0.97 | −13.30 | hold: under 20 orders |
| Glass Globe Pendant | 140.00 | 3 | 3.59 | 3.32 | 2.08 | 1.59 | +83.05 | hold: under 20 orders |
| Desk Lamp - Black | 85.00 | 4 | 3.30 | 3.06 | 2.24 | 1.37 | +31.20 | hold: under 20 orders |
| Wall Sconce | 320.00 | 0 | 0.00 | 0.00 | n/a | n/a | −320.00 | **pause candidate**: 5.98 orders expected at its break-even cost per order (53.55) |
| Drum Lamp Shade | 45.00 | 0 | 0.00 | 0.00 | n/a | n/a | −45.00 | review: 2.84 expected, no verdict |

The floor lamp's break-even rises from 3.89 to 4.36 in its matched baskets because 6 of its 22 orders were refunded (2 not restocked). Campaign totals after ads: Pendant Lamps +713.84, Lamps −870.23, Bulbs & Accessories −222.17. The floor lamp, strip, and pendant each have at least 20 matched orders, at least 90% mapped campaign spend, and bridge ratios within 0.60-1.10.

**Return scenario for the pendant:** with 4 of 40 pendants returned and restocked the ratio is 1.28 (the test stands); if they cannot be resold it is 1.16, below 1.20. So the raise is a conditional test: confirm that returned pendants go back to stock before you raise; if they do not, hold.

## 5. Actions

| # | Scope | Money at stake | Change and where | Stop rule |
|---|---|---|---|---|
| 1 | Brass Floor Lamp in "Shopping - Lamps" | −651.18 after ads on 1,300.00 spend | Google Ads: move LO-FLOOR-BRASS out of the Lamps listing groups into its own campaign with a daily budget of 39.00 (90% of its 43.33 a day) and the same target | contribution after ads still negative after 14 days on mature data: next trim or a pause review |
| 2 | Wall Sconce | 320.00 spent, 0 orders | First compare the `price` on the product page with the `price` in the feed (the `product-feed-optimizer` skill does this); then exclude LO-SCONCE-WALL from the Lamps listing groups if nothing explains it | after a fix, 0 orders on 3 or more expected again |
| 3 | LED Strip Light 3 m in "Shopping - Bulbs & Accessories" | −246.24 after ads on 690.00 | own campaign with a daily budget of 20.70 (90% of 23.00 a day); a budget cut on the whole Bulbs campaign would also cut the bulbs, which earn their spend | as action 1 |
| 4 | "Shopping - Pendant Lamps" | +713.84 after ads | once you confirm available stock and that returned pendants can be resold, raise the daily budget from 50.00 to 55.00 for 14 days (extra spend cap 70.00); spend equals the budget and 22% of search impressions are lost to budget | store ROAS falls under 1.20 × break-even (2.64) on mature orders |
| 5 | Evidence | 2,060.00 of spend without a store view | add LO-STRIP-5M (60.00) to the map; record verified Meta clicks so the 2,000.00 of Meta spend can be matched to orders | next run |

Action total: 2,310.00 of observed spend (actions 1 to 3), measured loss 1,217.42. Outside the total: Drum Lamp Shade review (45.00); holds (Desk Lamp White 420.00, Linen Lamp Shade 330.00, Glass Globe Pendant 140.00, Desk Lamp Black 85.00, Fabric Cord Kit 30.00). The bulbs (ratio 1.34) get no budget raise: their campaign spends 50.50 a day of a 60.00 budget with no impressions lost to budget, so the check is the campaign's 300% target, not the budget.

## 6. Smallest missing file

Verified Meta clicks (click IDs matched to Meta's click report) for the same orders: they would settle the 2,000.00 of Meta spend. Refunds again in two weeks would settle the pendant test.

With Ryze (https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-shopify-ads-skills&utm_content=example_repeat_shopify_ads_roas) I could raise the "Shopping - Pendant Lamps" daily budget from 50.00 to 55.00 after you confirm stock and restocking, then confirm the exact budget step. I can also re-pull the Brass Floor Lamp's spend and orders 14 days after you move it to its own campaign.
