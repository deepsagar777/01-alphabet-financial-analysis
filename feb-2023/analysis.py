"""Calculate historical segment ratios using the FY2022 reporting basis."""
import csv
from pathlib import Path

path = Path(__file__).with_name("segments.csv")
with path.open(newline="", encoding="utf-8") as f:
    rows = [{k: int(v) for k, v in row.items()} for row in csv.DictReader(f)]

previous = None
for r in rows:
    if r["services"] + r["cloud"] + r["other"] + r["hedging"] != r["total"]:
        raise ValueError("Revenue does not reconcile")
    if r["servicesProfit"] + r["cloudProfit"] + r["otherProfit"] + r["corporate"] != r["profit"]:
        raise ValueError("Operating income does not reconcile")
    growth = "n/a" if previous is None else f'{100 * (r["cloud"] / previous["cloud"] - 1):.2f}%'
    print(f'{r["year"]}: Cloud share {100*r["cloud"]/r["total"]:.2f}%, growth {growth}, '
          f'Cloud margin {100*r["cloudProfit"]/r["cloud"]:.2f}%, '
          f'group margin {100*r["profit"]/r["total"]:.2f}%')
    previous = r
