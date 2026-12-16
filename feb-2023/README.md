# February 2023 — Alphabet business segment review

**Project 001, Part 2**  
**Historical information cutoff:** 28 February 2023  
**Prepared and published:** December 2026 (retrospective, AI-assisted learning exercise)

## Question

How much did Google Cloud contribute to Alphabet's growth by the end of 2022, and was it profitable at the time?

## Data and method

The 2022 Form 10-K, filed on 3 February 2023, provides three years of segment figures. All amounts in the CSV are USD millions. This analysis deliberately excludes FY2023 results and later changes to segment reporting. Revenue share is segment revenue divided by consolidated revenue. Operating margin is operating income divided by the relevant revenue. Year-on-year growth compares consecutive years.

## Results

| Year | Cloud revenue share | Cloud revenue growth | Cloud operating margin | Alphabet operating margin |
|---|---:|---:|---:|---:|
| 2020 | 7.15% | — | -42.94% | 22.59% |
| 2021 | 7.45% | 47.07% | -16.14% | 30.55% |
| 2022 | 9.29% | 36.83% | -11.29% | 26.46% |

Cloud revenue grew from $13.059 billion in 2020 to $26.280 billion in 2022. In 2022 it grew by 36.83%, compared with 9.78% for Alphabet as a whole. Cloud accounted for 28.07% of the net increase in consolidated revenue in 2022.

The Cloud business was still making an operating loss. Its loss narrowed from $3.099 billion in 2021 to $2.968 billion in 2022. The negative operating margin improved, but growth alone did not establish profitability. Google Services remained the principal source of operating income.

## Visual results

![Google Cloud revenue](charts/cloud-revenue.svg)

![Google Cloud operating margin](charts/cloud-margin.svg)

## Financial calculations and supporting files

- [Detailed methodology and worked calculations](METHODS.md)
- [Original segment figures](segments.csv)
- [Derived metrics](metrics.csv)
- [Python implementation](analysis.py)
- [Automated test suite](test_analysis.py)

These files form one reproducible exercise. Run `python analysis.py` and `python -m unittest -v` from this directory. The checked-in SVG charts are static visual summaries of the same input and calculated margins.

## What the figures cannot tell us

The segment reporting basis is the one published in February 2023. Later reallocations may change comparisons. Three annual observations do not support reliable forecasting, and the figures cannot isolate the contribution of AI. This is a descriptive study, not investment advice.

## Reproduce the calculations

From this folder, run `python analysis.py`. The script checks that segment revenues and operating results reconcile to the consolidated totals before computing ratios.

## Original source

- [Alphabet FY2022 Form 10-K](https://www.sec.gov/Archives/edgar/data/1652044/000165204423000016/goog-20221231.htm), Note 15 (Segment Information).
- [FY2022 earnings release, 2 February 2023](https://www.sec.gov/Archives/edgar/data/1652044/000165204423000013/googexhibit991q42022.htm).

The historical label refers to the available information, not the date on which this work was written.
