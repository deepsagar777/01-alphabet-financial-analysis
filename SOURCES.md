# Sources and data dictionary

The input is a transcription of consolidated figures, not stock-market prices or estimates. All monetary amounts use nominal USD millions.

| Fiscal years | Original filing | Location |
|---|---|---|
| 2018–2020 | [Alphabet 2020 Form 10-K](https://www.sec.gov/Archives/edgar/data/1652044/000165204421000010/goog-20201231.htm) | Part II, Item 8: consolidated statements of income and cash flows |
| 2021–2023 | [Alphabet 2023 Form 10-K](https://www.sec.gov/Archives/edgar/data/1652044/000165204424000022/goog-20231231.htm) | Part II, Item 8: consolidated statements of income and cash flows |

`year` is the fiscal year ending December 31. `source_year` is the fiscal year of the filing from which the figures were transcribed, not its publication year. The two filings were published in 2021 and 2024, respectively.

| Column | Meaning |
|---|---|
| revenue | Consolidated revenues |
| operating_income | Income from operations |
| net_income | Net income |
| operating_cash_flow | Net cash provided by operating activities |
| capex | Cash purchases of property and equipment, expressed as a positive outflow |

No segment-level figures are mixed with consolidated numbers. Free cash flow and margins are calculated, not separately transcribed. The sources should be consulted for accounting policies and any subsequent restatements.
