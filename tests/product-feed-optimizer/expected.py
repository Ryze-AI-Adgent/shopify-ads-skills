#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from the files in input/.

Standard library only. Run from any directory:

    python3 -I tests/product-feed-optimizer/expected.py

Prints OK or MISMATCH per value; exit code 1 if any value does not match.
"""
import csv
import statistics
import sys
from pathlib import Path

INPUT = Path(__file__).resolve().parent / "input"
results = []


def read(name, delim=","):
    with open(INPUT / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter=delim))


def check(label, computed, expected):
    ok = computed == expected
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'}  {label}: computed {computed}, expected {expected}")


def gtin_ok(g):
    if not g.isdigit() or len(g) not in (8, 12, 13, 14):
        return False
    d = [int(c) for c in g]
    body, chk = d[:-1], d[-1]
    s = sum(x * (3 if (len(body) - i) % 2 else 1) for i, x in enumerate(body))
    return (10 - s % 10) % 10 == chk


feed = {r["id"]: r for r in read("feed-export.tsv", "\t")}
diag = {r["Item ID"]: r for r in read("merchant-center-diagnostics.csv")}
shop = {r["Variant SKU"]: r for r in read("shopify-products.csv")}
items = {r["Item ID"]: r for r in read("google-shopping-items.csv")}

check("feed items", len(feed), 14)
check("disapproved", sorted(i for i, r in diag.items() if r["Status"] == "Disapproved"),
      ["LO-ARC-FLOOR", "LO-BULB-E14-2", "LO-GLOBE-PEND", "LO-KIDS-MOON", "LO-SHADE-DRUM"])
check("limited", sorted(i for i, r in diag.items() if r["Status"] == "Limited"), ["LO-CORD-KIT", "LO-DESK-BLK"])

# price and stock against Shopify
price_mm = sorted((i, r["price"].split()[0], shop[i]["Variant Price"]) for i, r in feed.items()
                  if r["price"].split()[0] != shop[i]["Variant Price"])
check("price mismatches (feed, Shopify)", price_mm,
      [("LO-GLOBE-PEND", "140.00", "155.00"), ("LO-SCONCE-WALL", "95.00", "115.00")])
stock_mm = sorted(i for i, r in feed.items() if r["availability"] == "in_stock" and int(shop[i]["Variant Inventory Qty"]) == 0)
check("in_stock in feed, 0 in Shopify", stock_mm, ["LO-SHADE-DRUM"])
check("invalid GTIN check digit", sorted(i for i, r in feed.items() if r["gtin"] and not gtin_ok(r["gtin"])), ["LO-ARC-FLOOR"])
check("Shopify barcode for LO-ARC-FLOOR is valid", gtin_ok(shop["LO-ARC-FLOOR"]["Variant Barcode"]), True)
check("missing GTIN, fillable from Shopify", [(i, shop[i]["Variant Barcode"]) for i, r in feed.items() if not r["gtin"]],
      [("LO-BULB-E14-2", "0860012300747")])
dup = {}
for i, r in feed.items():
    if r["gtin"]:
        dup.setdefault(r["gtin"], []).append(i)
check("duplicate GTIN", [v for v in dup.values() if len(v) > 1], [["LO-DESK-WHT", "LO-DESK-BLK"]])
check("Shopify barcode for LO-DESK-BLK", shop["LO-DESK-BLK"]["Variant Barcode"], "0860012300327")
check("missing brand", [i for i, r in feed.items() if not r["brand"]], ["LO-CORD-KIT"])
check("missing google_product_category", [i for i, r in feed.items() if not r["google_product_category"]], ["LO-STRIP-3M", "LO-CORD-KIT"])
check("missing color (recommended)", [i for i, r in feed.items() if not r["color"]], ["LO-KIDS-MOON"])

# performance buckets (items with at least 100 clicks)
big = {i: r for i, r in items.items() if int(r["Clicks"]) >= 100}
ctr = {i: int(r["Clicks"]) / int(r["Impressions"]) for i, r in big.items()}
cvr = {i: int(r["Conversions"]) / int(r["Clicks"]) for i, r in big.items()}
m_ctr, m_cvr = statistics.median(ctr.values()), statistics.median(cvr.values())
check("items with 100+ clicks", len(big), 7)
check("median CTR %", f"{m_ctr * 100:.2f}", "2.72")
check("median conversion rate %", f"{m_cvr * 100:.2f}", "3.68")
check("weak listing by CTR (< 0.5 x median)", sorted(i for i in big if ctr[i] < 0.5 * m_ctr), ["LO-SHADE-LINEN"])
check("CTR of LO-SHADE-LINEN %", f"{ctr['LO-SHADE-LINEN'] * 100:.2f}", "0.95")
exp = {i: int(r["Clicks"]) * m_cvr for i, r in items.items() if int(r["Conversions"]) == 0}
check("spends without converting (expected >= 3)", sorted((i, f"{e:.1f}", items[i]["Cost"]) for i, e in exp.items() if e >= 3),
      [("LO-SCONCE-WALL", "9.6", "320.00")])
check("review (1 to under 3 expected)", sorted((i, f"{e:.1f}") for i, e in exp.items() if 1 <= e < 3), [("LO-SHADE-DRUM", "1.5")])
check("spend of disapproved items before they stopped",
      sorted((i, items[i]["Cost"]) for i in diag if diag[i]["Status"] == "Disapproved" and i in items),
      [("LO-GLOBE-PEND", "140.00"), ("LO-SHADE-DRUM", "45.00")])
check("item in the ad report but not in the feed", sorted(i for i in items if i not in feed), ["LO-STRIP-5M"])

print()
print(f"{sum(results)} of {len(results)} OK")
sys.exit(0 if all(results) else 1)
