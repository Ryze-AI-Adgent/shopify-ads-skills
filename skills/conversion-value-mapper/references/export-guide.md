# Conversion value export guide

Which files the value check needs and where to get them. Use one period for every file. Column names can differ; map them by meaning.

## File 1. Google Ads conversion actions

Google Ads > Goals > Conversions > Summary. Add the columns Action optimization (primary or secondary), Category, Source, Count, Value, Conversions, Conv. value and All conv. for the period, then download, or send screenshots of each action's settings (value setting and default value).

## File 2. Campaigns and Shopping report

Campaigns tab: Campaign, Bid strategy type, Target ROAS, Cost. Shopping report by Item ID (Google's help page on Shopping reports: https://support.google.com/google-ads/answer/3455573?hl=en): Item ID, Campaign, Clicks, Cost, Conversions, Conv. value, segmented or filtered to the purchase action. How target ROAS uses conversion value: https://support.google.com/google-ads/answer/6268637.

## File 3. Shopify order lines and refunds by line

Orders > Export (https://help.shopify.com/en/manual/fulfillment/managing-orders/exporting-orders): Name, `Paid at`, Financial Status, Payment Method, Lineitem sku, Lineitem quantity, `Lineitem price`, Lineitem discount. Refunds by line from the store's records: order number, SKU, refund amount, refund date, restocked.

## File 4. Product costs

Per SKU: unit cost, shipping and fulfilment per unit, payment fee rate, other variable costs. Or a contribution margin by category stated by the user (labelled User-provided).

## File 5. Order-linked visits (advised)

Order number, visit time, UTM source, campaign and item, and whether the ad click was verified. The same file as for `shopify-ads-roas`.

## File 6. Meta campaigns (optional)

Ads Manager > Campaigns: Campaign name, Amount spent, Purchases, Purchases conversion value, Attribution setting.

Remove customer data from every file.
