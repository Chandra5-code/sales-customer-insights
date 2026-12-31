# Power BI build guide (Power BI Desktop, Windows)

## 1. Load and model
1. View > Themes > Browse for themes > `theme.json`.
2. Get data > Text/CSV: `orders_clean`, `customer_rfm` (rename RFM), `people_clean` (rename People), from `data/processed`; rename orders_clean to Orders.
3. In Power Query set order_date/ship_date to Date, postal_code to Text, sales/profit/discount to Decimal. Close & Apply.
4. Modeling > New table: paste the Date formula. Mark it as a date table. Sort `Month` by `Month No`.
5. Relationships (one to many, single direction): Date[Date]>Orders[order_date], RFM[customer_id]>Orders[customer_id], People[region]>Orders[region].
6. Create the measures in `dax_measures.md`. Format money as currency, percentages as %.

Returns are already flagged in `Orders[is_returned]`, so no returns relationship is needed.

## 2. Pages (add Year, Region and Category slicers to each; sync with View > Sync slicers)
**Executive Overview:** cards Total Sales, Total Profit, Total Orders, Average Order Value; line chart Date Year/Month x Total Sales; bar category x Total Sales; bar People[region] x Total Profit; scatter Total Sales vs Total Profit with sub_category as Values.

**Customer Insights:** cards Unique Customers, Repeat Customer %; bar RFM[segment_rfm] x Unique Customers and x Total Sales; table customer_name, Total Sales, Total Profit, Customer Sales Share %, filtered Top 10 by Total Sales; line Year/Month x Unique Customers.
RFM segments describe the whole period and do not recalculate with the Year slicer.

**Product Performance:** matrix category > sub_category with Total Sales, Total Profit, Profit Margin %; Top 10 product_name by Total Sales; Bottom 10 by Total Profit; clustered bar sub_category x Sales and Profit; column discount_band x Total Profit.

**Regional and Returns:** bar region x Total Sales and Profit Margin %; filled map state_province x Total Sales; cards Returned Orders, Return Rate %; bar region x Return Rate %; donut or bar ship_mode x Total Orders.

## 3. Drill-through
Add a page "Sub-category Detail", drag Orders[sub_category] to Drill-through, add a product table. Right-click a bar to use it.

## 4. Check and save
Compare cards with `reports/kpi_reference.md`, save as `Sales_Customer_Insights.pbix` in this folder, and put screenshots in `reports/dashboard_screenshots/`.
