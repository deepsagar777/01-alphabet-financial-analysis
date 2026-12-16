# Alphabet financial data intelligence (2018–2023)

Revenue growth tells only part of a company's story. This project looks at how Alphabet's revenue, profitability and cash generation changed over six financial years. It uses figures from two annual reports and a small Python program to make the calculations repeatable.

This is an independent learning project for a business and quantitative computing portfolio. The historical data end in 2023; development took place in December 2026. The 2023 annual report was filed in 2024, so this is a retrospective study, not a prediction made in 2023.

## What the data show

- Revenue grew from $136.819 billion in 2018 to $307.394 billion in 2023, a compound annual growth rate of 17.57% over five intervals.
- Operating margin rose from 20.12% to 27.42%. It peaked at 30.55% in 2021 within this sample.
- Revenue increased in 2022, but net income fell from $76.033 billion to $59.972 billion. Higher sales do not automatically mean higher profits.
- Free cash flow, defined here as operating cash flow less cash purchases of property and equipment, reached $69.495 billion in 2023.

![Annual revenue](outputs/revenue.svg)

## Run the analysis

Use Python 3.10 or later from the repository root:

```sh
python -m pip install -r requirements.txt
python analysis.py
python -m unittest discover -s tests -v
```

The script reads the financial data and generates a metrics CSV and three PNG charts in the outputs folder.

## Project files

- [Research report](REPORT.md)
- [Original financial figures](data/financials.csv)
- [Source filings and data dictionary](SOURCES.md)
- [Python analysis](analysis.py)
- [Calculation results](outputs/metrics.csv)
- [Profit margins](outputs/margins.svg) and [cash flow](outputs/cash_flow.svg)
- [Tests](tests/test_analysis.py) and [local test results](outputs/test-results.txt)

The published charts are SVG versions of the same data. Run the Python script to regenerate PNG charts.

## Historical research notes

- [February 2023 — Alphabet business segment review](feb-2023/README.md): a retrospective study using only information available by 28 February 2023.

- [March 2023 — Business costs and profitability](mar-2023/README.md): a cost and margin analysis using the FY2022 reporting basis.

- [April 2023 — Cash flow and capital investment](apr-2023/README.md): quarterly cash-flow analysis and a practical investment stress test.

- [May 2023 — Capital allocation under uncertainty](may-2023/README.md): binary optimization and a practical investment-selection case.

- [June 2023 — Revenue growth, statistics and probability](jun-2023/README.md): descriptive statistics, uncertainty and a revenue-risk review.

- [July 2023 — Regression and predictive business analytics](jul-2023/README.md): chronological forecast evaluation against simple baselines.

## Scope and authorship

Six annual observations are enough for a descriptive exercise, not for a credible machine-learning forecast or a causal study. The project does not claim an affiliation with Alphabet or any university. This initial version was prepared with AI assistance. The portfolio owner should reproduce the analysis, verify the inputs and explain the methods before presenting it as evidence of personal skills.
