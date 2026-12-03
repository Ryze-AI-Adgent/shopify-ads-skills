from argparse import ArgumentParser
import csv
from collections import defaultdict
from decimal import Decimal
from pathlib import Path


def rows(path, fields):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        missing = set(fields) - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"{path.name}: missing columns {', '.join(sorted(missing))}")
        for row in reader:
            if any(not (row[field] or "").strip() for field in fields):
                raise ValueError(f"{path.name}:{reader.line_num}: blank required value")
            yield row


def amount(value):
    result = Decimal(value)
    if not result.is_finite() or result < 0:
        raise ValueError(f"invalid monetary value {value!r}")
    return result


def margin_labels(costs):
    labels = {}
    fields = ("Variant SKU", "Price", "Unit cost", "Shipping and fulfilment per unit",
              "Payment fee rate", "Google item ID")
    for row in rows(costs, fields):
        item = row["Google item ID"].strip()
        if item in labels:
            raise ValueError(f"duplicate mapping for Google item ID {item}; select one effective snapshot")
        price, cost, shipping = map(amount, (row[field] for field in fields[1:4]))
        raw_rate = row["Payment fee rate"].strip()
        if not raw_rate.endswith("%"):
            raise ValueError("payment fee rate must end with %")
        fee = amount(raw_rate[:-1]) / 100
        if price == 0 or fee > 1:
            raise ValueError("positive price and payment fee at most 100% required")
        margin = (price - cost - shipping) / price - fee
        tier = ("margin-high" if margin >= Decimal(".40") else
                "margin-mid" if margin >= Decimal(".30") else "margin-low")
        labels[item] = (row["Variant SKU"].strip(), tier, margin)
    return labels


def main():
    parser = ArgumentParser(description="Join Google Shopping items with a single Shopify costs and ID snapshot.")
    parser.add_argument("costs", type=Path)
    parser.add_argument("ads", type=Path)
    args = parser.parse_args()
    try:
        labels = margin_labels(args.costs)
        spend = defaultdict(Decimal)
        totals = defaultdict(Decimal)
        for row in rows(args.ads, ("Item ID", "Cost")):
            spend[row["Item ID"].strip()] += amount(row["Cost"])
        for item, cost in spend.items():
            totals[labels[item][1] if item in labels else "unmapped"] += cost
    except (OSError, ValueError, ArithmeticError) as error:
        parser.exit(2, f"Input error: {error}\n")
    for item in sorted(spend):
        if item in labels:
            sku, tier, margin = labels[item]
            breakeven = f"{1 / margin:.2f}x" if margin > 0 else "unavailable"
            print(f"{item} | {sku} | {tier} | spend {spend[item]:.2f} | break-even ROAS {breakeven}")
        else:
            print(f"{item} | unmapped | spend {spend[item]:.2f}")
    print("Spend by suggested margin label:")
    for tier, cost in sorted(totals.items()):
        print(f"  {tier}: {cost:.2f}")


if __name__ == "__main__":
    main()
