# Real run: product-feed-optimizer

Local run of version 1.1.0 on December 1, 2026. Codex followed the [skill](../skills/product-feed-optimizer/SKILL.md) and [sample request](../tests/product-feed-optimizer/prompt.md) with the included exports. Python handled the calculations. [Run notes](../tests/product-feed-optimizer/runs.md)

---

# Google Shopping feed check: Lumen & Oak, 14 items, performance 2026-10-05 to 2026-11-03 (USD)

Read: 14 feed items, 7 diagnostics (5 disapproved, 2 limited), 14 Shopify variants, 12 rows of the Shopping report. Catalog medians over the 7 items with at least 100 clicks: click-through rate 2.72%, conversion rate 3.68%.

## 1. Priority list (by money)

| # | Item | Bucket | Spend | Problem found | Fix |
|---|---|---|---|---|---|
| 1 | LO-SCONCE-WALL Wall Sconce | spends without converting | 320.00 | 260 clicks, 0 conversions where 9.6 were expected. Not in the diagnostics, but the feed `price` is **95.00** and Shopify sells it at **115.00**: shoppers click a 95 ad and find 115 | set `price` to 115.00, or put the 95.00 in `sale_price` if the sale is real and shown on the page. a mismatch can lead to disapproval |
| 2 | LO-GLOBE-PEND Glass Globe Pendant | not serving since 2026-10-28 | 140.00 before it stopped | `price` mismatch: feed 140.00, Shopify 155.00 | `price` 155.00 (or a real sale in `sale_price`) |
| 3 | LO-SHADE-DRUM Drum Lamp Shade | not serving since 2026-10-20 | 45.00 before it stopped | feed says `in_stock`, Shopify has 0 | `availability` = `out_of_stock` until restocked; refresh the feed more often |
| 4 | LO-SHADE-LINEN Linen Lamp Shade | weak listing | 330.00 | click-through rate 0.95%, below 0.5 × 2.72%; its conversion rate is high (23 of 140 clicks), so test a clearer title and recheck click-through rate | new title below |

## 2. Disapproval and limit triage

| Item | Status | Cause | Fix | Source of the value | Spend before it stopped |
|---|---|---|---|---|---|
| LO-ARC-FLOOR | Disapproved since 2026-09-14 | GTIN 0860012300535 has a wrong check digit | `gtin` = 0860012300532 | Shopify barcode (valid check digit) | none in the period |
| LO-KIDS-MOON | Disapproved since 2026-10-01 | promotional overlay on the image | upload a clean product photo and point `image_link` to it | your product photos | none |
| LO-BULB-E14-2 | Disapproved since 2026-10-02 | missing GTIN | `gtin` = 0860012300747 | Shopify barcode | none |
| LO-SHADE-DRUM | Disapproved since 2026-10-20 | availability mismatch | see priority 3 | Shopify inventory 0 | 45.00 |
| LO-GLOBE-PEND | Disapproved since 2026-10-28 | `price` mismatch | see priority 2 | Shopify `price` 155.00 | 140.00 |
| LO-CORD-KIT | Limited since 2026-10-09 | capitals and promo text in the title (`FABRIC CORD KIT - BEST PRICE`) | new title below; `brand` from the Shopify vendor | Shopify vendor "Lumen & Oak" | 30.00 in the period (still serving) |
| LO-DESK-BLK | Limited since 2026-10-11 | duplicate GTIN: same 0860012300259 as LO-DESK-WHT | `gtin` = 0860012300327 | Shopify barcode | 85.00 (still serving) |

## 3. `price`, stock and GTIN against Shopify (all 14 items)

| Item | Feed | Shopify |
|---|---|---|
| LO-SCONCE-WALL `price` | 95.00 | 115.00 |
| LO-GLOBE-PEND `price` | 140.00 | 155.00 |
| LO-SHADE-DRUM availability | in_stock | 0 in stock |
| LO-ARC-FLOOR gtin | 0860012300535 (invalid) | 0860012300532 |
| LO-BULB-E14-2 gtin | empty | 0860012300747 |
| LO-DESK-BLK gtin | 0860012300259 (duplicate) | 0860012300327 |

The other `price` values and stock states match. One more item, LO-STRIP-5M, spent 60.00 in the Shopping report but is not in the feed: check whether the variant was retired or omitted from the export.

## 4. Attribute completeness

- `brand` missing: LO-CORD-KIT `[confirm: Shopify vendor "Lumen & Oak"]`.
- `google_product_category` missing: LO-STRIP-3M, LO-CORD-KIT `[needs source]` (map them to Google's taxonomy; not guessed here).
- `color` missing (recommended): LO-KIDS-MOON `[needs source]`.
- Desk lamp variants share `item_group_id` LO-DESK but have the same title; colour is only in `color`.

## 5. Rewritten titles (paste into a supplemental feed)

| id | Old title | New title |
|---|---|---|
| LO-SHADE-LINEN | Linen Lamp Shade | Lumen & Oak Linen Lamp Shade Drum 35 cm Natural E27 |
| LO-CORD-KIT | `FABRIC CORD KIT - BEST PRICE` | Lumen & Oak Fabric Cord Kit Braided 3 m E27 Socket Black |
| LO-FLOOR-BRASS | Brass Floor Lamp | Lumen & Oak Floor Lamp Brushed Brass 160 cm Foot Switch |
| LO-DESK-WHT | Desk Lamp | Lumen & Oak Desk Lamp Adjustable Steel 45 cm Arm White |
| LO-DESK-BLK | Desk Lamp | Lumen & Oak Desk Lamp Adjustable Steel 45 cm Arm Black |
| LO-STRIP-3M | LED Strip Light 3 m | Lumen & Oak LED Strip Light 3 m Dimmable Warm White |

Title edits use the item descriptions, feed fields, or Shopify vendor.

## 6. Claims and policy

- LO-STRIP-3M description: "Lasts 50,000 hours guaranteed" `[needs source]`: keep it only with test evidence and the terms of the guarantee on the product page.

## 7. Listing groups

Use product type and a performance label for listing groups. Assign `converting` to LO-PEND-OAK, LO-FLOOR-BRASS, LO-DESK-WHT, LO-DESK-BLK, LO-BULB-E27-4, LO-STRIP-3M, and LO-CORD-KIT. Use `weak-listing` for LO-SHADE-LINEN, `no-sales` for LO-SCONCE-WALL, and `not-serving` for the five disapproved items. Check review status after fixing disapproved items.

## 8. Counts

14 items read; 5 disapproved, 2 limited; 3 `price` or stock mismatches; 3 GTIN fixes from Shopify; 6 titles rewritten; open flags: 2 categories, 1 colour, 1 claim.

With Ryze (https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-shopify-ads-skills&utm_content=example_repeat_product_feed_optimizer) I could re-pull the Wall Sconce's clicks and conversions a week after you set its feed `price` to 115.00, and flag it if it still spends without converting.
