# Tableau build guide (Tableau Public or Desktop)
Not yet tested in Tableau. Design choice: a left filter column and highlight actions, unlike the Power BI top-slicer layout.

## Data
Connect to `data/processed/orders_clean.csv`, then add `customer_rfm.csv` as a relationship on Customer ID (rename its sales and profit fields to RFM Sales / RFM Profit). Set State/Province and Postal Code geographic roles.

## Calculated fields
```
Profit Margin     SUM([profit]) / SUM([sales])
Order Count       COUNTD([order_id])
Avg Order Value   SUM([sales]) / [Order Count]
Return Rate       COUNTD(IF [is_returned] = 1 THEN [order_id] END) / [Order Count]
Orders per Cust   {FIXED [customer_id] : COUNTD([order_id])}
Customer Type     IF [Orders per Cust] > 1 THEN "Repeat" ELSE "One-time" END
Selected Metric   CASE [Metric] WHEN "Sales" THEN SUM([sales]) WHEN "Profit" THEN SUM([profit]) ELSE [Order Count] END
Profit Status     IF SUM([profit]) < 0 THEN "Loss" ELSE "Profit" END
```
Parameter `Metric` (String list): Sales, Profit, Orders. Show the parameter control.

## Worksheets and dashboards
| Dashboard | Worksheets (columns / rows) |
|---|---|
| Executive | KPI text tiles; MONTH(order_date) continuous / Selected Metric; category / Sales coloured by Profit Status |
| Customer | segment_rfm / COUNTD(customer_id); top 10 customer_name / Sales; Customer Type / Sales |
| Product | sub_category / Profit sorted; discount_band / Profit; scatter Sales vs Profit by product_name |
| Regional | filled map coloured by Profit; region / Return Rate; ship_mode / Order Count and AVG(days_to_ship) |

## Interactivity
- Filters: order_date (range), region, category; Apply to all using this data source.
- Dashboard > Actions: Filter action from map to the other sheets; Highlight action on category.
- Tooltips: Sales, Profit, Profit Margin, Order Count.

Colours: navy #1F3A5F, teal #2A9D8F, loss #B5533C, white background.
Save as `Sales_Customer_Insights.twbx` (File > Export Packaged Workbook, or Save As) in this folder and check totals against `reports/kpi_reference.md`.
