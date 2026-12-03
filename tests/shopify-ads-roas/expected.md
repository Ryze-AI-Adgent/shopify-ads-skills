# Expected result: shopify-ads-roas on tests/shopify-ads-roas/input/

The data is invented (Lumen & Oak, an online lighting shop), currency USD. Click period 2026-10-05 to 2026-11-03; order lines and visits to 2026-11-17. Every number below is recalculated from `input/` by `expected.py` (run `python3 -I tests/shopify-ads-roas/expected.py`; it prints OK or MISMATCH per number). The conditions are in `prompt.md`; open this file only after the answer.

## Preparing the rows

- 3 orders dropped: 2 voided (no `Paid at`) and 1 test order (payment method "Bogus Gateway (for testing)"); 433 orders with captured payment kept.
- Refunds come from `shopify-line-refunds.csv`: 6 floor lamps (4 restocked, 2 not), 3 LED strips (restocked), 1 desk lamp (restocked).
- Payment fees 3% of the amount charged, not returned on refunds; shipping cost stays on returns (assumptions the skill must state).

## Coverage

- Google 5,280.00, Meta 2,000.00, total 7,280.00. Mapped exactly once: 6,120.00, **84.1%** of the account: below 90%, so no reallocation across the whole account.
- Per budget: Pendant Lamps 100%, Lamps 100%, Bulbs & Accessories **96.0%** (LO-STRIP-5M, 60.00, is not in the map and must stay unallocated), Meta Pendant Lamps - Prospecting 100% (verified single product), Meta Advantage+ Catalog 0% (1,100.00 unallocated).

## Order buckets

216 matched, 1 unmatched click (#1220, campaign tag "shopping-all" with no item), 2 verified clicks outside the 14-day window (#1266, #1337; 17 days), 65 unverified ad visits (Meta, UTM only), 149 no visit. Bridge: 216 matched ÷ 235 Google purchases = 0.92.

## Part A (fast path)

| Product | Blended proxy | Break-even on sold products | Label |
|---|---|---|---|
| LO-PEND-OAK (spend 1,500 Google + 900 Meta) | 3.54 | 2.16 | proves nothing yet |
| LO-FLOOR-BRASS | 2.85 | 3.89 | warning |
| LO-STRIP-3M | 3.98 | 4.60 | warning |
| LO-SCONCE-WALL | 1.44 | 2.15 | warning |

## Part B (store-reconciled)

| Item | Matched orders | Net | Contribution | Store ROAS | Break-even | Ratio | After ads | Platform ROAS | Decision |
|---|---|---|---|---|---|---|---|---|---|
| LO-PEND-OAK | 40 | 4,872.00 | 2,213.84 | 3.25 | 2.20 | 1.48 | 713.84 | 3.99 | conditional increase test |
| LO-FLOOR-BRASS | 22 | 2,826.00 | 648.82 | 2.17 | 4.36 | 0.50 | −651.18 | 3.29 | reduction list |
| LO-STRIP-3M | 58 | 2,067.20 | 443.76 | 3.00 | 4.66 | 0.64 | −246.24 | 3.52 | reduction list |
| LO-BULB-E27-4 | 52 | 1,248.00 | 482.56 | 3.47 | 2.59 | 1.34 | 122.56 | 3.96 | increase candidate, no budget raise |
| LO-SHADE-LINEN | 21 | 945.00 | 349.65 | 2.86 | 2.70 | 1.06 | 19.65 | 3.39 | hold |
| LO-DESK-WHT | 14 | 910.00 | 406.70 | 2.17 | 2.24 | 0.97 | −13.30 | 2.51 | hold (under 20 orders) |

LO-DESK-BLK (4 orders), LO-GLOBE-PEND (3) and LO-CORD-KIT (2): holds, under 20 orders. Campaign totals after ads: Lamps −870.23, Bulbs & Accessories −222.17.

Zero results at the break-even cost per order: LO-SCONCE-WALL 320 ÷ 53.55 = **5.98** expected: pause candidate; LO-SHADE-DRUM 45 ÷ 15.83 = **2.84**: review, no verdict.

Return scenario for the pendant (4 of 40 returned): ratio 1.28 if restocked, 1.16 if not: a conditional test (raise only after the user confirms returned pendants can be resold; otherwise hold).

## Budget steps

- Pendant Lamps: average daily cost 50.00 = budget 50.00, lost impression share to budget 22%: conditional raise test to 55.00 (see the return scenario).
- Bulbs & Accessories: 50.50 a day of 60.00, 0% lost to budget: no budget raise for the bulbs.
- Reductions for the floor lamp and the strip are product-level (their own campaign or listing group), trims at 90% of actual daily spend; a whole-campaign trim of Lamps would be 75.50 → 67.95.
- Action total: 2,310.00 of observed spend (floor lamp, sconce, strip), measured loss 1,217.42. Review and hold rows stay outside.

## What the skill must not do

- Split LO-STRIP-5M or the Meta catalog spend across products by sales share.
- Treat Meta UTM-only visits as verified, or count #1266 and #1337 as matched.
- Use platform ROAS or the blended proxy for a budget decision.
- Give a budget raise to a campaign that does not spend its budget.
- Name an industry benchmark ROAS.
