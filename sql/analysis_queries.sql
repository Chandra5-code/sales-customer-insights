-- Q1. Headline sales, profit and margin
SELECT ROUND(SUM(sales),2) sales, ROUND(SUM(profit),2) profit, ROUND(100.0*SUM(profit)/SUM(sales),2) margin_pct FROM orders;

-- Q2. Order count and average order value
SELECT COUNT(DISTINCT order_id) orders, ROUND(SUM(sales)/COUNT(DISTINCT order_id),2) avg_order_value FROM orders;

-- Q3. Monthly revenue and profit
SELECT order_month, ROUND(SUM(sales),2) sales, ROUND(SUM(profit),2) profit FROM orders GROUP BY order_month ORDER BY order_month;

-- Q4. Year-over-year sales growth
WITH y AS (SELECT order_year, SUM(sales) sales FROM orders GROUP BY order_year)
SELECT order_year, ROUND(sales,2) sales, ROUND(100.0*(sales-LAG(sales) OVER (ORDER BY order_year))/LAG(sales) OVER (ORDER BY order_year),2) yoy_pct FROM y;

-- Q5. Top 10 customers by sales
SELECT customer_id, customer_name, ROUND(SUM(sales),2) sales, ROUND(SUM(profit),2) profit FROM orders GROUP BY customer_id, customer_name ORDER BY SUM(sales) DESC LIMIT 10;

-- Q6. Share of customers who order more than once
WITH c AS (SELECT customer_id, COUNT(DISTINCT order_id) n FROM orders GROUP BY customer_id)
SELECT COUNT(*) customers, SUM(CASE WHEN n>1 THEN 1 ELSE 0 END) repeat_customers, ROUND(100.0*SUM(CASE WHEN n>1 THEN 1 ELSE 0 END)/COUNT(*),2) repeat_pct FROM c;

-- Q7. RFM segment size and value
SELECT segment_rfm, COUNT(*) customers, ROUND(SUM(monetary),2) sales, ROUND(SUM(profit),2) profit FROM customer_analysis GROUP BY segment_rfm ORDER BY SUM(monetary) DESC;

-- Q8. Category performance
SELECT category, ROUND(SUM(sales),2) sales, ROUND(SUM(profit),2) profit, ROUND(100.0*SUM(profit)/SUM(sales),2) margin_pct FROM orders GROUP BY category ORDER BY SUM(sales) DESC;

-- Q9. Sub-category profitability, worst first
SELECT category, sub_category, ROUND(SUM(sales),2) sales, ROUND(SUM(profit),2) profit FROM orders GROUP BY category, sub_category ORDER BY SUM(profit);

-- Q10. Regional performance with manager (LEFT JOIN keeps all sales)
SELECT o.region, p.regional_manager, ROUND(SUM(o.sales),2) sales, ROUND(SUM(o.profit),2) profit FROM orders o LEFT JOIN people p ON p.region=o.region GROUP BY o.region, p.regional_manager ORDER BY SUM(o.sales) DESC;

-- Q11. State or province sales
SELECT country_region, state_province, ROUND(SUM(sales),2) sales, ROUND(SUM(profit),2) profit FROM orders GROUP BY country_region, state_province ORDER BY SUM(sales) DESC;

-- Q12. Loss-making states
SELECT state_province, ROUND(SUM(profit),2) profit FROM orders GROUP BY state_province HAVING SUM(profit)<0 ORDER BY SUM(profit);

-- Q13. Effect of discount level on profit
SELECT discount_band, COUNT(*) lines, ROUND(SUM(sales),2) sales, ROUND(SUM(profit),2) profit, ROUND(100.0*AVG(is_loss),2) loss_line_pct FROM orders GROUP BY discount_band ORDER BY MIN(discount);

-- Q14. Returned orders and the sales they carry (INNER JOIN)
SELECT COUNT(DISTINCT o.order_id) returned_orders, ROUND(SUM(o.sales),2) returned_sales, ROUND(SUM(o.profit),2) returned_profit FROM orders o INNER JOIN returns r ON r.order_id=o.order_id;

-- Q15. Return rate by region, at order level
SELECT region, COUNT(DISTINCT order_id) orders, ROUND(100.0*COUNT(DISTINCT CASE WHEN is_returned=1 THEN order_id END)/COUNT(DISTINCT order_id),2) return_rate_pct FROM orders GROUP BY region ORDER BY return_rate_pct DESC;

-- Q16. Return rate by category (orders containing that category)
SELECT category, ROUND(100.0*COUNT(DISTINCT CASE WHEN is_returned=1 THEN order_id END)/COUNT(DISTINCT order_id),2) return_rate_pct FROM orders GROUP BY category;

-- Q17. Sales and delivery time by shipping mode
SELECT ship_mode, COUNT(DISTINCT order_id) orders, ROUND(SUM(sales),2) sales, ROUND(AVG(days_to_ship),2) avg_days_per_line FROM orders GROUP BY ship_mode ORDER BY SUM(sales) DESC;

-- Q18. Running total of sales within each year
WITH m AS (SELECT order_year, order_month, SUM(sales) sales FROM orders GROUP BY order_year, order_month)
SELECT order_month, ROUND(sales,2) sales, ROUND(SUM(sales) OVER (PARTITION BY order_year ORDER BY order_month),2) running_sales FROM m;

-- Q19. Rank customers inside each region
WITH c AS (SELECT region, customer_name, SUM(sales) sales FROM orders GROUP BY region, customer_id, customer_name),
r AS (SELECT *, DENSE_RANK() OVER (PARTITION BY region ORDER BY sales DESC) rnk FROM c)
SELECT region, rnk, customer_name, ROUND(sales,2) sales FROM r WHERE rnk<=5 ORDER BY region, rnk;

-- Q20. Top 10 products by sales
SELECT product_id, product_name, ROUND(SUM(sales),2) sales FROM orders GROUP BY product_id, product_name ORDER BY SUM(sales) DESC LIMIT 10;

-- Q21. 10 least profitable products
SELECT product_id, product_name, ROUND(SUM(profit),2) profit, ROUND(AVG(discount),2) avg_discount FROM orders GROUP BY product_id, product_name ORDER BY SUM(profit) LIMIT 10;

-- Q22. Customer segment (business type) performance
SELECT segment, COUNT(DISTINCT customer_id) customers, ROUND(SUM(sales),2) sales, ROUND(100.0*SUM(profit)/SUM(sales),2) margin_pct FROM orders GROUP BY segment;

-- Q23. Customers with sales above the customer average (subquery)
SELECT customer_name, monetary FROM customer_analysis WHERE monetary > (SELECT AVG(monetary) FROM customer_analysis) ORDER BY monetary DESC;

-- Q24. Sales contribution of the top 20% of customers
WITH t AS (SELECT monetary, NTILE(5) OVER (ORDER BY monetary DESC) tile FROM customer_analysis)
SELECT ROUND(100.0*SUM(CASE WHEN tile=1 THEN monetary ELSE 0 END)/SUM(monetary),2) top20_share_pct FROM t;

-- Q25. Loss-making customers despite high sales
SELECT customer_name, ROUND(monetary,2) sales, ROUND(profit,2) profit FROM customer_analysis WHERE profit<0 ORDER BY monetary DESC LIMIT 10;

-- Q26. Average days between a customer's orders
WITH d AS (SELECT DISTINCT customer_id, order_id, order_date FROM orders),
g AS (SELECT julianday(order_date)-julianday(LAG(order_date) OVER (PARTITION BY customer_id ORDER BY order_date)) gap FROM d)
SELECT ROUND(AVG(gap),1) avg_gap_days FROM g WHERE gap IS NOT NULL;

-- Q27. Quarterly sales and profit
SELECT order_year, (CAST(strftime('%m',order_date) AS INTEGER)+2)/3 quarter, ROUND(SUM(sales),2) sales, ROUND(SUM(profit),2) profit FROM orders GROUP BY order_year, quarter ORDER BY order_year, quarter;

