# Data dictionary
**Source:** "Sample - Superstore.xls" (Tableau sample data). This copy was downloaded from the public GitHub repository A00491371/superstore-sales-analytics, not directly from Tableau, and has not been compared with an official download. Sample data, not a real company.

| Orders field | Meaning |
|---|---|
| row_id | Line identifier |
| order_id, order_date, ship_date, ship_mode | Order and shipping details |
| customer_id, customer_name, segment | Customer and business type |
| country_region, city, state_province, postal_code, region | Location (US and Canada) |
| product_id, category, sub_category, product_name | Product |
| sales, quantity, discount, profit | Line measures; discount is a fraction |
| order_year, order_month, days_to_ship, discount_band | Derived |
| is_loss, is_returned, possible_duplicate | Derived 0/1 flags |

**Returns:** order_id, returned. **People:** region, regional_manager.
**customer_rfm:** last_order, frequency, monetary, profit, recency_days, r/f/m scores (1-5), segment_rfm.

## Assumptions
- Currency is US dollars (the file does not state it).
- A return applies to the whole order.
- Recency is measured from the day after the last order in the data.

## Limitations
- No return reason, return date, cost breakdown or marketing data.
- Some product_id values map to more than one product name, so product analysis groups on both.
- Possible duplicate lines are flagged and kept.
- Discount and profit are associated here; this does not prove cause.
