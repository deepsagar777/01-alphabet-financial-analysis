import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def read_data():
    with (ROOT / 'cash_flow.csv').open(newline='') as f:
        return [{k: v if k == 'period' else int(v) for k, v in r.items()} for r in csv.DictReader(f)]

def free_cash_flow(ocf, capex):
    if capex < 0:
        raise ValueError('Capex must be a positive cash outflow or zero')
    return ocf - capex

def scenario(ocf, capex, decline_pct, additional_capex, floor=15000):
    if not 0 <= decline_pct <= 100 or additional_capex < 0 or capex < 0 or floor < 0:
        raise ValueError('Invalid scenario assumptions')
    fcf = free_cash_flow(ocf * (1 - decline_pct / 100), capex + additional_capex)
    return fcf, fcf - floor

def main():
    rows = read_data()
    for row in rows:
        print(row['period'], free_cash_flow(row['operating_cash_flow'], row['capex']))
    for name, decline, extra in [('baseline',0,0), ('planned investment',0,1000), ('moderate stress',5,1000), ('severe stress',10,2000)]:
        print(name, scenario(23509,6289,decline,extra))

if __name__ == '__main__':
    main()
