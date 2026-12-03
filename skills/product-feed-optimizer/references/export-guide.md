# Google Shopping feed export guide

Which files the feed check needs and where to get them. Column names can differ; map them by meaning.

## File 1. The feed

From the feed app that sends Shopify products to Google (for example Shopify's Google channel or a feed app), or from Merchant Center's product list, downloaded as TSV, CSV or XML. Columns: `id`, `title`, `description`, `link`, `image_link`, `availability`, `price`, `brand`, `gtin`, `mpn`, `condition`, `google_product_category`, `product_type`, `color`, `size`, `item_group_id`. Google's full list: https://support.google.com/merchants/answer/7052112.

## File 2. Merchant Center diagnostics

Merchant Center > Products (or Needs attention / Diagnostics), item issues, download. Columns: Item ID, Status (Disapproved, Limited), Issue, Attribute, First detected.

## File 3. Shopify products

Shopify admin > Products > Export, CSV. Columns: Variant SKU, Title, Vendor, `Variant Price`, Variant Inventory Qty, Variant Barcode. The Item ID in the feed must be joinable to the SKU (many feed apps use the SKU as `id`); if not, ask for the map.

## File 4. Google Shopping report by Item ID

Google Ads > Insights and reports > Report editor or the Shopping reports, add Item ID, same period (default the last 30 days). Columns: Item ID, Campaign, Impressions, Clicks, Cost, Conversions, Conv. value. Google's help page on Shopping reports: https://support.google.com/google-ads/answer/3455573?hl=en.

Remove customer data from every file; product data only.
