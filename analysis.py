"""Compute annual financial metrics from Alphabet's reported figures (USD millions)."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIELDS = ('revenue', 'operating_income', 'net_income', 'operating_cash_flow', 'capex')


def load_data(path=ROOT / 'data/financials.csv'):
    with open(path, newline='', encoding='utf-8') as file:
        rows = [{key: int(value) for key, value in row.items()} for row in csv.DictReader(file)]
    if not rows:
        raise ValueError('No observations')
    years = [row['year'] for row in rows]
    if years != list(range(years[0], years[-1] + 1)):
        raise ValueError('Years must be consecutive, unique and sorted')
    if any(row['revenue'] <= 0 or row['capex'] < 0 for row in rows):
        raise ValueError('Revenue must be positive and capex nonnegative')
    return rows


def calculate(rows):
    result = []
    previous = None
    for row in rows:
        revenue = row['revenue']
        fcf = row['operating_cash_flow'] - row['capex']
        result.append({**row,
                       'revenue_growth_pct': None if previous is None else 100 * (revenue / previous - 1),
                       'operating_margin_pct': 100 * row['operating_income'] / revenue,
                       'net_margin_pct': 100 * row['net_income'] / revenue,
                       'free_cash_flow': fcf,
                       'fcf_margin_pct': 100 * fcf / revenue,
                       'capex_intensity_pct': 100 * row['capex'] / revenue})
        previous = revenue
    return result


def cagr(start, end, years):
    if start <= 0 or end <= 0 or years <= 0:
        raise ValueError('CAGR requires positive values and intervals')
    return 100 * ((end / start) ** (1 / years) - 1)


def main():
    rows = calculate(load_data())
    out = ROOT / 'outputs'
    out.mkdir(exist_ok=True)
    with (out / 'metrics.csv').open('w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows({k: round(v, 6) if isinstance(v, float) else v for k, v in row.items()} for row in rows)
    print(f"Revenue CAGR: {cagr(rows[0]['revenue'], rows[-1]['revenue'], rows[-1]['year'] - rows[0]['year']):.2f}%")
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    years = [r['year'] for r in rows]
    for filename, keys, labels, title, ylabel, scale in [
        ('revenue.png', ['revenue'], ['Revenue'], 'Alphabet annual revenue', 'USD billions', 1000),
        ('margins.png', ['operating_margin_pct','net_margin_pct'], ['Operating margin','Net margin'], 'Profitability by year', 'Percent', 1),
        ('cash_flow.png', ['operating_cash_flow','capex','free_cash_flow'], ['Operating cash flow','Capital spending','Free cash flow'], 'Cash generation and reinvestment', 'USD billions', 1000)]:
        fig, ax = plt.subplots(figsize=(8,4.5))
        for key, label in zip(keys, labels):
            ax.plot(years, [r[key]/scale for r in rows], marker='o', label=label)
        ax.set(title=title, xlabel='Fiscal year', ylabel=ylabel, xticks=years)
        ax.grid(axis='y', alpha=.25)
        ax.legend(frameon=False)
        fig.tight_layout()
        fig.savefig(out/filename, dpi=150)
        plt.close(fig)


if __name__ == '__main__':
    main()
