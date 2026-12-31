# Sales & Customer Insights Analytics

A retail analytics project on the Tableau Sample Superstore data (2022-2025), answering: where does the business make and lose money, who are its valuable customers, and where are returns concentrated?

## Stack
Python (pandas, NumPy, Matplotlib, Seaborn, SciPy), SQLite, Power BI, Tableau.

## Status
| Part | State |
|---|---|
| Cleaning, EDA, RFM, notebook | Complete and run |
| SQLite database, 27 queries | Complete, key totals checked against pandas |
| Business insights | Generated from the data |
| Power BI and Tableau | Build guides and measures; workbooks and screenshots still to be created |

## Run
```
pip install -r requirements.txt
python python/src/build_database.py
python python/src/build_insights.py
jupyter notebook python/notebooks/sales_customer_analysis.ipynb
```
Open `sql/sales_database.db` with DB Browser for SQLite and run `sql/analysis_queries.sql`.
Dashboards: follow `powerbi/dashboard_guide.md` and `tableau/dashboard_guide.md`.

## Method
- **Cleaning:** column names standardised, text trimmed, postal codes kept as text, returns de-duplicated before flagging, derived fields added. No missing values were found in this copy.
- **Python:** trends, product and discount analysis, returns, RFM segments, Spearman and Mann-Whitney tests.
- **SQL:** joins, CASE, subqueries, CTEs and window functions.

## Findings
See `reports/business_insights.md`. The clearest one: lines discounted above 20% lose money overall.

## Limitations
See `reports/data_dictionary.md`, including where this copy of the data came from.

## Skills demonstrated
Data cleaning, EDA, customer segmentation, SQL analysis, KPI definition, validation and business reporting.
