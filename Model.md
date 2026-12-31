# RETAIL360 | Model and measurement notes

[Project overview](README.md) · [Download the report](https://github.com/bdallhasamh980-max/RETAIL360/releases/download/v1.0.0/RETAIL360_Final.pbix)

## What counts as a new customer?

The 2021–2024 sales model contains **78,257** distinct customers. Of these, **69,936** also bought before 2021 in the supplied transaction history. The remaining **8,321** first appeared during the reporting window. This matches the sum of the quarter-zero cohort sizes in [the retention export](Cohort_Retention.csv).

The New Customers measure finds the first purchase visible in the model after clearing date filters. Product and store filters can still narrow that history. Use it for first activity **within the modeled scope**. For acquisition analysis, use the notebook cohorts based on the full available history. A customer's first recorded purchase may still be later than their first actual purchase.

## Filter paths

The model has 12 tables and 10 active, single-direction relationships. The diagram shows filters flowing from the one side to the many side.

```mermaid
flowchart LR
    customer --> sales
    product --> sales
    store --> sales
    date --> sales
    customer --> orders
    store --> orders
    date --> orders
    orders --> orderrows
    product --> orderrows
    RFM_Segment_Summary --> RFM_Customers
```

The sales table carries the exchange rate used in revenue calculations. The currencyexchange, Cohort_Retention and Market_Basket_Analysis tables have no active relationships. The RFM pair is separate from sales. Sales slicers should therefore be interpreted separately from the fixed historical snapshots.

## Independent checks

I read seven columns from the embedded sales table and recalculated the following metrics in Python across all 1,283,277 sales lines. The revenue and profit figures match the saved Excel results to the cent. [verify.py](verify.py) reproduces the source CSV reconciliation.

| Measure | Full period |
| --- | ---: |
| Revenue | $1,197,104,888.52 |
| Gross profit | $669,130,037.48 |
| Gross margin | 55.90% |
| Distinct orders | 534,236 |
| Average order value | $2,240.78 |
| Distinct customers | 78,257 |
| Customers with more than one order as a share of all customers | 90.86% |

Repeat purchase counts customers who placed multiple orders within the selected period. Next-quarter retention asks whether someone returned in the quarter immediately following their first observed purchase. The two rates have different denominators.

## DAX from the report

These expressions retain their original names for lookup in Power BI Desktop. The year-over-year calculation requires a single year in context. The category share denominator clears the category name filter while retaining other filters.

### Total Orders

```dax
Total Orders =
DISTINCTCOUNT(sales[OrderKey])
```

### Total Quantity

```dax
Total Quantity =
SUM(sales[Quantity])
```

### Total Customers

```dax
Total Customers =
DISTINCTCOUNT(sales[CustomerKey])
```

### Total Sales USD Test

```dax
Total Sales USD Test =
SUMX(sales,sales[Quantity]*sales[NetPrice]*sales[Exchange])
```

### Total Cost USD Test

```dax
Total Cost USD Test =
SUMX(sales,sales[Quantity]*sales[UnitCost]*sales[Exchange])
```

### Total Profit USD Test

```dax
Total Profit USD Test =
[Total Sales USD Test] - [Total Cost USD Test]
```

### Profit Margin %

```dax
Profit Margin % =
DIVIDE(
    [Total Profit USD Test],
    [Total Sales USD Test],
    0
)
```

### Average Order Value

```dax
Average Order Value =
DIVIDE(
    [Total Sales USD Test],
    [Total Orders],
    0
)
```

### Last Order Date

```dax
Last Order Date =
MAX(sales[OrderDate])
```

### Sales YoY Growth %

```dax
Sales YoY Growth % =
VAR PreviousSales =
    CALCULATE(
        [Total Sales USD Test],
        SAMEPERIODLASTYEAR('date'[Date])
    )
RETURN
    IF(
        HASONEVALUE('date'[Year]),
        DIVIDE(
            [Total Sales USD Test] - PreviousSales,
            PreviousSales
        ),
        BLANK()
    )
```

### Category Sales Share %

```dax
Category Sales Share % =
DIVIDE(
    [Total Sales USD Test],
    CALCULATE(
        [Total Sales USD Test],
        ALL('product'[CategoryName])
    )
)
```

### Revenue per Customer

```dax
Revenue per Customer =
DIVIDE([Total Sales USD Test], [Total Customers], 0)
```

### Orders per Customer

```dax
Orders per Customer =
DIVIDE([Total Orders], [Total Customers], 0)
```

### Profit per Customer

```dax
Profit per Customer =
DIVIDE([Total Profit USD Test], [Total Customers], 0)
```

### Repeat Customers

```dax
Repeat Customers =
COUNTROWS(
    FILTER(
        VALUES(sales[CustomerKey]),
        CALCULATE([Total Orders]) > 1
    )
)
```

### Repeat Purchase Rate

```dax
Repeat Purchase Rate =
DIVIDE([Repeat Customers], [Total Customers], 0)
```

### New Customers

```dax
New Customers =
VAR CurrentYear = VALUE(MAX('date'[Year]))
RETURN
IF(
    HASONEVALUE('date'[Year]),
    COUNTROWS(
        FILTER(
            VALUES(sales[CustomerKey]),
            YEAR(CALCULATE(MIN(sales[OrderDate]), ALL('date'))) = CurrentYear
        )
    ) + 0,
    BLANK()
)
```

### Returning Customers

```dax
Returning Customers =
IF(
    HASONEVALUE('date'[Year]),
    [Total Customers] - [New Customers],
    BLANK()
)
```

### Customer Retention Rate

```dax
Customer Retention Rate =
VAR CurrentYear = VALUE(MAX('date'[Year]))
VAR CurrentCustomers =
    VALUES(sales[CustomerKey])
VAR PreviousCustomers =
    CALCULATETABLE(
        VALUES(sales[CustomerKey]),
        FILTER(
            ALL('date'),
            VALUE('date'[Year]) = CurrentYear - 1
        )
    )
VAR RetainedCustomers =
    COUNTROWS(
        INTERSECT(CurrentCustomers, PreviousCustomers)
    ) + 0
RETURN
IF(
    HASONEVALUE('date'[Year]),
    DIVIDE(
        RetainedCustomers,
        COUNTROWS(PreviousCustomers)
    ),
    BLANK()
)
```

