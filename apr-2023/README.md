# April 2023 — Cash flow and capital investment

Project 001, Part 4. Historical information cutoff: 30 April 2023. Prepared and published in December 2026 as an AI-assisted learning project.

## The question

Can a company have more free cash flow while generating less cash from its operations? Alphabet's first-quarter results give a useful example. This study also asks how a finance team could test new investment plans before committing cash.

## Source data

The [Q1 2023 earnings release (25 April 2023)](https://www.sec.gov/Archives/edgar/data/1652044/000165204423000041/googexhibit991q12023.htm) and [Q1 2023 Form 10-Q](https://www.sec.gov/Archives/edgar/data/1652044/000165204423000045/goog-20230331.htm) supply the historical figures. See the consolidated cash flow statements. The quarterly figures are unaudited; cash capital expenditure is recorded as a positive outflow in the CSV.

## What changed?

| Measure ($bn) | Q1 2022 | Q1 2023 | Change |
|---|---:|---:|---:|
| Operating cash flow | 25.106 | 23.509 | -6.36% |
| Capital expenditure | 9.786 | 6.289 | -35.73% |
| Free cash flow | 15.320 | 17.220 | +12.40% |

Free cash flow equals operating cash flow minus capital spending. In Q1 2023 it was 23.509 - 6.289 = $17.220 billion, matching the company's published reconciliation.

![Cash flow comparison](cash-flow.svg)

Operating cash flow fell by $1.597 billion, but capital spending fell by $3.497 billion. The net effect was a $1.900 billion increase in free cash flow. This is an accounting explanation, not evidence that the underlying business became more efficient.

## Business solution

The [practical case study](BUSINESS_CASE.md) uses a simple investment budget and stress test to explore how much discretionary capital spending could be supported if operating cash flow falls. Under a hypothetical $15 billion quarterly free cash flow floor, a 5% decline and $1 billion in extra spending leave only $44.55 million of headroom.

The floor and stress assumptions are illustrative, not Alphabet policies.

## Reproduce the work

- [Original figures](cash_flow.csv)
- [Python calculations](analysis.py)
- [Scenario results](scenarios.csv)
- [Seven automated tests](test_analysis.py)
- [Local test record](test-results.txt)

Run from this directory using Python 3.10 or later (standard library only):

```sh
python analysis.py
python -m unittest -v
```

## Limits

Two comparable quarterly observations cannot establish a trend or predict future cash flows. Free cash flow is a non-GAAP measure, not the same as cash on hand, profitability or total liquidity. A reduction in capital expenditure can be temporary and may affect future capacity. This is an independent learning exercise, not an investment recommendation.
