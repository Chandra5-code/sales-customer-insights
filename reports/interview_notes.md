# Interview notes
- **One-line summary:** I analysed sample retail data to find where profit is lost and which customers matter, using Python and SQL, with dashboards in Power BI and Tableau (claim the dashboards only after you build them).
- **Why COUNT(DISTINCT order_id)?** One order has many lines; counting rows overstates orders.
- **Margin:** total profit / total sales, never the average of line margins.
- **RFM:** how recently, how often, how much; each scored 1-5 by percentile rank so ties score equally.
- **LEFT vs INNER JOIN:** LEFT keeps all orders when adding managers; INNER keeps only returned orders.
- **Window functions:** LAG for growth, SUM OVER for running totals, DENSE_RANK for regional ranking.
- **Spearman, not Pearson:** profit has extreme values and the relationship need not be linear.
- **Honest limit:** repeat rate is very high because this is sample data over four years.
