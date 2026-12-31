"""Create sql/sales_database.db, run every query and check key results against pandas."""
import sqlite3
import pandas as pd
from data_cleaning import ROOT, export
from customer_segmentation import build_rfm

DB = ROOT / "sql" / "sales_database.db"
orders, returns, people = export()
rfm = build_rfm(orders)
rfm.to_csv(ROOT / "data" / "processed" / "customer_rfm.csv", index=False, date_format="%Y-%m-%d")

con = sqlite3.connect(DB)
con.executescript((ROOT / "sql" / "schema.sql").read_text())
for name, df in [("people", people), ("returns", returns), ("customer_analysis", rfm), ("orders", orders)]:
    df = df.copy()
    for col in df.select_dtypes(include="datetime"):
        df[col] = df[col].dt.strftime("%Y-%m-%d")
    df.to_sql(name, con, if_exists="append", index=False)
con.commit()

blocks = [b.strip() for b in (ROOT / "sql" / "analysis_queries.sql").read_text().split(";\n") if b.strip()]
for block in blocks:
    assert len(pd.read_sql(block, con)) > 0, f"No rows:\n{block}"

def one(sql):
    return con.execute(sql).fetchone()[0]

checks = {
    "total sales": (one("SELECT SUM(sales) FROM orders"), orders["sales"].sum()),
    "total profit": (one("SELECT SUM(profit) FROM orders"), orders["profit"].sum()),
    "orders": (one("SELECT COUNT(DISTINCT order_id) FROM orders"), orders["order_id"].nunique()),
    "returned sales": (one("SELECT SUM(o.sales) FROM orders o JOIN returns r USING(order_id)"),
                       orders.loc[orders["is_returned"] == 1, "sales"].sum()),
    "sales after people join": (one("SELECT SUM(o.sales) FROM orders o LEFT JOIN people p USING(region)"),
                                orders["sales"].sum()),
}
for label, (sql_value, py_value) in checks.items():
    assert abs(sql_value - py_value) < 0.01, label
    print(f"OK  {label}: SQL={sql_value:,.2f}  pandas={py_value:,.2f}")
print(f"{len(blocks)} queries ran")
con.close()
