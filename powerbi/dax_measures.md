# DAX measures
Table names: `Orders` (orders_clean.csv), `RFM` (customer_rfm.csv), `People`, `Date`.
These have not been run in Power BI Desktop. Check results against `reports/kpi_reference.md`.

```DAX
Date = ADDCOLUMNS(
    CALENDAR(DATE(YEAR(MIN(Orders[order_date])),1,1), DATE(YEAR(MAX(Orders[order_date])),12,31)),
    "Year", YEAR([Date]), "Month No", MONTH([Date]), "Month", FORMAT([Date],"MMM"))

Total Sales = SUM(Orders[sales])
Total Profit = SUM(Orders[profit])
Profit Margin % = DIVIDE([Total Profit], [Total Sales])
Total Orders = DISTINCTCOUNT(Orders[order_id])
Average Order Value = DIVIDE([Total Sales], [Total Orders])
Unique Customers = DISTINCTCOUNT(Orders[customer_id])
Repeat Customers = COUNTROWS(FILTER(VALUES(Orders[customer_id]), CALCULATE([Total Orders]) > 1))
Repeat Customer % = DIVIDE([Repeat Customers], [Unique Customers])
Customer Sales Share % = DIVIDE([Total Sales], CALCULATE([Total Sales], ALLSELECTED(Orders[customer_id], Orders[customer_name])))
Returned Orders = CALCULATE([Total Orders], Orders[is_returned] = 1)
Return Rate % = DIVIDE([Returned Orders], [Total Orders])
Returned Sales = CALCULATE([Total Sales], Orders[is_returned] = 1)
Sales PY = CALCULATE([Total Sales], SAMEPERIODLASTYEAR('Date'[Date]))
YoY Sales % = DIVIDE([Total Sales] - [Sales PY], [Sales PY])
Average Discount = AVERAGE(Orders[discount])
```
