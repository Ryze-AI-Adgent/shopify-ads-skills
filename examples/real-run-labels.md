# Recorded answer: shopping-custom-labels on the sample exports

Local run of version 1.1.0 on December 1, 2026. Codex followed the [skill](../skills/shopping-custom-labels/SKILL.md) and [sample request](../tests/shopping-custom-labels/prompt.md) with the included exports. Python handled the calculations. [Run notes](../tests/shopping-custom-labels/runs.md)

---

## Summary

Period 2026-10-05 to 2026-11-03 (30 days, payment dates), USD. 14 Shopify variants labelled from orders with captured payment (2 voided orders and 1 test order dropped). The biggest gap: the LED Strip Light 3 m breaks even at ROAS 4.29 (23.3% contribution margin at list `price`), but its campaign "Shopping - Bulbs & Accessories" aims at 300%, so hitting the target loses money on it; it spent 690.00 for 64 conversions. With an item that is not in the store and an out-of-stock shade, 795.00 of spend sits in the findings below. Margins use list amounts before discounts and returns.

## Labels

| SKU | Margin | Break-even ROAS | Units (30 days) | Stock | Days of stock | custom_label_0 | custom_label_1 | custom_label_2 | custom_label_3 |
|---|---|---|---|---|---|---|---|---|---|
| LO-PEND-OAK | 47.0% | 2.13 | 72 | 42 | 17.5 | `margin-high` | `sales-top` | `stock-low` | `price-100-plus` |
| LO-FLOOR-BRASS | 35.9% | 2.79 | 27 | 18 | 20.0 | `margin-mid` | `sales-top` | `stock-low` | `price-100-plus` |
| LO-DESK-WHT | 44.7% | 2.24 | 35 | 35 | 30.0 | `margin-high` | `sales-top` | `stock-ok` | `price-30-99` |
| LO-DESK-BLK | 44.7% | 2.24 | 8 | 12 | 45.0 | `margin-high` | `sales-steady` | `stock-ok` | `price-30-99` |
| LO-SCONCE-WALL | 46.6% | 2.15 | 4 | 20 | 150.0 | `margin-high` | `sales-slow` | `stock-ok` | `price-100-plus` |
| LO-GLOBE-PEND | 48.0% | 2.08 | 4 | 9 | 67.5 | `margin-high` | `sales-slow` | `stock-ok` | `price-100-plus` |
| LO-ARC-FLOOR | 40.8% | 2.45 | 2 | 6 | 90.0 | `margin-high` | `sales-slow` | `stock-ok` | `price-100-plus` |
| LO-KIDS-MOON | 45.6% | 2.19 | 8 | 50 | 187.5 | `margin-high` | `sales-steady` | `stock-ok` | `price-30-99` |
| LO-BULB-E27-4 | 38.7% | 2.59 | 91 | 300 | 98.9 | `margin-mid` | `sales-top` | `stock-ok` | `price-under-30` |
| LO-BULB-E14-2 | 34.5% | 2.90 | 7 | 140 | 600.0 | `margin-mid` | `sales-steady` | `stock-ok` | `price-under-30` |
| LO-STRIP-3M | 23.3% | 4.29 | 76 | 210 | 82.9 | `margin-low` | `sales-top` | `stock-ok` | `price-30-99` |
| LO-SHADE-LINEN | 37.0% | 2.70 | 29 | 25 | 25.9 | `margin-mid` | `sales-top` | `stock-ok` | `price-30-99` |
| LO-SHADE-DRUM | 40.6% | 2.46 | 4 | 0 | 0.0 | `margin-high` | `sales-slow` | `stock-out` | `price-30-99` |
| LO-CORD-KIT | 44.4% | 2.25 | 7 | 60 | 257.1 | `margin-high` | `sales-steady` | `stock-ok` | `price-under-30` |

Thresholds (rules of thumb): margin 40% and 30%; sales 20, 5 and 1 units; stock under 21 days; `price` 30 and 100. `custom_label_4` is left unused for a sale tag.

## Supplemental feed

Download [custom-labels.tsv](custom-labels.tsv) and add it in Merchant Center as a supplemental data source linked to the main product source (Merchant Center Help, "supplemental data sources"; no checked link). Labels follow Google's custom label attribute: five labels, up to 1,000 values each, never shown to shoppers (https://support.google.com/merchants/answer/6324473).

```
id	custom_label_0	custom_label_1	custom_label_2	custom_label_3
LO-PEND-OAK	margin-high	sales-top	stock-low	price-100-plus
LO-FLOOR-BRASS	margin-mid	sales-top	stock-low	price-100-plus
LO-DESK-WHT	margin-high	sales-top	stock-ok	price-30-99
LO-DESK-BLK	margin-high	sales-steady	stock-ok	price-30-99
LO-SCONCE-WALL	margin-high	sales-slow	stock-ok	price-100-plus
LO-GLOBE-PEND	margin-high	sales-slow	stock-ok	price-100-plus
LO-ARC-FLOOR	margin-high	sales-slow	stock-ok	price-100-plus
LO-KIDS-MOON	margin-high	sales-steady	stock-ok	price-30-99
LO-BULB-E27-4	margin-mid	sales-top	stock-ok	price-under-30
LO-BULB-E14-2	margin-mid	sales-steady	stock-ok	price-under-30
LO-STRIP-3M	margin-low	sales-top	stock-ok	price-30-99
LO-SHADE-LINEN	margin-mid	sales-top	stock-ok	price-30-99
LO-SHADE-DRUM	margin-high	sales-slow	stock-out	price-30-99
LO-CORD-KIT	margin-high	sales-steady	stock-ok	price-under-30
```

These labels reflect the 30-day sales period and the stock in the export. Refresh them every week or two.

## Findings, by spend

1. **LO-STRIP-3M: target below break-even.** Break-even ROAS 4.29, campaign target 300%, spend 690.00, 64 conversions. Hitting the target loses money on every strip sale, before returns. If the purchase value Google receives includes tax, the gap is bigger (`conversion-value-mapper` checks it).
2. **LO-STRIP-5M: spends but is not in the store or the ID map.** 60.00, 1 conversion, no label possible. Exclude it by item ID in the "Shopping - Bulbs & Accessories" listing group, or remove it from the feed.
3. **LO-SHADE-DRUM: out of stock with spend.** 45.00, 0 conversions, 0 in stock. Check that the feed says `out_of_stock` for it (`product-feed-optimizer`).
4. **Top sellers low on stock.** Oak Pendant Lamp: 42 in stock, 17.5 days at 72 a month. Brass Floor Lamp: 18 in stock, 20.0 days. Check restock dates before any budget increase on the pendant's own campaign (the budget decision is `shopify-ads-roas`).
5. **Sellers with no Shopping row.** Arc Floor Lamp (40.8%, 2 sold), Moon Night Light (45.6%, 8 sold), LED Bulb E14 Candle 2-Pack (34.5%, 7 sold) had no impressions in the report. Check whether they are in the feed, approved, or excluded in a listing group.

## Campaign split

| Group | Products | Shopping conversions | Spend | Blended break-even | Highest item break-even | Lowest target that covers the group |
|---|---|---|---|---|---|---|
| Oak Pendant Lamp (own campaign, keep) | LO-PEND-OAK | 46 | 1,500.00 | 2.13 | 2.13 | above 213% (current 400%) |
| `margin-high` without the pendant | 8 products | 24 | 1,040.00 | 2.23 | 2.46 (Drum Lamp Shade) | below 30 conversions: joins `margin-mid` |
| `margin-mid` (with the high-margin group merged in) | 12 products | 124 | 3,030.00 | 2.52 | 2.90 (LED Bulb E14 Candle 2-Pack) | above 290% |
| `margin-low` | LO-STRIP-3M | 64 | 690.00 | 4.29 | 4.29 | above 429% |

So: keep the pendant campaign; replace "Shopping - Lamps" and "Shopping - Bulbs & Accessories" with one campaign for `custom_label_0` = `margin-high` or `margin-mid` and a target above 290% (both current targets, 350% and 300%, already clear it), and one for `margin-low` with a target above 429%. Inside each, exclude `stock-out` with `custom_label_2`. The targets are your decision; this plan sets nothing.

## Where to make each change

- Merchant Center: add `custom-labels.tsv` as a supplemental data source.
- Google Ads > Shopping campaigns > listing groups: subdivide by custom label 0 and exclude LO-STRIP-5M; campaign settings: bid strategy target ROAS (how it works: https://support.google.com/google-ads/answer/6268637).

With Ryze (https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-shopify-ads-skills&utm_content=example_repeat_shopping_custom_labels) I could re-pull the Shopping item report and your Shopify orders in two weeks and tell you which products changed tier, starting with the Oak Pendant Lamp's stock.
