"""Illustrative cost-control scenarios, not forecasts or actual savings."""
import csv
from pathlib import Path
from decimal import Decimal as D

ROOT = Path(__file__).resolve().parent
SCENARIOS = [('Baseline',0,0,0,0,0), ('Pilot',1,2,3,100,0),
             ('Scaled',2,4,5,250,0), ('Stress',2,4,5,250,1)]

def baseline():
    with (ROOT/'costs.csv').open(newline='') as f:
        return next({k:D(v) for k,v in r.items()} for r in csv.DictReader(f) if r['year']=='2022')

def evaluate(row, name, cost_pct, marketing_pct, admin_pct, implementation, revenue_loss_pct):
    rates = [D(str(x)) for x in (cost_pct, marketing_pct, admin_pct, revenue_loss_pct)]
    implementation = D(str(implementation))
    if any(x < 0 or x >= 100 for x in rates) or implementation < 0:
        raise ValueError('Invalid scenario inputs')
    c,m,a,l = rates
    revenue = row['revenue']*(1-l/100)
    gross = (row['cost_of_revenue']*c+row['sales_marketing']*m+row['admin']*a)/100
    profit = row['operating_income']+gross-implementation-(row['revenue']-revenue)
    return dict(scenario=name,revenue=revenue,gross_savings=gross,implementation_cost=implementation,
                operating_income=profit,margin_pct=profit/revenue*100,
                profit_change=profit-row['operating_income'])

def main():
    results = [evaluate(baseline(), *s) for s in SCENARIOS]
    with (ROOT/'scenarios.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=results[0].keys(),lineterminator='\n')
        w.writeheader()
        w.writerows({k:format(v,'.4f') if isinstance(v,D) else v for k,v in r.items()} for r in results)

if __name__ == '__main__':
    main()
