# June 2023 — Revenue growth, statistics and probability

Project 001, Part 6. Historical information cutoff: 30 June 2023. Developed and published in December 2026 with AI assistance.

## Research question

How can a business recognize weaker revenue growth without relying too heavily on a small number of observations?

The project compares five reported year-on-year quarterly revenue growth rates, from Q1 2022 through Q1 2023. These were the latest available comparisons within the information cutoff. It then explores a simple risk-monitoring decision using probability.

| Quarter | Revenue ($bn) | Year-on-year growth |
|---|---:|---:|
| Q1 2022 | 68.011 | 22.95% |
| Q2 2022 | 69.685 | 12.61% |
| Q3 2022 | 69.092 | 6.10% |
| Q4 2022 | 76.048 | 0.96% |
| Q1 2023 | 69.787 | 2.61% |

![Year-on-year revenue growth](growth.svg)

The average of the five growth rates is 9.05%, but the last two observations are below an illustrative 5% target. Sample standard deviation is 8.97 percentage points. Two misses in five observations do not establish a 40% future probability.

## Practical solution

The [business case](BUSINESS_CASE.md) proposes a review trigger after two consecutive misses, scenario budgeting, and measurable performance checks. It also explains how to validate the rule with a longer dataset.

The [methods](METHODS.md) describe descriptive statistics, a Wilson interval and a binomial scenario model. The nominal interval under independent Bernoulli assumptions is 11.76%–76.93%, showing the uncertainty of such a small sample. Since these quarters are chronological and may be dependent, this is a teaching illustration, not a reliable confidence statement about future company performance.

## Reproduce

Run from this folder with Python 3.10 or later:

```sh
python analysis.py
python -m unittest -v
```

- [Reported figures](revenue.csv) and [official sources](SOURCES.md)
- [Calculated growth](growth.csv) and [hypothetical scenarios](scenarios.csv)
- [Python program](analysis.py)
- [Tests](test_analysis.py) and [local test results](test-results.txt)

## Limitations

Five observations cannot support reliable forecasting or causal inference. The target, future scenario probabilities and proposed decision rule are illustrative. This is independent academic-style learning, not an Alphabet internal project or investment recommendation.
