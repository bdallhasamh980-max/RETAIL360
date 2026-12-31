# RETAIL360 | Why did retail revenue fall in 2024?

**Abdallah Osama Mohamed** · NTI Data Analysis project · Contoso retail data · 2021–2024  
Power BI · DAX · Excel Power Pivot · Power Query · Python

Revenue fell **27.8%** in 2024. Customers placed **32,542 fewer orders**, and the average order was **$303 smaller**. I used the transaction data to separate those two effects, then checked which customer groups might be worth investigating first.

[Download Power BI](https://github.com/bdallhasamh980-max/RETAIL360/releases/download/v1.0.0/RETAIL360_Final.pbix) · [Download Excel](https://github.com/bdallhasamh980-max/RETAIL360/releases/download/v1.0.0/RETAIL360_Master.xlsm) · [Presentation](RETAIL360_Cinematic_Edition.pptx) · [Python analysis](RETAIL360_Advanced_Analytics.ipynb)

[![Power BI executive dashboard for Contoso retail sales, 2021–2024](Dashboard-preview.svg)](Dashboard-preview.svg)

## Where the $123.19 million went

| Metric | 2023 | 2024 | Change |
| --- | ---: | ---: | ---: |
| Revenue | $443.82M | $320.63M | −27.8% |
| Orders | 196,237 | 163,695 | −16.6% |
| Revenue per order | $2,261.65 | $1,958.71 | −13.4% |
| Active customers | 65,562 | 61,659 | −6.0% |
| Orders per active customer | 2.99 | 2.65 | −11.3% |

**Fewer orders accounted for $73.60M of the decline.** I held 2023 revenue per order constant and changed the order count to its 2024 level. Applying the lower average order value to the 2024 order count accounted for the remaining **$49.59M**. The two effects reconcile to the full decline. Reversing the calculation order would change the split.

[Annual figures](Annual_Performance.csv) · [Calculation and validation code](verify.py)

## What I would test next

| Evidence | Proposed decision | How to judge it |
| --- | --- | --- |
| [Customer segments](RFM_Segment_Summary.csv) show 16,771 at-risk customers generated 29.1% of historical revenue. | Randomly offer a subset of this group a win-back campaign. | Compare incremental gross profit per customer with an untreated group after 90 days. |
| [Next-quarter retention](Cohort_Retention.csv) fell from 21.3% for the 2023 Q2 cohort to 6.3% for 2024 Q3. | Test a reminder after the first purchase. Compare acquisition channels and seasonality before attributing the decline to onboarding. | Measure second purchases in the next quarter. Exclude 2024 Q4 because follow-up is unavailable. |
| The [highest-lift pair](Market_Basket_Analysis.csv) appeared together 25 times in 534,236 orders, despite 2.27× lift. | Test a small cross-sell placement before offering a broad discount. | Track incremental margin and the share of eligible orders containing both items. |

These are proposed experiments. The historical data cannot establish what caused customers to change their behavior.

## How I checked the numbers

[Power BI model, DAX measures and validation results](Model.md)

I matched each sales line to one daily USD exchange rate by order date and currency. I counted distinct order IDs to avoid counting multi-item orders more than once.

| Full period | Recalculated from source CSVs | Excel workbook |
| --- | ---: | ---: |
| Revenue | $1,197,104,888.52 | $1,197,104,888.52 |
| Gross profit | $669,130,037.48 | $669,130,037.48 |
| Orders | 534,236 | 534,236 |
| Customers | 78,257 | 78,257 |

The 1,283,277 sales lines cover January 2021 through December 2024. Customers can appear in multiple years. The dashboard filters apply to sales, while customer segments and retention use fixed historical snapshots.

## Reproduce the work

1. Download the [report and workbook](https://github.com/bdallhasamh980-max/RETAIL360/releases). Open the PBIX in Power BI Desktop and the macro-enabled XLSM in Excel. Refreshing requires local source paths.
2. Place the original Contoso sales.csv and currencyexchange.csv in 02_Working_Data/ under the repository root. Run the commands below with Python 3. The script checks the headline figures and writes Annual_Performance.csv.
3. For the full [notebook](RETAIL360_Advanced_Analytics.ipynb), also supply customer.csv and product.csv in the same directory. Run the notebook from the repository root. It writes results to Outputs/.

~~~sh
python -m pip install pandas
python verify.py
~~~

The repository includes aggregate results for review without the training files. The raw CSVs and individual customer export are excluded. This educational analysis uses the Contoso dataset.
