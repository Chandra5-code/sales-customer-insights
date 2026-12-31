"""Reusable summaries and charts."""
import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats
from data_cleaning import ROOT, clean

FIG = ROOT / "reports" / "figures"
NAVY, TEAL = "#1F3A5F", "#2A9D8F"

def summarise(df, by):
    """Sales, profit, orders and margin. Margin is total profit / total sales, not an average of ratios."""
    t = df.groupby(by).agg(sales=("sales", "sum"), profit=("profit", "sum"), orders=("order_id", "nunique"))
    t["margin_pct"] = t["profit"] / t["sales"] * 100
    return t.round(2)

def kpis(df):
    orders = df["order_id"].nunique()
    per_customer = df.groupby("customer_id")["order_id"].nunique()
    return pd.Series({
        "total_sales": df["sales"].sum(), "total_profit": df["profit"].sum(),
        "margin_pct": df["profit"].sum() / df["sales"].sum() * 100,
        "orders": orders, "avg_order_value": df["sales"].sum() / orders,
        "customers": len(per_customer), "repeat_customer_pct": (per_customer > 1).mean() * 100,
        "return_rate_pct": df.loc[df["is_returned"] == 1, "order_id"].nunique() / orders * 100,
    }).round(2)

def discount_tests(df):
    rho, p_rho = stats.spearmanr(df["discount"], df["profit"])
    u = stats.mannwhitneyu(df.loc[df["discount"] > 0.2, "profit"], df.loc[df["discount"] <= 0.2, "profit"])
    return {"spearman_rho": round(float(rho), 3), "spearman_p": float(p_rho), "mannwhitney_p": float(u.pvalue)}

def bar(table, column, title, filename):
    ax = table[column].plot.barh(figsize=(8, max(3, len(table) * 0.35)),
                                 color=[TEAL if v >= 0 else "#B5533C" for v in table[column]])
    ax.set(title=title, xlabel=column.replace("_", " ").title(), ylabel="")
    plt.tight_layout(); FIG.mkdir(parents=True, exist_ok=True); plt.savefig(FIG / filename, dpi=130)

def monthly_trend(df):
    ax = df.groupby("order_month")["sales"].sum().plot(figsize=(10, 4), color=NAVY)
    ax.set(title="Monthly Sales", xlabel="Order month", ylabel="Sales")
    plt.tight_layout(); FIG.mkdir(parents=True, exist_ok=True); plt.savefig(FIG / "monthly_sales.png", dpi=130)

if __name__ == "__main__":
    data = clean()[0]
    print(kpis(data)); print(discount_tests(data))
