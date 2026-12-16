"""February 2023 information cutoff. Uses only Python's standard library."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def read_rows(path=ROOT / "segments.csv"):
    with path.open(newline="", encoding="utf-8") as f:
        rows = [{k: int(v) for k, v in r.items()} for r in csv.DictReader(f)]
    if [r["year"] for r in rows] != [2020, 2021, 2022]:
        raise ValueError("Expected fiscal years 2020–2022")
    return rows

def calculate(rows):
    results = []
    previous = None
    for r in rows:
        if sum(r[k] for k in ("services", "cloud", "other", "hedging")) != r["total"]:
            raise ValueError("Revenue does not reconcile")
        if sum(r[k] for k in ("servicesProfit", "cloudProfit", "otherProfit", "corporate")) != r["profit"]:
            raise ValueError("Operating income does not reconcile")
        if min(r["total"], r["cloud"], r["services"]) <= 0:
            raise ValueError("Revenue denominators must be positive")
        results.append(dict(
            year=r["year"],
            cloud_share_pct=100*r["cloud"]/r["total"],
            cloud_growth_pct=None if previous is None else 100*(r["cloud"]-previous["cloud"])/previous["cloud"],
            cloud_margin_pct=100*r["cloudProfit"]/r["cloud"],
            services_margin_pct=100*r["servicesProfit"]/r["services"],
            group_margin_pct=100*r["profit"]/r["total"],
            cloud_contribution_pct=None if previous is None or r["total"] == previous["total"] else 100*(r["cloud"]-previous["cloud"])/(r["total"]-previous["total"])))
        previous = r
    return results

def main():
    metrics = calculate(read_rows())
    with (ROOT / "metrics.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=metrics[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows({k: f"{v:.6f}" if isinstance(v,float) else v for k,v in r.items()} for r in metrics)
    for r in metrics:
        print(r)

if __name__ == "__main__":
    main()
