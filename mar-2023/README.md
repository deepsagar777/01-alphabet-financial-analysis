# March 2023 — Business costs and profitability

Project 001, Part 3. Historical information cutoff: 31 March 2023. Prepared in December 2026 as an AI-assisted learning project.

## Why this matters

Alphabet earned more revenue in 2022 than in 2021, but its operating profit fell. The aim of this exercise is to understand that difference using the company's income statement. The study uses only information available by March 2023.

## Results

All amounts below are in USD billions.

| Year | Revenue | Total costs | Operating income | Operating margin |
|---|---:|---:|---:|---:|
| 2020 | 182.527 | 141.303 | 41.224 | 22.59% |
| 2021 | 257.637 | 178.923 | 78.714 | 30.55% |
| 2022 | 282.836 | 207.994 | 74.842 | 26.46% |

Revenue grew by about 9.78% in 2022. Costs grew by about 16.25%. The company earned $25.199 billion more in revenue but spent $29.071 billion more on costs and operating expenses. The difference explains the $3.872 billion decline in operating income.

## Where did the extra costs come from?

![Profit bridge](profit-bridge.svg)

Cost of revenue accounted for the largest absolute increase ($15.264 billion). R&D spending increased by $7.938 billion, from $31.562 billion to $39.500 billion. Its share of revenue rose from 12.25% to 13.97%. These figures do not show how much was spent on AI specifically.

Operating margin fell by about 4.09 percentage points. The distinction between a percentage change and a percentage-point change is important here.

## Real-world problem and proposed solution

The financial analysis identifies a margin problem. The [business case](BUSINESS_CASE.md) takes the next step: it proposes controlled cost-saving trials, protects the R&D budget in the model, and tests what happens if revenue falls.

- [Decision model](decision_model.py)
- [Scenario results](scenarios.csv)
- [Five scenario tests](test_decision_model.py) and [local execution record](decision-test-results.txt)

The proposed savings are hypothetical. They are not actual Alphabet results or internal plans.

## Files and reproducibility

- [Original cost data](costs.csv)
- [Calculated ratios](metrics.csv)
- [Profit bridge data](profit_bridge.csv)
- [Detailed calculations](METHODS.md)
- [Python program](analysis.py)
- [Unit tests](test_analysis.py) and [local results](test-results.txt)

Run these commands from this folder using Python 3.10 or later. No third-party packages are required.

```sh
python analysis.py
python -m unittest -v
```

## What to take away

A business can grow without becoming more profitable. Comparing revenue and expenses together gives a better picture than looking at sales alone. Three observations cannot establish a lasting trend or explain why each individual expense increased.

Source: [Alphabet FY2022 SEC filing](https://www.sec.gov/Archives/edgar/data/1652044/000165204423000016/goog-20221231.htm), consolidated statements of income. This project is independent and does not claim affiliation with Alphabet. March 2023 is the historical cutoff, not the date the work was created.
