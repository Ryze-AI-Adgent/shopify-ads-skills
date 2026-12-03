#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from the files in input/.

Standard library only. Run from any directory:

    python3 -I tests/shopping-custom-labels/expected.py

Each line prints the value computed from the data, the value written in expected.md and OK or
MISMATCH. The exit code is 1 if any number does not match.
"""
import csv
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

INPUT = Path(__file__).resolve().parent / "input"
START, END = date(2026, 10, 5), date(2026, 11, 3)  # the Shopping report period, store dates, inclusive
DAYS = (END - START).days + 1
results = []


def read(name):
    with open(INPUT / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(label, computed, expected):
    ok = computed == expected
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'}  {label}: computed {computed}, expected {expected}")


def r2(x):
    return f"{x:,.2f}"


def pct(x):
    return f"{x * 100:.1f}%"


costs = {r["Variant SKU"]: r for r in read("product-costs-and-map.csv")}
products = {r["Variant SKU"]: r for r in read("shopify-products.csv")}
items = {r["Item ID"]: r for r in read("google-shopping-items.csv")}
camps = {r["Campaign"]: r for r in read("google-campaigns.csv")}
lines = read("shopify-order-lines.csv")

# ---- units sold in the period: orders with captured payment only, test orders dropped
units, dropped = defaultdict(int), set()
for r in lines:
    if r["Financial Status"] != "paid" or not r["Paid at"] or "Bogus" in r["Payment Method"]:
        dropped.add(r["Name"])
        continue
    d = date.fromisoformat(r["Paid at"][:10])
    if START <= d <= END:
        units[r["Lineitem sku"]] += int(r["Lineitem quantity"])
check("orders dropped (voided or test)", len(dropped), 3)
check("days in the period", DAYS, 30)


# ---- labels per SKU
def margin(sku):
    c = costs[sku]
    p = float(products[sku]["Variant Price"])
    fee = float(c["Payment fee rate"].rstrip("%")) / 100
    contrib = p - float(c["Unit cost"]) - float(c["Shipping and fulfilment per unit"]) - fee * p
    return contrib / p, contrib, p


def label0(m):
    return "margin-high" if m >= 0.40 else ("margin-mid" if m >= 0.30 else "margin-low")


def label1(u):
    return "sales-top" if u >= 20 else ("sales-steady" if u >= 5 else ("sales-slow" if u >= 1 else "sales-none"))


def label2(stock, u):
    if stock <= 0:
        return "stock-out"
    if u > 0 and stock / (u / DAYS) < 21:
        return "stock-low"
    return "stock-ok"


def label3(p):
    return "price-under-30" if p < 30 else ("price-30-99" if p < 100 else "price-100-plus")


labels = {}
for sku in products:
    if sku not in costs:
        continue
    m, contrib, p = margin(sku)
    stock = int(products[sku]["Variant Inventory Qty"])
    labels[sku] = (label0(m), label1(units[sku]), label2(stock, units[sku]), label3(p), m, contrib, p)

EXPECTED_LABELS = {
    "LO-PEND-OAK": ("margin-high", "sales-top", "stock-low", "price-100-plus", "47.0%"),
    "LO-FLOOR-BRASS": ("margin-mid", "sales-top", "stock-low", "price-100-plus", "35.9%"),
    "LO-DESK-WHT": ("margin-high", "sales-top", "stock-ok", "price-30-99", "44.7%"),
    "LO-DESK-BLK": ("margin-high", "sales-steady", "stock-ok", "price-30-99", "44.7%"),
    "LO-SCONCE-WALL": ("margin-high", "sales-slow", "stock-ok", "price-100-plus", "46.6%"),
    "LO-GLOBE-PEND": ("margin-high", "sales-slow", "stock-ok", "price-100-plus", "48.0%"),
    "LO-ARC-FLOOR": ("margin-high", "sales-slow", "stock-ok", "price-100-plus", "40.8%"),
    "LO-KIDS-MOON": ("margin-high", "sales-steady", "stock-ok", "price-30-99", "45.6%"),
    "LO-BULB-E27-4": ("margin-mid", "sales-top", "stock-ok", "price-under-30", "38.7%"),
    "LO-BULB-E14-2": ("margin-mid", "sales-steady", "stock-ok", "price-under-30", "34.5%"),
    "LO-STRIP-3M": ("margin-low", "sales-top", "stock-ok", "price-30-99", "23.3%"),
    "LO-SHADE-LINEN": ("margin-mid", "sales-top", "stock-ok", "price-30-99", "37.0%"),
    "LO-SHADE-DRUM": ("margin-high", "sales-slow", "stock-out", "price-30-99", "40.6%"),
    "LO-CORD-KIT": ("margin-high", "sales-steady", "stock-ok", "price-under-30", "44.4%"),
}
for sku, exp in EXPECTED_LABELS.items():
    l0, l1, l2, l3, m, _, _ = labels[sku]
    check(f"labels {sku}", (l0, l1, l2, l3, pct(m)), exp)



def cover(sku):
    return f"{int(products[sku]['Variant Inventory Qty']) / (units[sku] / DAYS):.1f}"


check("days of cover LO-PEND-OAK (72 units, 42 in stock)", (units["LO-PEND-OAK"], cover("LO-PEND-OAK")), (72, "17.5"))
check("days of cover LO-FLOOR-BRASS (27 units, 18 in stock)", (units["LO-FLOOR-BRASS"], cover("LO-FLOOR-BRASS")), (27, "20.0"))
check("days of cover LO-SHADE-LINEN (stays stock-ok)", (units["LO-SHADE-LINEN"], cover("LO-SHADE-LINEN")), (29, "25.9"))

# ---- break-even ROAS at list price against the campaign target
flags = []
for iid, it in items.items():
    if iid not in labels:
        continue
    be = 1 / labels[iid][4]
    target = float(camps[it["Campaign"]]["Target ROAS"].rstrip("%")) / 100
    if be > target:
        flags.append((iid, f"{be:.2f}", camps[it["Campaign"]]["Target ROAS"], it["Cost"], it["Conversions"]))
check("items whose list-price break-even ROAS is above their campaign target", flags,
      [("LO-STRIP-3M", "4.29", "300%", "690.00", "64")])

# ---- spend that cannot be labelled, out-of-stock spend, sellers with no Shopping row
unlabelled = [(i, it["Cost"]) for i, it in items.items() if i not in labels]
check("Shopping items not in the store or ID map", unlabelled, [("LO-STRIP-5M", "60.00")])
oos = [(i, it["Cost"], it["Conversions"]) for i, it in items.items() if i in labels and labels[i][2] == "stock-out"]
check("out-of-stock items with spend", oos, [("LO-SHADE-DRUM", "45.00", "0")])
missing = [(s, units[s], pct(labels[s][4])) for s in labels if s not in items and units[s] > 0]
check("store sellers with no row in the Shopping report", missing,
      [("LO-ARC-FLOOR", 2, "40.8%"), ("LO-KIDS-MOON", 8, "45.6%"), ("LO-BULB-E14-2", 7, "34.5%")])
check("spend at stake in these findings", r2(690 + 60 + 45), "795.00")

# ---- margin groups (custom_label_0) outside the pendant's own campaign
def group(name, exclude=("LO-PEND-OAK",)):
    skus = [s for s in labels if labels[s][0] == name and s not in exclude]
    ns = sum(units[s] * labels[s][6] for s in skus)
    c = sum(units[s] * labels[s][5] for s in skus)
    conv = sum(int(items[s]["Conversions"]) for s in skus if s in items)
    cost = sum(float(items[s]["Cost"]) for s in skus if s in items)
    top = max((1 / labels[s][4], s) for s in skus)
    return conv, r2(cost), f"{ns / c:.2f}", f"{top[0]:.2f}", top[1]


check("group margin-high (without the pendant)", group("margin-high"), (24, "1,040.00", "2.23", "2.46", "LO-SHADE-DRUM"))
check("group margin-mid", group("margin-mid"), (100, "1,990.00", "2.72", "2.90", "LO-BULB-E14-2"))
check("group margin-low", group("margin-low"), (64, "690.00", "4.29", "4.29", "LO-STRIP-3M"))

merged = [s for s in labels if labels[s][0] in ("margin-high", "margin-mid") and s != "LO-PEND-OAK"]
m_ns = sum(units[s] * labels[s][6] for s in merged)
m_c = sum(units[s] * labels[s][5] for s in merged)
check("merged margin-mid group (high without the pendant joins mid)",
      (len(merged), sum(int(items[s]["Conversions"]) for s in merged if s in items),
       r2(sum(float(items[s]["Cost"]) for s in merged if s in items)), f"{m_ns / m_c:.2f}"),
      (12, 124, "3,030.00", "2.52"))
check("products labelled", len(labels), 14)

print()
print(f"{sum(results)} of {len(results)} numbers match.")
sys.exit(0 if all(results) else 1)
