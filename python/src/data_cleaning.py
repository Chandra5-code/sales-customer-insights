"""Load the raw workbook, clean it, add features and export CSVs. Raw file is never modified."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "Sample - Superstore.xls"
OUT = ROOT / "data" / "processed"

def snake(name):
    return name.lower().replace("/", "_").replace("-", "_").replace(" ", "_")

def load_raw():
    sheets = pd.read_excel(RAW, sheet_name=None, dtype={"Postal Code": str})
    return sheets["Orders"], sheets["Returns"], sheets["People"]

def clean():
    orders, returns, people = load_raw()
    for df in (orders, returns, people):
        df.columns = [snake(c) for c in df.columns]
        for col in df.select_dtypes(include=["object", "string"]):
            df[col] = df[col].str.strip()

    returns = returns.drop_duplicates(subset="order_id")   # one row per order, so joins never double count
    assert people["region"].is_unique, "Each region must have one manager"

    # Identical lines apart from row_id are flagged, not deleted: we cannot prove they are errors
    same = [c for c in orders.columns if c != "row_id"]
    orders["possible_duplicate"] = orders.duplicated(subset=same).astype(int)

    orders["order_year"] = orders["order_date"].dt.year
    orders["order_month"] = orders["order_date"].dt.strftime("%Y-%m")
    orders["days_to_ship"] = (orders["ship_date"] - orders["order_date"]).dt.days
    orders["discount_band"] = pd.cut(orders["discount"], [-0.01, 0, 0.2, 0.4, 1],
                                     labels=["No discount", "1-20%", "21-40%", "Above 40%"]).astype(str)
    orders["is_loss"] = (orders["profit"] < 0).astype(int)
    orders["is_returned"] = orders["order_id"].isin(returns["order_id"]).astype(int)
    return orders, returns, people

def export():
    orders, returns, people = clean()
    OUT.mkdir(parents=True, exist_ok=True)
    for name, df in [("orders_clean", orders), ("returns_clean", returns), ("people_clean", people)]:
        df.to_csv(OUT / f"{name}.csv", index=False, date_format="%Y-%m-%d")
    return orders, returns, people

if __name__ == "__main__":
    print([df.shape for df in export()])
