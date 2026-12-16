# Alphabet financial data intelligence (2018–2023)

Revenue growth tells only part of a company's story. This project looks at how Alphabet's revenue, profitability and cash generation changed over six financial years. It uses figures from two annual reports and a small Python program to make the calculations repeatable.

This is an independent learning project for a business and quantitative computing portfolio. The historical data end in 2023; development took place in December 2026. The 2023 annual report was filed in 2024, so this is a retrospective study, not a prediction made in 2023.

## What the data show

- Revenue grew from $136.819 billion in 2018 to $307.394 billion in 2023, a compound annual growth rate of 17.57% over five intervals.
- Operating margin rose from 20.12% to 27.42%. It peaked at 30.55% in 2021 within this sample.
- Revenue increased in 2022, but net income fell from $76.033 billion to $59.972 billion. Higher sales do not automatically mean higher profits.
- Free cash flow, defined here as operating cash flow less cash purchases of property and equipment, reached $69.495 billion in 2023.

## Run the analysis

Use Python 3.10 or later from the repository root:

```sh
python -m pip install -r requirements.txt
python analysis.py
python -m unittest discover -s tests -v
```

The script reads the financial data and generates a metrics CSV and three PNG charts in the outputs folder.

## Scope and authorship

Six annual observations are enough for a descriptive exercise, not for a credible machine-learning forecast or a causal study. The project does not claim an affiliation with Alphabet or any university. This initial version was prepared with AI assistance. The portfolio owner should reproduce the analysis, verify the inputs and explain the methods before presenting it as evidence of personal skills.
