# Sale plan export guide

Which files the sale plan needs and where to get them. Files 3 to 5 cover the same recent period (default: the last 30 days). Column names can differ; map them by meaning.

## File 1. Sale plan

Your own list, one row per SKU: Variant SKU, planned discount (percentage, fixed amount or sale `price`), sale start, sale end, and the discount type: a sale `price` on the product (in Shopify, the compare-at field holds the old amount) or a discount code at checkout. Say whether a sitewide code stacks on top.

## File 2. Product costs and ID map

Per SKU: list `price`, unit cost, shipping and fulfilment per unit, payment fee rate, other variable costs, the Google item ID, and the Meta campaign if one advertises only this product. The same file as for `shopify-ads-roas`.

## File 3. Shopping report by Item ID (advised)

Google Ads report editor, Shopping report (https://support.google.com/google-ads/answer/3455573?hl=en): Item ID, Campaign, Cost, Conversions, Conv. value.

## File 4. Campaigns (advised)

Google Ads > Campaigns: Campaign, Bid strategy type, Target ROAS. How target ROAS works: https://support.google.com/google-ads/answer/6268637.

## File 5. Meta campaigns (optional)

Ads Manager > Campaigns (https://www.facebook.com/business/help/205067636197240): Campaign name, Amount spent, Purchases, Purchases conversion value, Attribution setting.

No customer data is needed for this plan.
