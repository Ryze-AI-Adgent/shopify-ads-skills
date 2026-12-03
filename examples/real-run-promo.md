# Recorded answer: shopify-promo-planner on the sample files

Local run of version 1.1.0 on December 1, 2026. Codex followed the [skill](../skills/shopify-promo-planner/SKILL.md) and [sample request](../tests/shopify-promo-planner/prompt.md) with the included exports. Python handled the calculations. [Run notes](../tests/shopify-promo-planner/runs.md)

---

## Verdict

The sale runs 4 days, 2026-12-11 to 2026-12-14, with sale `price` values on 7 products. Two products have room at their current targets: the Oak Pendant Lamp at 20% off and the Desk Lamp - White at 10% off stay well under their targets. Three lose money at their current targets: the Brass Floor Lamp at 25% off, the LED Bulb E27 Warm White 4-Pack at 15% and the Linen Lamp Shade at 20%. The LED Strip Light at 30% off loses 2.20 on every unit before any ad spend. LO-STRIP-5M has no cost (`needs-input`). At the planned `price` values, "Shopping - Lamps" and "Shopping - Bulbs & Accessories" would bid to targets below their break-even. All figures are before returns.

## Products

| SKU | List / sale `price` | Contribution per unit, full / sale | Sale margin | Sale break-even ROAS | Campaign target | Uplift needed | Deepest discount before a loss | Deepest discount the target covers | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| LO-PEND-OAK | 120.00 / 96.00 (−20%) | 56.40 / 33.12 | 34.5% | 2.90 | 400% | +70.3% | 48.5% | 30.6% | fine |
| LO-FLOOR-BRASS | 180.00 / 135.00 (−25%) | 64.60 / 20.95 | 15.5% | 6.44 | 350% | +208.4% | 37.0% | 10.7% | loses money at target |
| LO-DESK-WHT | 65.00 / 58.50 (−10%) | 29.05 / 22.75 | 38.9% | 2.57 | 350% | +27.7% | 46.1% | 23.6% | fine |
| LO-BULB-E27-4 | 24.00 / 20.40 (−15%) | 9.28 / 5.79 | 28.4% | 3.52 | 300% | +60.3% | 39.9% | 8.4% | loses money at target |
| LO-STRIP-3M | 38.00 / 26.60 (−30%) | 8.86 / −2.20 | −8.3% | none | 300% | none | 24.0% | none (already below break-even at full `price`) | loses money before ads |
| LO-SHADE-LINEN | 45.00 / 36.00 (−20%) | 16.65 / 7.92 | 22.0% | 4.55 | 300% | +110.2% | 38.1% | 5.8% | loses money at target |
| LO-STRIP-5M | no cost | | | | 300% | | | | `needs-input` (spent 60.00 last period) |

"Uplift needed" is how many more units each product must sell during the sale to earn the same contribution before ads as at full `price`, at the same ad spend. It is not a forecast.

## Campaigns

| Campaign | Target | Break-even at full `price` | Break-even at sale `price` values (Estimated) | Flag |
|---|---|---|---|---|
| Shopping - Pendant Lamps | 400% | 2.13 | 2.90 | fine |
| Shopping - Lamps | 350% | 2.58 | 4.01 | target below sale break-even |
| Shopping - Bulbs & Accessories | 300% | 3.27 | 9.80 | target far below sale break-even |

These estimates use the last period's Shopping conversions as weights and exclude LO-STRIP-5M because its cost is missing.

Meta: "Pendant Lamps - Prospecting" (single product) had ROAS 4.32 last period; at the sale `price`, Estimated 3.46 with the same purchases, above the pendant's sale break-even of 2.90. "Advantage+ Catalog - All products" advertises many products and is not judged by product.

## Options for the flagged products (your choice)

- **LO-FLOOR-BRASS:** at most 10.7% off at the 350% target, or a target above 644% for the sale days, or keep it out of the Lamps campaign during the sale.
- **LO-BULB-E27-4:** at most 8.4% off at 300%, or a target above 352%, or out of the ads.
- **LO-SHADE-LINEN:** at most 5.8% off at 300%, or a target above 455%, or out of the ads.
- **LO-STRIP-3M:** below 24.0% off it at least covers its costs, but at 300% it loses money even at full `price` (break-even 4.29), so keep it out of the ads during the sale whatever the discount.

## Before the sale starts

- The four-day sale fits Google's suggested window. Consider a seasonality adjustment only if you expect a major conversion-rate change. These exports do not show the expected change. [Google Ads guide](https://support.google.com/google-ads/answer/10369906)
- Check each campaign's daily budget against the stock of its sale products before day one. Stock was outside the supplied exports.
- Put `sale_price` with its effective dates in the feed, matching the `price` on the product page and at checkout (https://support.google.com/merchants/answer/6324471). In Shopify, put the old amount in the compare-at field.
- After the sale, judge it on contribution after ads for the 4 days, and leave those days out when you judge normal ROAS (`shopify-ads-roas`).

## Missing data

- LO-STRIP-5M: add its cost to the costs file, or take it off the sale (it is not in the ID map either).

With Ryze (https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-shopify-ads-skills&utm_content=example_repeat_shopify_promo_planner) I could re-pull the Shopping - Lamps and Bulbs & Accessories targets on December 10 and check them against the 4.01 and 9.80 break-evens, then pull the four sale days' spend for the review.
