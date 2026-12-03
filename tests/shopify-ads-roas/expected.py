#!/usr/bin/env python3
"""Recalculate the numbers of expected.md from the files in input/.

Standard library only. Run from any directory:

    python3 -I tests/shopify-ads-roas/expected.py

Each line prints the value computed from the data, the value written in expected.md and OK or
MISMATCH. The exit code is 1 if any number does not match.
"""
import csv
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path

INPUT = Path(__file__).resolve().parent / "input"
CLICK_START, CLICK_END = datetime(2026, 10, 5), datetime(2026, 11, 4)  # UTC, end exclusive
WINDOW = timedelta(days=14)
STORE_UTC_OFFSET = timedelta(hours=5)  # order times are -0500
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


lines = read("shopify-order-lines.csv")
refunds = {(r["Name"], r["Lineitem sku"]): r for r in read("shopify-line-refunds.csv")}
visits = defaultdict(list)
for v in read("order-visits.csv"):
    visits[v["Name"]].append(v)
items = {r["Item ID"]: r for r in read("google-shopping-items.csv")}
camps = {r["Campaign"]: r for r in read("google-campaigns.csv")}
meta = read("meta-campaigns.csv")
costs = {r["Variant SKU"]: r for r in read("product-costs-and-map.csv")}

# ---- paid orders only
orders, paid_at, dropped = defaultdict(list), {}, set()
for r in lines:
    if r["Financial Status"] != "paid" or not r["Paid at"] or "Bogus" in r["Payment Method"]:
        dropped.add(r["Name"])
        continue
    orders[r["Name"]].append(r)
    paid_at[r["Name"]] = datetime.strptime(r["Paid at"][:19], "%Y-%m-%d %H:%M:%S") + STORE_UTC_OFFSET
check("orders dropped (voided or test)", len(dropped), 3)
check("paid orders kept", len(orders), 433)


def econ(order, r):
    sku, q = r["Lineitem sku"], int(r["Lineitem quantity"])
    net = float(r["Lineitem price"]) * q - float(r["Lineitem discount"])
    c = costs[sku]
    unit = float(c["Unit cost"])
    cogs, ship, fee = unit * q, float(c["Shipping and fulfilment per unit"]) * q, 0.03 * net
    rf = refunds.get((order, sku))
    refund = float(rf["Refund amount"]) if rf else 0.0
    if rf and rf["Restocked"] == "yes":
        cogs -= unit * int(rf["Refunded quantity"])
    netr = net - refund
    return {"sku": sku, "net": netr, "contrib": netr - cogs - ship - fee}


E = {o: [econ(o, r) for r in rs] for o, rs in orders.items()}

# ---- order buckets
bucket, winner = {}, {}
for o in orders:
    t, vs, elig = paid_at[o], visits.get(o, []), []
    for v in vs:
        vt = datetime.strptime(v["Visit time (UTC)"], "%Y-%m-%d %H:%M")
        if v["Paid click verified"].startswith("yes") and CLICK_START <= vt < CLICK_END and vt <= t and t - vt <= WINDOW:
            elig.append((vt, v))
    if elig:
        v = max(elig, key=lambda x: x[0])[1]
        if v["utm_content"]:
            bucket[o], winner[o] = "matched", v["utm_content"]
        else:
            bucket[o] = "paid but unmatched"
    elif any(v["Paid click verified"].startswith("yes") for v in vs):
        bucket[o] = "verified click outside window"
    elif vs:
        bucket[o] = "unverified paid visit"
    else:
        bucket[o] = "no visit"
b = Counter(bucket.values())
check("matched orders", b["matched"], 216)
check("paid but unmatched", b["paid but unmatched"], 1)
check("verified click outside window", b["verified click outside window"], 2)
check("unverified paid visit (Meta UTM only)", b["unverified paid visit"], 65)
check("no visit", b["no visit"], 149)

# ---- spend and coverage
g_total = sum(float(r["Cost"]) for r in items.values())
m_total = sum(float(r["Amount spent (USD)"]) for r in meta)
g_mapped = sum(float(r["Cost"]) for i, r in items.items() if i in costs)
meta_mapped = sum(float(r["Amount spent (USD)"]) for r in meta
                  if any(c["Meta campaign (single product, verified)"] == r["Campaign name"] for c in costs.values()))
check("Google spend", r2(g_total), "5,280.00")
check("Meta spend", r2(m_total), "2,000.00")
check("unmapped Google spend (LO-STRIP-5M)", r2(g_total - g_mapped), "60.00")
check("account coverage %", f"{(g_mapped + meta_mapped) / (g_total + m_total) * 100:.1f}", "84.1")
bulbs = [r for r in items.values() if r["Campaign"] == "Shopping - Bulbs & Accessories"]
check("Bulbs campaign coverage %",
      f"{sum(float(r['Cost']) for r in bulbs if r['Item ID'] in costs) / sum(float(r['Cost']) for r in bulbs) * 100:.1f}", "96.0")

# ---- part A: blended proxy (orders paid in the click period, store time)
sold = defaultdict(lambda: [0.0, 0.0])
for o, ls in E.items():
    local = paid_at[o] - STORE_UTC_OFFSET
    if datetime(2026, 10, 5) <= local < datetime(2026, 11, 4):
        for l in ls:
            sold[l["sku"]][0] += l["net"]
            sold[l["sku"]][1] += l["contrib"]


def proxy(sku, extra=0.0):
    spend = float(items[sku]["Cost"]) + extra
    n, c = sold[sku]
    return f"{n / spend:.2f}", f"{n / c:.2f}"


check("proxy / sold break-even, pendant (Google + Meta single-product spend)", proxy("LO-PEND-OAK", 900), ("3.54", "2.16"))
check("proxy / sold break-even, floor lamp", proxy("LO-FLOOR-BRASS"), ("2.85", "3.89"))
check("proxy / sold break-even, LED strip", proxy("LO-STRIP-3M"), ("3.98", "4.60"))
check("proxy / sold break-even, wall sconce", proxy("LO-SCONCE-WALL"), ("1.44", "2.15"))

# ---- part B per advertised item
EXP = {
    # item: (matched orders, matched net, contribution, store ROAS, break-even, ratio, after ads, platform ROAS)
    "LO-PEND-OAK": (40, "4,872.00", "2,213.84", "3.25", "2.20", "1.48", "713.84", "3.99"),
    "LO-FLOOR-BRASS": (22, "2,826.00", "648.82", "2.17", "4.36", "0.50", "-651.18", "3.29"),
    "LO-DESK-WHT": (14, "910.00", "406.70", "2.17", "2.24", "0.97", "-13.30", "2.51"),
    "LO-BULB-E27-4": (52, "1,248.00", "482.56", "3.47", "2.59", "1.34", "122.56", "3.96"),
    "LO-STRIP-3M": (58, "2,067.20", "443.76", "3.00", "4.66", "0.64", "-246.24", "3.52"),
    "LO-SHADE-LINEN": (21, "945.00", "349.65", "2.86", "2.70", "1.06", "19.65", "3.39"),
}
camp_sum = defaultdict(lambda: [0.0, 0.0, 0.0])
for i, r in items.items():
    os_ = [o for o in winner if winner[o] == i]
    net = sum(l["net"] for o in os_ for l in E[o])
    con = sum(l["contrib"] for o in os_ for l in E[o])
    sp = float(r["Cost"])
    s = camp_sum[r["Campaign"]]
    s[0] += sp; s[1] += net; s[2] += con
    if i in EXP:
        got = (len(os_), r2(net), r2(con), f"{net / sp:.2f}", f"{net / con:.2f}", f"{net / sp / (net / con):.2f}",
               r2(con - sp), f"{float(r['Conv. value']) / sp:.2f}")
        check(f"part B {i}", got, EXP[i])
check("Lamps campaign contribution after ads", r2(camp_sum["Shopping - Lamps"][2] - camp_sum["Shopping - Lamps"][0]), "-870.23")
check("Bulbs campaign contribution after ads",
      r2(camp_sum["Shopping - Bulbs & Accessories"][2] - camp_sum["Shopping - Bulbs & Accessories"][0]), "-222.17")
check("bridge: matched / Google purchases", f"{b['matched'] / sum(int(r['Conversions']) for r in items.values()):.2f}", "0.92")

# ---- zero results (break-even cost per order at list price)
for sku, exp in (("LO-SCONCE-WALL", "5.98"), ("LO-SHADE-DRUM", "2.84")):
    c = costs[sku]
    price = float(c["Price"])
    unit = price - float(c["Unit cost"]) - float(c["Shipping and fulfilment per unit"]) - 0.03 * price
    check(f"expected orders at break-even CPA, {sku}", f"{float(items[sku]['Cost']) / unit:.2f}", exp)

# ---- return scenario for the pendant increase: 4 of 40 pendants returned
p_os = [o for o in winner if winner[o] == "LO-PEND-OAK"]
net = sum(l["net"] for o in p_os for l in E[o]); con = sum(l["contrib"] for o in p_os for l in E[o])
for restock, exp in ((True, "1.28"), (False, "1.16")):
    n2 = net - 4 * 120
    c2 = con - 4 * 120 + (4 * 48 if restock else 0)
    check(f"pendant ratio with 4 returns, restocked={restock}", f"{n2 / 1500 / (n2 / c2):.2f}", exp)

# ---- budget tests
check("Pendant campaign daily spend / budget", (camps["Shopping - Pendant Lamps"]["Avg. daily cost"], camps["Shopping - Pendant Lamps"]["Budget"]), ("50.00", "50.00"))
check("Lamps campaign trim to 90% of actual daily spend", r2(float(camps["Shopping - Lamps"]["Avg. daily cost"]) * 0.9), "67.95")
check("action spend (floor + sconce + strip)", r2(1300 + 320 + 690), "2,310.00")
check("measured loss on those scopes", r2(651.18 + 320 + 246.24), "1,217.42")

print()
print(f"{sum(results)} of {len(results)} OK")
sys.exit(0 if all(results) else 1)
