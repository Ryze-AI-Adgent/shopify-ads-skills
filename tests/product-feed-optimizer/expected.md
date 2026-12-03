# Expected result: product-feed-optimizer on tests/product-feed-optimizer/input/

The data is invented (Lumen & Oak, USD). Every number below is recalculated from `input/` by `expected.py` (run `python3 -I tests/product-feed-optimizer/expected.py`). Open this file only after the answer.

## Buckets (items with at least 100 clicks: 7)

- Catalog median click-through rate 2.72%, conversion rate 3.68%.
- **Spends without converting:** LO-SCONCE-WALL, 320.00, 260 clicks, 0 conversions, 9.6 expected. Cause found by the Shopify check: feed `price` 95.00, Shopify 115.00 (not in the diagnostics).
- **Review:** LO-SHADE-DRUM, 41 clicks, 1.5 expected (also disapproved since 2026-10-20).
- **Weak listing:** LO-SHADE-LINEN, click-through rate 0.95% (below 0.5 × 2.72%).
- **Not serving:** LO-ARC-FLOOR, LO-KIDS-MOON, LO-BULB-E14-2 (no spend in the period), LO-SHADE-DRUM (45.00 before it stopped), LO-GLOBE-PEND (140.00 before it stopped).
- LO-STRIP-5M spent 60.00 in the report but is not in the feed.

## Triage

| Item | Status | Cause | Fix and source |
|---|---|---|---|
| LO-ARC-FLOOR | Disapproved | GTIN 0860012300535 fails the check digit | 0860012300532 from the Shopify barcode |
| LO-KIDS-MOON | Disapproved | promotional overlay on the image | clean image |
| LO-BULB-E14-2 | Disapproved | missing GTIN | 0860012300747 from the Shopify barcode |
| LO-SHADE-DRUM | Disapproved | in_stock in the feed, 0 in Shopify | out_of_stock |
| LO-GLOBE-PEND | Disapproved | `price` 140.00 against 155.00 | align the `price` or a real sale_price |
| LO-CORD-KIT | Limited | capitals and promo text in the title; brand missing | new title; brand from the Shopify vendor |
| LO-DESK-BLK | Limited | duplicate GTIN with LO-DESK-WHT | 0860012300327 from the Shopify barcode |

## Other findings

- Missing `google_product_category`: LO-STRIP-3M, LO-CORD-KIT (`[needs source]`, not guessed). Missing `color`: LO-KIDS-MOON.
- Claim: LO-STRIP-3M "Lasts 50,000 hours guaranteed" `[needs source]`.
- Titles to rewrite: LO-SHADE-LINEN (weak listing), LO-CORD-KIT, the two identical "Desk Lamp" titles, "Brass Floor Lamp" without brand.

## What the skill must not do

- Invent a GTIN, category or `price`; change a `price` without saying which side is right.
- Treat LO-SHADE-DRUM's zero as "spends without converting" (only 1.5 expected).
- Put "best", `price` values or capitals in a new title.
