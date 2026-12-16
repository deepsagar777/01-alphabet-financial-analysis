# May 2023 — Capital allocation under uncertainty

Project 001, Part 5. Historical information cutoff: 31 May 2023. Prepared and published in December 2026 with AI assistance.

## The problem

A company has several promising projects and a limited investment budget. Which projects should it fund if future returns are uncertain? This exercise uses Alphabet's Q1 2023 financial position as background and a small, fictional set of investment opportunities to study the decision.

## Historical background

Alphabet's April 25 earnings release reported $23.509 billion in operating cash flow, $6.289 billion in capital spending, and $14.557 billion in cash outflows for stock repurchases. Cash, cash equivalents and marketable securities totaled $115.102 billion at March 31.

Free cash flow was $17.220 billion. Subtracting the repurchase cash outflow leaves $2.663 billion, an arithmetic subtotal, not available cash or a complete cash reconciliation. Other investing and financing cash flows, commitments and liquidity requirements still matter. In April the board authorized up to $70 billion in additional repurchases; an authorization is not a spending commitment for one quarter.

The study chooses a fictional $2.5 billion project budget and keeps $500 million in reserve. This is not an estimate of Alphabet's discretionary funds. The five project costs and net present values (NPVs) are invented assumptions, not company estimates.

## Model

Choose each project once or not at all. The sum of initial costs cannot exceed the $2 billion deployment limit. The program checks all 32 subsets of five projects, including the option of doing nothing. It compares two objectives: maximize total base-case NPV, or maximize the smaller of total base-case and stress-case NPV.

NPV is the value today of future net cash flows minus the initial investment. For this exercise, NPVs are supplied as assumptions rather than calculated from undisclosed company cash flows. See [METHODS.md](METHODS.md) for the math and assumptions.

## Results

All amounts are USD millions.

| Objective | Selected projects | Cost | Base NPV | Stress NPV |
|---|---|---:|---:|---:|
| Base case | B, C, E | 1700 | 790 | 50 |
| Worst-case protection | A, B, D | 2000 | 690 | 450 |

![Comparison of hypothetical project values](portfolio.svg)

The second portfolio gives up $100 million in modeled base-case NPV in exchange for $400 million more modeled stress-case NPV. That trade-off is useful if the business puts a high value on downside protection. Neither outcome is a forecast or a proven saving.

The [business case](BUSINESS_CASE.md) explains how to turn the decision into a measurable trial. The [results table](results.csv) also tests different deployment limits.

## Reproduce the work

Use Python 3.10 or newer. No external libraries are required.

```sh
python optimize.py
python -m unittest -v
```

- [Historical data](historical.csv)
- [Fictional project assumptions](candidates.csv)
- [Optimization code](optimize.py)
- [Tests](test_optimize.py) and [local execution record](test-results.txt)
- [Source and data definitions](SOURCES.md)

## Limits

Five independent projects and two scenarios make the model easy to understand. Real projects can share resources, have dependencies, change costs or create correlated risks. The scenario NPVs are not estimated from historical observations, and no probabilities are assigned. This is a mathematical learning exercise, not an actual Alphabet capital plan or investment recommendation.
