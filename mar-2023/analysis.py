import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
COSTS = ('cost_of_revenue', 'rd', 'sales_marketing', 'admin')


def read_data():
    with (ROOT / 'costs.csv').open(newline='') as f:
        return [{k: int(v) for k, v in row.items()} for row in csv.DictReader(f)]


def analyze(rows):
    if [r['year'] for r in rows] != [2020, 2021, 2022]:
        raise ValueError('Expected 2020–2022 only')
    output = []
    for r in rows:
        total = sum(r[k] for k in COSTS)
        if r['revenue'] <= 0 or any(r[k] < 0 for k in COSTS):
            raise ValueError('Invalid inputs')
        if r['revenue'] - total != r['operating_income']:
            raise ValueError('Income does not reconcile')
        output.append(dict(year=r['year'], total_costs=total,
                           gross_margin_pct=100*(r['revenue']-r['cost_of_revenue'])/r['revenue'],
                           operating_margin_pct=100*r['operating_income']/r['revenue'],
                           rd_share_pct=100*r['rd']/r['revenue']))
    return output


def bridge(old, new):
    changes = {'revenue': new['revenue']-old['revenue']}
    changes.update({k: old[k]-new[k] for k in COSTS})
    if sum(changes.values()) != new['operating_income']-old['operating_income']:
        raise ValueError('Profit bridge does not reconcile')
    return changes


if __name__ == '__main__':
    rows = read_data()
    for row in analyze(rows):
        print(row)
    print('2021–2022 profit bridge:', bridge(rows[1], rows[2]))
