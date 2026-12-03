# Google Shopping feed title patterns and hygiene rules

Front-loaded product title formulas by vertical, the attribute checklist, GTIN, availability and `price` hygiene, and one before and after example. Used by Step 3 of `SKILL.md`. Adapted from the Apache-2.0 skill `product-feed-optimizer` by Aaron He Zhu (see `../CHANGES.md`). The character budgets are starter rules of thumb: confirm them against the platform's current documentation.

## Character limits (rule of thumb)

| Platform | Title field | Hard maximum | Front-load budget |
|---|---|---|---|
| Google Shopping and Performance Max | `title` | about 150 characters | the first about 70 characters carry the match |
| Meta catalog (Advantage+ catalog ads) | `title` | about 150 characters | the first about 65 characters |
| Microsoft Shopping | `title` | about 150 characters | the first about 70 characters |

The buyer decides on the visible start. Put brand + product type + top spec in the first 70 characters; the rest is for secondary variant terms. Never pad to the limit: a true 60-character title beats a stuffed 150.

## Title formula by vertical

Highest-intent attribute first. Drop any slot the item does not have; never invent one.

| Vertical | Formula (front to back) | Example shape |
|---|---|---|
| Home and lighting | Brand + Product type + Key feature + Material + Size + Color | `Lumen & Oak Floor Lamp Brushed Brass 160 cm Foot Switch` |
| Apparel and footwear | Brand + Product type + Key attribute + Color + Material + Size + Gender | `Northpeak Trail Running Shoe Black Mesh Men's US 10` |
| Electronics | Brand + Model + Product type + Key spec + Capacity + Color | `<Brand> <Model> Wireless Headphones Noise-Canceling Black` |
| Health and beauty | Brand + Product type + Key attribute + Volume + Skin or hair type | `<Brand> Moisturizing Cream Fragrance-Free 50 ml Dry Skin` |
| Consumables | Brand + Product type + Flavor or variant + Count + Size | `<Brand> Coffee Pods Medium Roast 30-Count` |
| Auto parts | Brand + Part type + Fitment + Spec + MPN | `<Brand> Brake Pads Front Ceramic Fits <Make Model Years>` |
| Default | Brand + Product type + Key attribute + Variant | `<Brand> <Product type> <Key spec> <Variant>` |

Ordering rules:
- Brand first only if it drives demand; for unbranded goods lead with the product type.
- One key spec, not three: the attribute a buyer searches on (size, capacity, fitment, wattage).
- Variant terms in the title must match the `color` and `size` attributes; a mismatch is a common disapproval cause.
- No promo text in the title: no "Free Shipping", "Sale", "Best", "%", ALL-CAPS words or emoji. Promotions live in `sale_price` or promotions, not in the title.

## Attribute checklist

Required (a missing one limits or disapproves the item; flag per item as `[needs source]`):

- `id`: stable and unique per item
- `title`: front-loaded by the formula above
- `description`: secondary detail, true to the product page
- `link`: product page URL that resolves and matches the item
- `image_link`: resolves and meets the image rules
- `availability`: real stock (`in_stock`, `out_of_stock`, `preorder`, `backorder`)
- `price`: equals the `price` on the product page
- `brand`: the real brand
- `gtin`, or `mpn` with `brand` for products without a manufacturer GTIN
- `condition`: `new`, `refurbished` or `used`

Recommended:

- `google_product_category`: mapped to Google's taxonomy, not guessed
- `product_type`: your own category path; drives listing groups
- `color`, `size`, `material`, `pattern`
- `item_group_id`: ties variants of one product together
- `sale_price` with `sale_price_effective_date`
- `custom_label_0` to `custom_label_4`: for bid and budget groups

## GTIN, availability and `price` hygiene

GTIN:
- Present where the product has a manufacturer GTIN.
- Correct length (UPC-12, EAN-13, GTIN-14) and a valid check digit. To check an EAN-13: multiply the first 12 digits alternately by 1 and 3, add them up; the check digit is the number that brings the sum to the next multiple of 10.
- Unique per distinct product; one GTIN on two different variants (for example two colours) is a duplicate.

Availability:
- Must match real stock; an `in_stock` item that is sold out in the store is a mismatch disapproval.
- Use `preorder` or `backorder` with `availability_date` instead of calling it in stock.

`price`:
- Feed `price` equals the amount the buyer sees on the product page, currency included.
- On a mismatch, flag both values and ask which is right; do not silently overwrite.
- Discounts go in `sale_price`; `price` stays the regular amount.

## Disapproval triage

| Common cause | Fix |
|---|---|
| Missing or invalid GTIN | the real GTIN from the box or the Shopify barcode, or the correct exemption; fix the check digit |
| `price` mismatch (feed against product page) | align to the product page `price` or set `sale_price`; flag, do not auto-overwrite |
| Availability against real stock | set the actual stock state; refresh the feed more often |
| Image issue (promotional overlay, placeholder, too small) | a clean product image that meets the rules |
| Title and attribute mismatch | align title variant terms with `color` and `size` |
| Excessive capitalization or promo text in the title | rewrite the title by the formula |
| Restricted or prohibited content | flag; do not ship until the policy is checked |
| Claim without proof in title or description | flag `[needs source]` |
| Missing required attribute (brand, condition) | mark `[needs source]` per item |

## Before and after (illustrative)

Before:

```
title: FABRIC CORD KIT - BEST PRICE
brand: (empty)
google_product_category: (empty)
```

Problems: capitals and promo text (limited serving), no brand, no category.

After:

```
title: Lumen & Oak Fabric Cord Kit Braided 3 m E27 Socket Black
brand: Lumen & Oak        [confirm: Shopify vendor]
google_product_category: [needs source]
```

The brand comes from the Shopify vendor and is named as the source; the category stays flagged until someone maps it.
