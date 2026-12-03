# Custom label export guide

Which files the label plan needs and where to get them. Use one period for files 3 and 4. Column names can differ; map them by meaning.

## File 1. Product costs and ID map

Your own spreadsheet, one row per SKU: Variant SKU, unit cost, shipping and fulfilment per unit, payment fee rate, other variable costs, and the Google item ID as it appears in the feed. The same file as for `shopify-ads-roas`. If you only know a margin by category, state it (labelled User-provided).

## File 2. Shopify products

Shopify admin > Products > Export (Shopify's help page: https://help.shopify.com/en/manual/products/import-export/export-products): Variant SKU, Title, `Variant Price`, Variant Inventory Qty. If the export has no inventory quantity, export the inventory CSV from the inventory page or give the stock per SKU in a table.

## File 3. Shopify order lines

Orders > Export (https://help.shopify.com/en/manual/fulfillment/managing-orders/exporting-orders): Name, `Paid at`, Financial Status, Payment Method, Lineitem sku, Lineitem quantity, `Lineitem price`, Lineitem discount. Same period as file 4.

## File 4. Shopping report by Item ID (advised)

Google Ads report editor, Shopping report (Google's help page: https://support.google.com/google-ads/answer/3455573?hl=en): Item ID, Campaign, Cost, Conversions, Conv. value. Filtered to the purchase action if the account counts more than one.

## File 5. Campaigns (advised)

Google Ads > Campaigns: Campaign, Bid strategy type, Target ROAS. How target ROAS works: https://support.google.com/google-ads/answer/6268637.

Remove customer data from every file. The plan needs SKUs, dates, quantities and amounts only.
