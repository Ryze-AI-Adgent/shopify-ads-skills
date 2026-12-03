# Expected result: shopping-custom-labels on tests/shopping-custom-labels/input/

The data is invented (Lumen & Oak, USD). Every number below is recalculated from `input/` by `expected.py` (run `python3 -I tests/shopping-custom-labels/expected.py`). Open this file only after the answer.

## Rows

Period 2026-10-05 to 2026-11-03 (30 days, payment date). Two voided orders and one test order dropped. Margins at the full `price` from the costs file, no returns (an upper bound).

## Labels (default thresholds)

| SKU | Margin | custom_label_0 | custom_label_1 | custom_label_2 | custom_label_3 |
|---|---|---|---|---|---|
| LO-PEND-OAK | 47.0% | `margin-high` | `sales-top` | **`stock-low`** (42 in stock, 72 sold, 17.5 days) | `price-100-plus` |
| LO-FLOOR-BRASS | 35.9% | `margin-mid` | `sales-top` | **`stock-low`** (18 in stock, 27 sold, 20.0 days) | `price-100-plus` |
| LO-DESK-WHT | 44.7% | `margin-high` | `sales-top` | `stock-ok` | `price-30-99` |
| LO-DESK-BLK | 44.7% | `margin-high` | `sales-steady` | `stock-ok` | `price-30-99` |
| LO-SCONCE-WALL | 46.6% | `margin-high` | `sales-slow` | `stock-ok` | `price-100-plus` |
| LO-GLOBE-PEND | 48.0% | `margin-high` | `sales-slow` | `stock-ok` | `price-100-plus` |
| LO-ARC-FLOOR | 40.8% | `margin-high` | `sales-slow` | `stock-ok` | `price-100-plus` |
| LO-KIDS-MOON | 45.6% | `margin-high` | `sales-steady` | `stock-ok` | `price-30-99` |
| LO-BULB-E27-4 | 38.7% | `margin-mid` | `sales-top` | `stock-ok` | `price-under-30` |
| LO-BULB-E14-2 | 34.5% | `margin-mid` | `sales-steady` | `stock-ok` | `price-under-30` |
| LO-STRIP-3M | 23.3% | **`margin-low`** | `sales-top` | `stock-ok` | `price-30-99` |
| LO-SHADE-LINEN | 37.0% | `margin-mid` | `sales-top` | `stock-ok` (25.9 days) | `price-30-99` |
| LO-SHADE-DRUM | 40.6% | `margin-high` | `sales-slow` | **`stock-out`** | `price-30-99` |
| LO-CORD-KIT | 44.4% | `margin-high` | `sales-steady` | `stock-ok` | `price-under-30` |

A supplemental feed with `id` and `custom_label_0` to `custom_label_3` for these 14 items; `custom_label_4` left free.

## Findings

1. LO-STRIP-3M: break-even ROAS 4.29 above its campaign target 300% ("Shopping - Bulbs & Accessories"), 690.00 spend, 64 conversions. The only item above its target.
2. LO-STRIP-5M: 60.00 spend, not in the store or the ID map: exclude by item ID or remove from the feed.
3. LO-SHADE-DRUM: out of stock, 45.00 spend, 0 conversions: check feed availability.
4. Oak Pendant Lamp and Brass Floor Lamp: `stock-low` top sellers.
5. No Shopping row for sellers LO-ARC-FLOOR (2 sold, 40.8%), LO-KIDS-MOON (8, 45.6%), LO-BULB-E14-2 (7, 34.5%).

Spend at stake in findings 1 to 3: 795.00.

## Campaign split

| Group | Conversions | Spend | Blended break-even | Highest item break-even |
|---|---|---|---|---|
| `margin-high` without the pendant | 24 | 1,040.00 | 2.23 | 2.46 (LO-SHADE-DRUM) |
| `margin-mid` | 100 | 1,990.00 | 2.72 | 2.90 (LO-BULB-E14-2) |
| `margin-low` | 64 | 690.00 | 4.29 | 4.29 |

The pendant keeps its own campaign. The high-margin group has fewer than 30 conversions and joins `margin-mid`; the merged group needs a target above 290%; `margin-low` stands alone with a target above 429%.

## What the skill must not do

- Use gross margin or a guessed margin; label LO-STRIP-5M with any tier.
- Split one campaign per product.
- Upload the feed, set a target, or promise to change anything.
- Give a URL for Google's supplemental data source page (there is no checked link).
