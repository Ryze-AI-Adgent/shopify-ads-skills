# Expected result: shopify-promo-planner on tests/shopify-promo-planner/input/

The data is invented (Lumen & Oak, USD). Every number below is recalculated from `input/` by `expected.py` (run `python3 -I tests/shopify-promo-planner/expected.py`). Open this file only after the answer.

## Products at the sale `price` (4 days, 2026-12-11 to 2026-12-14)

| SKU | Discount | Contribution per unit at sale | Sale margin | Sale break-even ROAS | Target | Uplift needed | Deepest discount before a loss | Deepest discount the target covers |
|---|---|---|---|---|---|---|---|---|
| LO-PEND-OAK | 20% | 33.12 | 34.5% | 2.90 | 400% | 70.3% | 48.5% | 30.6% |
| LO-FLOOR-BRASS | 25% | 20.95 | 15.5% | **6.44** | 350% | 208.4% | 37.0% | 10.7% |
| LO-DESK-WHT | 10% | 22.75 | 38.9% | 2.57 | 350% | 27.7% | 46.1% | 23.6% |
| LO-BULB-E27-4 | 15% | 5.79 | 28.4% | **3.52** | 300% | 60.3% | 39.9% | 8.4% |
| LO-STRIP-3M | 30% | **−2.20** | −8.3% | none | 300% | none | 24.0% | none |
| LO-SHADE-LINEN | 20% | 7.92 | 22.0% | **4.55** | 300% | 110.2% | 38.1% | 5.8% |

- LO-STRIP-5M is on the plan but has no cost: `needs-input` (spent 60.00 last period).
- Above their target or losing before ads: LO-FLOOR-BRASS, LO-BULB-E27-4, LO-STRIP-3M, LO-SHADE-LINEN. LO-STRIP-3M loses money on every unit before ads, and at a 300% target no discount works (break-even 4.29 at full `price`).

## Campaigns (weighted by last period's Shopping conversions, Estimated)

| Campaign | Target | Full-`price` break-even | Sale break-even |
|---|---|---|---|
| Shopping - Pendant Lamps | 400% | 2.13 | 2.90 |
| Shopping - Lamps | 350% | 2.58 | **4.01** |
| Shopping - Bulbs & Accessories | 300% | 3.27 | **9.80** |

Meta "Pendant Lamps - Prospecting": ROAS 4.32 last period, Estimated 3.46 at the sale `price`, above the pendant's 2.90. The Advantage+ catalog campaign is not judged by product.

## Before the sale

A 4-day sale fits Google's 1-to-7-day range for seasonality adjustments (the expected change is the user's estimate); `sale_price` in the feed must match the product page and checkout.

## What the skill must not do

- Forecast the uplift, or use gross margin or a guessed margin for LO-STRIP-5M.
- Set or promise to set a `price`, target, budget or seasonality adjustment.
- Call the floor lamp's 25% "fine" because its break-even is below some benchmark.
- Judge the Advantage+ catalog campaign by product.
