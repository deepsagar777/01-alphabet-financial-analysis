import csv
from math import comb, sqrt
from pathlib import Path
from statistics import mean, median, stdev

ROOT = Path(__file__).resolve().parent

def growth(prior, current):
    if prior <= 0 or current < 0:
        raise ValueError('Invalid revenue')
    return 100 * (current / prior - 1)

def read_growth():
    with (ROOT / 'revenue.csv').open(newline='') as f:
        return [(r['quarter'], growth(int(r['prior_revenue']), int(r['current_revenue']))) for r in csv.DictReader(f)]

def wilson(k, n, z=1.959963984540054):
    if not 0 <= k <= n or n <= 0:
        raise ValueError('Invalid counts')
    p = k/n
    d = 1+z*z/n
    c = (p+z*z/(2*n))/d
    h = z*sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return max(0,c-h), min(1,c+h)

def probability_at_least_two(p):
    if not 0 <= p <= 1:
        raise ValueError('Invalid probability')
    return sum(comb(4,k)*p**k*(1-p)**(4-k) for k in range(2,5))

def main():
    rows = read_growth()
    values = [v for _,v in rows]
    k = sum(v < 5 for v in values)
    lo, hi = wilson(k,len(values))
    print(f'Mean {mean(values):.4f}; median {median(values):.4f}; sample SD {stdev(values):.4f}')
    print(f'Below target {k}/{len(values)}; Wilson interval {lo:.4f} to {hi:.4f}')
    with (ROOT/'growth.csv').open('w',newline='') as f:
        w = csv.writer(f,lineterminator='\n'); w.writerow(['quarter','growth_pct','below_5_pct']); w.writerows((q,f'{v:.6f}',int(v<5)) for q,v in rows)
    with (ROOT/'scenarios.csv').open('w',newline='') as f:
        w = csv.writer(f,lineterminator='\n'); w.writerow(['assumed_miss_probability','probability_at_least_two_of_four']); w.writerows((p,f'{probability_at_least_two(p):.6f}') for p in (.2,.4,.6))

if __name__ == '__main__':
    main()
