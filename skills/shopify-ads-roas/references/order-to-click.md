# Shopify order-to-click worksheet

Use this worksheet with file 1 (order lines), file 2 (ad spend by item) and file 5 (order-linked visits) to build the store-reconciled view in Step 4, part B, of `SKILL.md`. Share only order numbers and the fields needed; no customer data.

1. **Declare the rule before looking at results.** Default: the latest verified ad click within 14 days before the order, with the click inside the click period.
2. **Keep only verified ad clicks.** A visit counts when its click ID matched the ad platform's click report. A UTM tag, referrer or landing page alone is not enough. Never infer the visit time from the purchase time.
3. **Convert time zones.** Shopify shows order times in the store's time zone; visit logs are often in UTC. Convert before comparing.
4. **Pick the winner per order** and join it to every line of the order once. The winning item is the advertised product; the lines bought are the sold products.
5. **Bucket every order:** matched (winning click with an item), unmatched click (verified click with no item, for example a reused campaign tag), verified click outside the window, unverified ad visit (UTM only), no visit. Call an order organic only with positive evidence; otherwise it is "no visit".

## Example (sample data in this repository)

| Order | Visits | Result |
|---|---|---|
| an order with two visits | Meta, UTM only, 3 days earlier; Google Shopping, verified, item LO-PEND-OAK | matched: LO-PEND-OAK (the Meta visit is not verified) |
| #1220 | Google, verified, campaign tag "shopping-all", no item | unmatched click: the sale stays visible, assigned to no product |
| #1266 | Google, verified, item LO-DESK-WHT, 17 days before the order | verified click outside the window: not matched under a 14-day rule |
| an order without visits | none | no visit |

Report mapped spend over total spend for each budget, and matched orders over the platform's purchases (the bridge check in `SKILL.md`). Without credible matching, show what can be reconciled, name the missing evidence and hold budget decisions.
