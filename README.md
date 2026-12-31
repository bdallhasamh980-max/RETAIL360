# RETAIL360 | Contoso retail analytics

**NTI Data Analysis team project · 2021–2024 · USD**

Revenue fell from $443.82M in 2023 to $320.63M in 2024. We investigated the 27.8% decline using sales trends, customer segments, retention and product combinations. These comparisons identify areas to investigate without establishing a cause.

[Presentation](RETAIL360_Cinematic_Edition.pptx) · [Python notebook](RETAIL360_Advanced_Analytics.ipynb) · [Power BI and Excel downloads](https://github.com/bdallhasamh980-max/RETAIL360/releases)

![Executive Power BI dashboard](Dashboard.png)

## Findings

- [RFM segments](RFM_Segment_Summary.csv) — Champions and At Risk customers together generated about 77.5% of revenue. Test separate retention offers and measure incremental revenue against a control group.
- [Quarterly cohorts](Cohort_Retention.csv) — Compare groups at the same number of quarters since their first observed purchase. Newer groups have less follow-up time.
- [Market baskets](Market_Basket_Analysis.csv) — The highest lift was 2.27, based on just 25 joint purchases. Pilot the bundle before expanding it.

## Review and reproduce

The report covers 1.28 million sales rows, 534,236 distinct orders and 78,257 customers. The slides explain the data model and recommendations. The notebook includes saved outputs.

To rerun the notebook, open it from the repository root in Jupyter, install dependencies in the first cell and place the original Contoso files sales.csv, customer.csv, product.csv and currencyexchange.csv in 02_Working_Data/. Create Outputs/ for local exports. Raw CSVs and individual RFM records are excluded from the repository. For refresh in Excel or Power BI, repoint the original queries to your local data folder. The Excel workbook is macro-enabled.

## Team

| Contributor | Responsibility |
| --- | --- |
| Abdallah Osama Mohamed | Power BI dashboard and recommendations |
| Ahmed Abdelnasser | Data modeling and DAX |
| Nader Mahmoud | Sales and business performance |
| Ali Nader | Excel and Power Pivot |
| Mohamed Nayeb | Python and advanced analytics |
| Heba | Data cleaning and Power Query |

