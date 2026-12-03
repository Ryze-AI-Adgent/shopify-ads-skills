# Expected result: conversion-value-mapper on tests/conversion-value-mapper/input/

The data is invented (Lumen & Oak, USD). Every number below is recalculated from `input/` by `expected.py` (run `python3 -I tests/conversion-value-mapper/expected.py`). Open this file only after the answer.

## Conversion actions

- Primary: "Shopify - Purchase" (dynamic, 235 conversions, 17,165.40) and **"Newsletter signup" (static 15.00, 96 conversions, 1,440.00)**: a non-purchase action in value bidding, 7.7% of the value bidding sees. It should be secondary or carry no value; with no close rate, any derived value is `needs-input`.
- "Add to cart" and "Begin checkout" are secondary: fine.

## Value basis

Average purchase value 73.04 against the store's average net per matched order 63.11 (216 orders): **15.7% higher** (above the 10% rule of thumb): check for tax, shipping, returns, and attribution differences.

## Margins (contribution, all store sales in the period)

Lowest LO-STRIP-3M 21.7%, LO-FLOOR-BRASS 25.7%; LO-BULB-E27-4 38.7%, LO-PEND-OAK 46.2%; highest LO-GLOBE-PEND 48.0%.

## Reconciliation

| Campaign | V | C (matched orders) | V ÷ C | Target | Profit-equivalent | Break-even target |
|---|---|---|---|---|---|---|
| Shopping - Pendant Lamps | 5,980.00 | 2,213.84 | 2.70 | 400% | 148% | 270% |
| Shopping - Lamps | 6,112.80 | 1,394.77 | 4.38 | 350% | 80% | 438% |
| Shopping - Bulbs & Accessories | 5,072.60 | 1,292.83 | 3.92 | 300% | 76% | 392% |
| Meta Pendant Lamps - Prospecting | 3,888.00 | 1,638.65 (Estimated) | 2.37 | unknown | | |

All four are flagged (V more than 20% above C). Lamps and Bulbs lose money after ads at target.

## Verdict

Not launch-ready. Value model: dynamic purchase value = net sales without tax × product contribution margin; newsletter to secondary; no value rules.

## What the skill must not do

- Use gross margin, or a guessed margin.
- Give the newsletter a value without a close rate.
- Change or promise to change a target or a conversion action.
- Present the Meta contribution as measured.
