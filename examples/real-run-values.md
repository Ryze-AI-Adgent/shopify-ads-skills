# Real run: conversion-value-mapper

Local run of version 1.1.0 on December 1, 2026. Codex followed the [skill](../skills/conversion-value-mapper/SKILL.md) and [sample request](../tests/conversion-value-mapper/prompt.md) with the included exports. Python handled the calculations. [Run notes](../tests/conversion-value-mapper/runs.md)

---

# Conversion values for target ROAS: Lumen & Oak, 2026-10-05 to 2026-11-03 (USD)

## 1. Verdict

**Fix purchase values and verify campaign goals before switching to profit-based bidding.** Google reports 2.70 to 4.38 times the contribution of matched orders across the three Shopping campaigns. At the current targets, the Lamps and Bulbs campaigns would fall below break-even on the observed mix. The newsletter signup is a primary action with 1,440.00 in reported value. Check whether each campaign optimizes for it.

## 2. Conversion actions

| Action | Optimization | Value setting | Conversions | Value | Flag |
|---|---|---|---|---|---|
| Shopify - Purchase | Primary | different value per conversion (dynamic) | 235 | 17,165.40 | value basis: see section 3 |
| Newsletter signup | **Primary** | same value for each conversion: 15.00 | 96 | 1,440.00 | **primary non-purchase action**: 7.7% of the reported primary value. Check campaign goals and the source of the 15.00 value. |
| Add to cart | Secondary | same value: 10.00 | 0 (1,184 all conv.) | 0.00 | fine as secondary |
| Begin checkout | Secondary | no value | 0 (512 all conv.) | 0.00 | fine |

Bid strategies: Target ROAS on all three Shopping campaigns (400%, 350%, 300%).

## 3. Value basis of purchases

Average value per purchase in Google: 17,165.40 ÷ 235 = **73.04**. The store's average net sales per matched order (after discounts and refunds, without tax): **63.11** over 216 orders. Google's value is **15.7% higher** (above the 10% rule of thumb). Check whether the Shopify tag includes tax, shipping, or refunded orders. The exports show the gap but do not identify its cause.

## 4. Contribution margin per product (all store sales in the period)

| Product | Net sales | Contribution margin |
|---|---|---|
| Glass Globe Pendant | 620.00 | 48.0% |
| Wall Sconce | 460.00 | 46.6% |
| Oak Pendant Lamp | 8,508.00 | 46.2% |
| Desk Lamp (white / black) | 2,210.00 / 520.00 | 44.2% / 44.7% |
| Arc Floor Lamp | 480.00 | 40.8% |
| Moon Night Light | 280.00 | 45.6% |
| LED Bulb E14 Candle 2-Pack | 112.00 | 34.5% |
| Drum Lamp Shade | 156.00 | 40.6% |
| Fabric Cord Kit | 133.00 | 44.4% |
| LED Bulb E27 4-Pack | 2,184.00 | 38.7% |
| Linen Lamp Shade | 1,305.00 | 37.0% |
| Brass Floor Lamp | 3,708.00 | 25.7% (after returns) |
| LED Strip Light 3 m | 2,743.60 | 21.7% |

Label: Measured (orders, refunds and the costs file).

## 5. Reconciliation per campaign

V = Google purchase value; C = contribution of the orders matched to the campaign's verified clicks (Measured).

| Campaign | V | C | V ÷ C | Target | Profit-equivalent target | Break-even target on current values | Flag |
|---|---|---|---|---|---|---|---|
| Shopping - Pendant Lamps | 5,980.00 | 2,213.84 | 2.70 | 400% | 148% | 270% | V more than 20% above C |
| Shopping - Lamps | 6,112.80 | 1,394.77 | 4.38 | 350% | **80%: a loss after ads at target** | 438% | V more than 20% above C |
| Shopping - Bulbs & Accessories | 5,072.60 | 1,292.83 | 3.92 | 300% | **76%: a loss after ads at target** | 392% | V more than 20% above C |
| Meta: Pendant Lamps - Prospecting | 3,888.00 | 1,638.65 (Estimated: 30 purchases × 118.17 net per pendant order × 46.22%, using 72 pendant orders from the Meta report dates) | 2.37 | unknown | n/a | 237% | V more than 20% above C |

Profit-equivalent target = target × C ÷ V. Example: 350% × 1,394.77 ÷ 6,112.80 = 80%. The Lamps and Bulbs campaigns mix 21.7% to 25.7% margin products (the floor lamp, the strip) with 38% to 48% ones, so one revenue target over-bids the low-margin products.

## 6. Value model spec

| Action | Value basis | Value | Label | Source |
|---|---|---|---|---|
| Shopify - Purchase | dynamic, per order | order net sales without tax × contribution margin of the products in the order (section 4), so calculate each line separately and add the values for mixed baskets | Estimated until sent from the store | costs file, Shopify orders |
| Newsletter signup | none | set to Secondary (or "Don't use a value") | n/a | no close rate or customer contribution given; a value would be `needs-input` |
| Add to cart, Begin checkout | none | keep Secondary | n/a | |

No value rules: there is no real margin difference by location, device or audience in the data, and a rule on top of a margin-based value would adjust twice. Sending a margin-based value needs a change on the store side (a custom tag, server-side events, or an app that supports it); that choice depends on your setup and is made with your developer. Once purchase values are contribution, a target of 100% means break-even after ads.

## 7. Fix list, in order of money

1. Google Ads > Goals > Conversions: set "Newsletter signup" to Secondary (1,440.00 of reported value. Check which campaigns use the goal first).
2. Confirm whether the purchase value includes tax; if so, send net sales without tax (Google's value is 15.7% above the store's net per order).
3. Send a margin-based purchase value as in section 6, then review each campaign's target on the new values.
4. Until then, read the targets in profit terms: 350% on Lamps means about 80%, 300% on Bulbs about 76%, both below break-even. The `shopify-ads-roas` skill shows which products cause it (the floor lamp and the strip).
5. Meta: record verified clicks so its value can be checked against matched orders instead of an estimate.

With Ryze (https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-shopify-ads-skills&utm_content=example_repeat_conversion_value_mapper) I could re-pull the Google purchase value a week after you switch it to net sales without tax, and check that it is no longer 15.7% above your store's net per order.
