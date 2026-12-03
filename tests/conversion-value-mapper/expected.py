#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from the files in input/.

Standard library only. Run from any directory:

    python3 -I tests/conversion-value-mapper/expected.py

Prints OK or MISMATCH per value; exit code 1 if any value does not match.
"""
import csv
import sys
from collections import defaultdict
from datetime import datetime, timedelta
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


def r2(x):
    return f"{x:,.2f}"


actions = read("google-ads-conversion-actions.csv")
items = read("google-shopping-items.csv")
camps = {r["Campaign"]: r for r in read("google-campaigns.csv")}
meta = read("meta-campaigns.csv")
costs = {r["Variant SKU"]: r for r in read("product-costs-and-map.csv")}
refunds = {(r["Name"], r["Lineitem sku"]): r for r in read("shopify-line-refunds.csv")}
visits = defaultdict(list)
for v in read("order-visits.csv"):
    visits[v["Name"]].append(v)

# 1. conversion actions
prim = [a for a in actions if a["Action optimization"] == "Primary action"]
check("primary actions", [a["Conversion action"] for a in prim], ["Shopify - Purchase", "Newsletter signup"])
nl = next(a for a in actions if a["Conversion action"] == "Newsletter signup")
check("newsletter signup: conversions, value, static value", (nl["Conversions"], nl["Conv. value"], nl["Default value"]), ("96", "1440.00", "15.00"))
pur = next(a for a in actions if a["Conversion action"] == "Shopify - Purchase")
pv, pc = float(pur["Conv. value"]), int(pur["Conversions"])
check("purchase value and conversions", (r2(pv), pc), ("17,165.40", 235))
check("newsletter share of value bidding sees %", f"{1440 / (pv + 1440) * 100:.1f}", "7.7")

# 2. store economics (same rules as shopify-ads-roas)
orders, paid = defaultdict(list), {}
for r in read("shopify-order-lines.csv"):
    if r["Financial Status"] != "paid" or not r["Paid at"] or "Bogus" in r["Payment Method"]:
        continue
    orders[r["Name"]].append(r)
    paid[r["Name"]] = datetime.strptime(r["Paid at"][:19], "%Y-%m-%d %H:%M:%S") + timedelta(hours=5)


def econ(o, r):
    s, q = r["Lineitem sku"], int(r["Lineitem quantity"])
    net = float(r["Lineitem price"]) * q - float(r["Lineitem discount"])
    c = costs[s]
    u = float(c["Unit cost"])
    cogs, ship, fee = u * q, float(c["Shipping and fulfilment per unit"]) * q, 0.03 * net
    rf = refunds.get((o, s))
    ref = float(rf["Refund amount"]) if rf else 0.0
    if rf and rf["Restocked"] == "yes":
        cogs -= u * int(rf["Refunded quantity"])
    return s, net - ref, net - ref - cogs - ship - fee


E = {o: [econ(o, r) for r in rs] for o, rs in orders.items()}
winner = {}
for o in orders:
    el = []
    for v in visits.get(o, []):
        vt = datetime.strptime(v["Visit time (UTC)"], "%Y-%m-%d %H:%M")
        if (v["Paid click verified"].startswith("yes") and datetime(2026, 10, 5) <= vt < datetime(2026, 11, 4)
                and vt <= paid[o] and paid[o] - vt <= timedelta(days=14)):
            el.append((vt, v))
    if el:
        v = max(el, key=lambda x: x[0])[1]
        if v["utm_content"]:
            winner[o] = v["utm_content"]
mnet = sum(n for o in winner for _, n, _ in E[o])
check("matched orders and average net per order", (len(winner), r2(mnet / len(winner))), (216, "63.11"))
check("average purchase value in Google", r2(pv / pc), "73.04")
check("value per purchase above store net %", f"{(pv / pc) / (mnet / len(winner)) * 100 - 100:.1f}", "15.7")

# 3. contribution margin per SKU (all store sales in the period)
sold = defaultdict(lambda: [0.0, 0.0])
for o, ls in E.items():
    local = paid[o] - timedelta(hours=5)
    if datetime(2026, 10, 5) <= local < datetime(2026, 11, 4):
        for s, n, c in ls:
            sold[s][0] += n
            sold[s][1] += c
cm = {s: v[1] / v[0] for s, v in sold.items()}
check("margin floor lamp / strip / pendant / bulb %",
      tuple(f"{cm[s] * 100:.1f}" for s in ("LO-FLOOR-BRASS", "LO-STRIP-3M", "LO-PEND-OAK", "LO-BULB-E27-4")),
      ("25.7", "21.7", "46.2", "38.7"))
check("lowest and highest margin", (min(cm, key=cm.get), max(cm, key=cm.get)), ("LO-STRIP-3M", "LO-GLOBE-PEND"))

# 4. reconciliation per Google campaign: V = purchase value, C = contribution of matched orders
EXP = {
    "Shopping - Pendant Lamps": ("5,980.00", "2,213.84", "2.70", "400%", "148", "270"),
    "Shopping - Lamps": ("6,112.80", "1,394.77", "4.38", "350%", "80", "438"),
    "Shopping - Bulbs & Accessories": ("5,072.60", "1,292.83", "3.92", "300%", "76", "392"),
}
for cname, exp in EXP.items():
    its = [r for r in items if r["Campaign"] == cname]
    V = sum(float(r["Conv. value"]) for r in its)
    ids = {r["Item ID"] for r in its}
    C = sum(c for o in winner if winner[o] in ids for _, _, c in E[o])
    t = camps[cname]["Target ROAS"]
    tv = float(t.rstrip("%"))
    check(f"reconciliation {cname}", (r2(V), r2(C), f"{V / C:.2f}", t, f"{tv * C / V:.0f}", f"{V / C * 100:.0f}"), exp)

# 5. Meta, estimated (no verified Meta clicks): conversions x store net per order of the product x margin
mp = next(r for r in meta if r["Campaign name"] == "Pendant Lamps - Prospecting")
meta_start = datetime.fromisoformat(mp["Reporting starts"]).date()
meta_end = datetime.fromisoformat(mp["Reporting ends"]).date()
pend_orders = [
    ls for order, ls in E.items()
    if meta_start <= (paid[order] - timedelta(hours=5)).date() <= meta_end
    and any(s == "LO-PEND-OAK" for s, _, _ in ls)
]
pend_net_per_order = sum(n for ls in pend_orders for s, n, _ in ls if s == "LO-PEND-OAK") / len(pend_orders)
Cm = int(mp["Purchases"]) * pend_net_per_order * cm["LO-PEND-OAK"]
check("Meta pendant: V, estimated C, V/C", (r2(float(mp["Purchases conversion value"])), r2(Cm), f"{float(mp['Purchases conversion value']) / Cm:.2f}"),
      ("3,888.00", "1,638.65", "2.37"))

print()
print(f"{sum(results)} of {len(results)} OK")
sys.exit(0 if all(results) else 1)
