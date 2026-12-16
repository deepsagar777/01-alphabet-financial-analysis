# July 2023 — Regression and predictive business analytics

Historical information cutoff: July 31, 2023. Developed in December 2026 with AI assistance.

## Research question

Can a linear regression trend outperform simple quarterly revenue forecasts for Alphabet?

Fourteen quarters (2020 Q1–2023 Q2) are drawn from SEC-filed earnings releases. Three methods are compared on six one-step-ahead forecasts, each using only preceding quarters.

| Model | MAE (USD bn) | RMSE (USD bn) | Bias (USD bn) |
|---|---:|---:|---:|
| Last quarter | 4.603 | 5.283 | 0.120 |
| Seasonal naive | 5.316 | 6.656 | -5.316 |
| Linear regression | 8.351 | 8.785 | 8.351 |

The simple last-quarter baseline performed best in this small evaluation. Linear regression overpredicted all six test quarters. The result is useful because a model should earn its complexity through evidence, rather than being preferred just because it uses regression.

![Forecast comparison](forecast.svg)

## Reproduce

Python 3.10+; standard library only.

```sh
python analysis.py
python -m unittest -v
```

See [methods](METHODS.md), [business case](BUSINESS_CASE.md), [source filings](SOURCES.md), [input data](revenue.csv), [backtest results](backtest.csv), [model scores](scores.csv), and [local test results](test-results.txt).

## What this study does not establish

The six test predictions are too few to guarantee future performance. The forecasts are reconstructed retrospectively, not contemporaneous forecasts issued in 2023. The Q3 2023 actual result is excluded to respect the cutoff. This project is not associated with Alphabet, and is not financial advice. Reproduce and explain the code before presenting it as evidence of personal technical ability.
