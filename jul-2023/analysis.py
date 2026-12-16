import csv
from math import sqrt, isfinite
from pathlib import Path
from statistics import mean
ROOT = Path(__file__).resolve().parent


def load():
    with (ROOT / 'revenue.csv').open() as f:
        rows = [(r['quarter'], int(r['revenue_musd'])) for r in csv.DictReader(f)]
    expected = [f'{2020+i//4}Q{i%4+1}' for i in range(14)]
    if [q for q, _ in rows] != expected or any(v <= 0 for _, v in rows):
        raise ValueError('Invalid quarterly series')
    return rows


def trend(values):
    if len(values) < 2 or not all(isfinite(v) for v in values):
        raise ValueError('Need two or more finite observations')
    x = list(range(len(values)))
    xm, ym = mean(x), mean(values)
    b = sum((i-xm)*(v-ym) for i,v in zip(x,values))/sum((i-xm)**2 for i in x)
    return ym-b*xm, b


def predict(history):
    if len(history) < 4:
        raise ValueError('Need at least four quarters')
    a,b = trend(history)
    return {'last': history[-1], 'seasonal': history[-4], 'linear': a+b*len(history)}


def backtest(rows):
    return [{'quarter': rows[i][0], 'actual': rows[i][1], **predict([v for _,v in rows[:i]])} for i in range(8,len(rows))]


def scores(results, model):
    errors = [r[model]-r['actual'] for r in results]
    return {'mae': mean(abs(e) for e in errors), 'rmse': sqrt(mean(e*e for e in errors)), 'bias': mean(errors)}


def main():
    rows = load()
    results = backtest(rows)
    with (ROOT/'backtest.csv').open('w',newline='') as f:
        w = csv.DictWriter(f,fieldnames=results[0].keys(),lineterminator='\n'); w.writeheader()
        w.writerows({k: round(v,6) if isinstance(v,float) else v for k,v in r.items()} for r in results)
    with (ROOT/'scores.csv').open('w',newline='') as f:
        w = csv.DictWriter(f,fieldnames=['model','mae','rmse','bias'],lineterminator='\n'); w.writeheader()
        w.writerows({'model':m, **{k:round(v,6) for k,v in scores(results,m).items()}} for m in ('last','seasonal','linear'))
    print('Q3 2023 illustrative forecasts:',predict([v for _,v in rows]))

if __name__ == '__main__':
    main()
