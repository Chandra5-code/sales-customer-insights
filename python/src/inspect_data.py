"""Phase 1: inspect the raw Superstore workbook. Reads only, never changes it."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]   # python/src/ -> project folder
RAW = ROOT / "data" / "raw"
REPORT = ROOT / "reports" / "phase1_inspection.txt"

files = sorted(RAW.glob("*Superstore*.xls*"))
if not files:
    raise SystemExit(f"Put the Superstore Excel file inside: {RAW}")

sheets = pd.read_excel(files[0], sheet_name=None)
lines = [f"File: {files[0].name}", f"Sheets: {list(sheets)}"]

for name, df in sheets.items():
    lines += [
        f"\n===== {name} =====",
        f"Rows: {df.shape[0]}, Columns: {df.shape[1]}",
        "\nData types:", df.dtypes.to_string(),
        "\nMissing values:", df.isna().sum().to_string(),
        f"\nFully duplicated rows: {df.duplicated().sum()}",
    ]

orders, returns, people = sheets["Orders"], sheets["Returns"], sheets["People"]
business_cols = [c for c in orders.columns if c != "Row ID"]
lines += [
    "\n===== Checks before joining =====",
    f"Duplicate rows ignoring Row ID: {orders.duplicated(subset=business_cols).sum()}",
    f"Unique orders: {orders['Order ID'].nunique()}",
    f"Unique customers: {orders['Customer ID'].nunique()}",
    f"Order dates: {orders['Order Date'].min()} to {orders['Order Date'].max()}",
    f"Repeated Order IDs in Returns: {returns['Order ID'].duplicated().sum()}",
    f"Returned IDs not found in Orders: {(~returns['Order ID'].isin(orders['Order ID'])).sum()}",
    f"Repeated regions in People: {people['Region'].duplicated().sum()}",
    f"Order regions missing from People: {set(orders['Region']) - set(people['Region'])}",
    "\nNumeric summary:",
    orders[["Sales", "Quantity", "Discount", "Profit"]].describe().to_string(),
]

report = "\n".join(lines)
REPORT.parent.mkdir(parents=True, exist_ok=True)
REPORT.write_text(report, encoding="utf-8")
print(report)
print(f"\nSaved to {REPORT}")
