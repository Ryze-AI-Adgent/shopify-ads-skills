#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from the files in input/.

Standard library only. Run from any directory:

    python3 -I tests/shopify-promo-planner/expected.py

Each line prints the value computed from the data, the value written in expected.md and OK or
MISMATCH. The exit code is 1 if any number does not match.
"""
import csv
import sys
from datetime import date
from pathlib import Path

INPUT = Path(__file__).resolve().parent / "input"
results = []


def read(name):
    with open(INPUT / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(label, computed, expected):
    ok = computed == expected
    results.append(ok)
    print(f"{'OK      ' if ok else 'MISMATCH'}  {label}: computed {computed}, expected {expected}")


def pct(x):
    return f"{x * 100:.1f}%"


costs = {r["Variant SKU"]: r for r in read("product-costs-and-map.csv")}
items = {r["Item ID"]: r for r in read("google-shopping-items.csv")}
camps = {r["Campaign"]: r for r in read("google-campaigns.csv")}
meta = {r["Campaign name"]: r for r in read("meta-campaigns.csv")}
plan = {r["Variant SKU"]: r for r in read("promo-plan.csv")}


def disc(sku):
    return float(plan[sku]["Planned discount"].rstrip("%")) / 100 if sku in plan else 0.0


def econ(sku, d=0.0):
    """List price, sale price, contribution per unit at that price, variable cost per unit, fee rate."""
    c = costs[sku]
    p = float(c["Price"])
    fee = float(c["Payment fee rate"].rstrip("%")) / 100
    var = float(c["Unit cost"]) + float(c["Shipping and fulfilment per unit"])
    ps = p * (1 - d)
    return p, ps, ps - var - fee * ps, var, fee


def target(sku):
    return float(camps[items[sku]["Campaign"]]["Target ROAS"].rstrip("%")) / 100


s0, s1 = plan["LO-PEND-OAK"]["Sale start"], plan["LO-PEND-OAK"]["Sale end"]
check("sale length in days", (date.fromisoformat(s1) - date.fromisoformat(s0)).days + 1, 4)

# ---- per product at the sale price
rows = {}
for sku in plan:
    if sku not in costs:
        continue
    p, ps, cs, var, fee = econ(sku, disc(sku))
    c0 = econ(sku)[2]
    t = target(sku)
    dmax = 1 - var / (p * (1 - fee))                       # discount where contribution before ads reaches 0
    ps_t = var / (1 - fee - 1 / t)                         # sale price whose break-even ROAS equals the target
    d_t = 1 - ps_t / p
    rows[sku] = {
        "margin": pct(cs / ps),
        "be": f"{ps / cs:.2f}" if cs > 0 else "none",
        "uplift": pct(c0 / cs - 1) if cs > 0 else "none",
        "dmax": pct(dmax),
        "d_target": pct(d_t) if d_t > 0 else "none",
        "cs": f"{cs:.2f}",
    }

EXPECTED = {
    "LO-PEND-OAK": {"margin": "34.5%", "be": "2.90", "uplift": "70.3%", "dmax": "48.5%", "d_target": "30.6%", "cs": "33.12"},
    "LO-FLOOR-BRASS": {"margin": "15.5%", "be": "6.44", "uplift": "208.4%", "dmax": "37.0%", "d_target": "10.7%", "cs": "20.95"},
    "LO-DESK-WHT": {"margin": "38.9%", "be": "2.57", "uplift": "27.7%", "dmax": "46.1%", "d_target": "23.6%", "cs": "22.75"},
    "LO-BULB-E27-4": {"margin": "28.4%", "be": "3.52", "uplift": "60.3%", "dmax": "39.9%", "d_target": "8.4%", "cs": "5.79"},
    "LO-STRIP-3M": {"margin": "-8.3%", "be": "none", "uplift": "none", "dmax": "24.0%", "d_target": "none", "cs": "-2.20"},
    "LO-SHADE-LINEN": {"margin": "22.0%", "be": "4.55", "uplift": "110.2%", "dmax": "38.1%", "d_target": "5.8%", "cs": "7.92"},
}
for sku, exp in EXPECTED.items():
    check(f"sale economics {sku}", rows[sku], exp)

check("planned SKUs without a cost (needs-input)", [s for s in plan if s not in costs], ["LO-STRIP-5M"])

# ---- items whose sale break-even ROAS is above the campaign target
above = [s for s in rows if rows[s]["be"] == "none" or float(rows[s]["be"]) > target(s)]
check("sale items above their campaign target or losing before ads", above,
      ["LO-FLOOR-BRASS", "LO-BULB-E27-4", "LO-STRIP-3M", "LO-SHADE-LINEN"])

# ---- campaign break-even at sale prices, weighted by last period's Shopping conversions
camp_be = {}
for cn in camps:
    ns = cc = ns0 = cc0 = 0.0
    for i, it in items.items():
        if it["Campaign"] != cn or i not in costs:
            continue
        q = float(it["Conversions"])
        _, ps, cs, _, _ = econ(i, disc(i))
        p, _, c0, _, _ = econ(i)
        ns, cc, ns0, cc0 = ns + q * ps, cc + q * cs, ns0 + q * p, cc0 + q * c0
    camp_be[cn] = (f"{ns0 / cc0:.2f}", f"{ns / cc:.2f}", camps[cn]["Target ROAS"])
check("campaign break-even, regular and sale", camp_be, {
    "Shopping - Pendant Lamps": ("2.13", "2.90", "400%"),
    "Shopping - Lamps": ("2.58", "4.01", "350%"),
    "Shopping - Bulbs & Accessories": ("3.27", "9.80", "300%"),
})

# ---- Meta single-product campaign (from the ID map): last ROAS scaled to sale prices
m = meta["Pendant Lamps - Prospecting"]
roas = float(m["Purchases conversion value"]) / float(m["Amount spent (USD)"])
check("Meta Pendant Lamps - Prospecting: ROAS last period and at sale prices",
      (f"{roas:.2f}", f"{roas * (1 - disc('LO-PEND-OAK')):.2f}", rows["LO-PEND-OAK"]["be"]), ("4.32", "3.46", "2.90"))

check("spend last period on LO-STRIP-5M (no cost)", items["LO-STRIP-5M"]["Cost"], "60.00")

print()
print(f"{sum(results)} of {len(results)} numbers match.")
sys.exit(0 if all(results) else 1)
