# Historical sources and model inputs

Information cutoff: 31 May 2023.

- [Alphabet Q1 2023 earnings release, 25 April 2023](https://www.sec.gov/Archives/edgar/data/1652044/000165204423000041/googexhibit991q12023.htm): consolidated balance sheets, consolidated cash flows, free cash flow reconciliation, and repurchase authorization announcement.
- [Alphabet Q1 2023 Form 10-Q, filed 26 April 2023](https://www.sec.gov/Archives/edgar/data/1652044/000165204423000045/goog-20230331.htm): financial statements and stockholders' equity note.

Historical.csv uses Q1 2023 figures in USD millions. Operating cash flow, capital expenditure and repurchase cash outflows are quarter flows; cash and marketable securities are a March 31 balance. Capex and repurchases are stored as positive outflows. Free cash flow is operating cash flow less cash capex.

Candidates.csv contains fictional costs and base/stress NPVs in USD millions. They are not extracted from either filing. The $2500 million budget and $500 million reserve are also fictional. Results.csv is calculated by the Python program. The chart compares modeled NPV, not historical returns.
