"""Enumerate investment choices. All values are USD millions."""
import csv
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load_candidates():
    with (ROOT / 'candidates.csv').open(newline='', encoding='utf-8') as f:
        return [(r['id'], int(r['cost']), int(r['base_npv']), int(r['stress_npv'])) for r in csv.DictReader(f)]


def feasible(items, budget):
    if budget < 0 or any(r[1] <= 0 for r in items) or len({r[0] for r in items}) != len(items):
        raise ValueError('Invalid budget, costs or duplicate IDs')
    for bits in product((0, 1), repeat=len(items)):
        chosen = [r for r, bit in zip(items, bits) if bit]
        cost, base, stress = (sum(r[i] for r in chosen) for i in (1, 2, 3))
        if cost <= budget:
            yield ('+'.join(r[0] for r in chosen) or 'none', cost, base, stress)


def solve(items, budget, mode='robust'):
    if mode not in ('base', 'robust'):
        raise ValueError('Unknown objective')
    def key(r):
        return (r[2] if mode == 'base' else min(r[2], r[3]), -r[1], r[0])
    return max(feasible(items, budget), key=key)


def main():
    items = load_candidates()
    with (ROOT / 'results.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['budget','objective','projects','cost','base_npv','stress_npv'])
        for budget in (1000,1500,2000,2500):
            for mode in ('base','robust'):
                w.writerow([budget,mode,*solve(items,budget,mode)])


if __name__ == '__main__':
    main()
