# Financial performance and cash generation

**Study period:** FY2018–FY2023  
**Initial development:** December 2026  
**Type:** Independent, AI-assisted learning project

## Research question

Did Alphabet's revenue growth translate into higher operating profitability and cash generation between 2018 and 2023?

## Method

The dataset contains six annual observations, extracted from Alphabet's 2020 and 2023 Form 10-K filings. The analysis uses consolidated revenue, operating income, net income, operating cash flow and cash capital expenditure. The source year is retained in each row so a reader can trace a figure to its filing.

Year-on-year revenue growth is `(current revenue / previous revenue - 1) × 100`. No growth rate is calculated for 2018 because 2017 is outside the dataset. Operating and net margins divide the corresponding income measure by revenue. Free cash flow (FCF) is operating cash flow minus purchases of property and equipment; FCF margin divides this measure by revenue. Capex intensity is cash capital expenditure divided by revenue. The compound annual growth rate uses five intervals: `(307394 / 136819)^(1/5) - 1`.

## Findings

| Fiscal year | Revenue ($bn) | Revenue growth | Operating margin | FCF ($bn) |
|---|---:|---:|---:|---:|
| 2018 | 136.819 | — | 20.12% | 22.832 |
| 2019 | 161.857 | 18.30% | 21.15% | 30.972 |
| 2020 | 182.527 | 12.77% | 22.59% | 42.843 |
| 2021 | 257.637 | 41.15% | 30.55% | 67.012 |
| 2022 | 282.836 | 9.78% | 26.46% | 60.010 |
| 2023 | 307.394 | 8.68% | 27.42% | 69.495 |

Revenue grew in each year of the sample, but its growth rate varied substantially. The 2021 increase of 41.15% was followed by much slower growth in 2022 and 2023. Profitability also changed: operating margin reached 30.55% in 2021 before declining to 26.46% in 2022. A revenue chart on its own would miss that change.

![Margins](outputs/margins.svg)

Cash flow tells a related but distinct story. Operating cash flow reached $101.746 billion in 2023. After $32.251 billion of cash capital spending, the calculated FCF was $69.495 billion. The 2023 operating margin recovered from 2022 but remained below its 2021 level.

![Cash flow](outputs/cash_flow.svg)

## Limitations and next experiment

The figures are nominal and not adjusted for inflation or currency movements. FCF is a simplified non-GAAP measure, not a complete valuation or a measure of distributable cash. Accounting estimates and business conditions can affect comparability. The 2023 filing describes changes to depreciation estimates, which a more detailed profitability study should examine. These figures alone cannot establish that AI, management strategy or another specific factor caused the changes.

A sensible next experiment is to collect quarterly revenue and operating income, then compare simple forecasting baselines using a chronological holdout. That work is outside this version. No forecast accuracy, model performance or investment recommendation is claimed here.

## Learning links

This exercise connects corporate finance, accounting, data skills for business, problem solving and descriptive statistics. The code introduces data validation, functions, automated tests and reproducible outputs. It is a foundation project, not advanced AI research or proof of completion of an academic course.

See [SOURCES.md](SOURCES.md) for the original filings.
