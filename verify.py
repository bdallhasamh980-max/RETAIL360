"""Recalculate the dashboard and revenue bridge from Contoso source CSVs."""
from pathlib import Path
import sys
import pandas as pd

root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("02_Working_Data")
sales = pd.read_csv(root / "sales.csv", usecols=[
    "OrderDate", "OrderKey", "CustomerKey", "Quantity", "NetPrice", "UnitCost", "CurrencyCode"])
sales = sales.loc[sales.OrderDate.between("2021-01-01", "2024-12-31")].copy()
rates = pd.read_csv(root / "currencyexchange.csv")
usd = rates.loc[rates.ToCurrency.eq("USD"), ["Date", "FromCurrency", "Exchange"]]
df = sales.merge(usd, left_on=["OrderDate","CurrencyCode"], right_on=["Date","FromCurrency"],
                 how="left", validate="many_to_one")
assert df.Exchange.notna().all()
df["Revenue"] = df.Quantity * df.NetPrice * df.Exchange
df["GrossProfit"] = df.Quantity * (df.NetPrice - df.UnitCost) * df.Exchange
annual = df.groupby(df.OrderDate.str[:4]).agg(
    Lines=("OrderKey","size"), Orders=("OrderKey","nunique"),
    Customers=("CustomerKey","nunique"), Revenue=("Revenue","sum"), GrossProfit=("GrossProfit","sum"))
annual["RevenuePerOrder"] = annual.Revenue / annual.Orders
print(annual.to_string())
a, b = annual.loc["2023"], annual.loc["2024"]
volume = (b.Orders - a.Orders) * a.RevenuePerOrder
value = b.Orders * (b.RevenuePerOrder - a.RevenuePerOrder)
assert abs(volume + value - (b.Revenue - a.Revenue)) < .01
print("Order count effect, order value effect", volume, value)
freq = df.groupby("CustomerKey").OrderKey.nunique()
print(len(df),df.Revenue.sum(),df.GrossProfit.sum(),df.OrderKey.nunique(),len(freq),freq.gt(1).mean())
assert round(df.Revenue.sum(),2) == 1197104888.52
assert round(df.GrossProfit.sum(),2) == 669130037.48
assert df.OrderKey.nunique() == 534236 and len(freq) == 78257
segments = pd.read_csv("RFM_Segment_Summary.csv")
assert abs(segments.Total_Revenue.sum() - df.Revenue.sum()) < .01
assert segments.Customers.sum() == len(freq)
annual.to_csv("Annual_Performance.csv", index_label="Year", float_format="%.2f")
