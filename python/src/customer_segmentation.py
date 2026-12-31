"""RFM segmentation: Recency (days since last order), Frequency (orders), Monetary (sales)."""
import numpy as np
from data_cleaning import OUT, clean

def score(series, higher_is_better=True):
    # Percentile rank split into fifths. Equal values always get equal scores.
    pct = series.rank(pct=True, ascending=higher_is_better)
    return np.ceil(pct * 5).clip(1, 5).astype(int)

def build_rfm(orders):
    snapshot = orders["order_date"].max() + np.timedelta64(1, "D")
    rfm = orders.groupby("customer_id").agg(
        customer_name=("customer_name", "first"), last_order=("order_date", "max"),
        frequency=("order_id", "nunique"), monetary=("sales", "sum"), profit=("profit", "sum"),
    ).reset_index()
    rfm["recency_days"] = (snapshot - rfm["last_order"]).dt.days
    rfm["r_score"] = score(rfm["recency_days"], higher_is_better=False)
    rfm["f_score"] = score(rfm["frequency"])
    rfm["m_score"] = score(rfm["monetary"])
    fm = (rfm["f_score"] + rfm["m_score"]) / 2
    r = rfm["r_score"]
    rfm["segment_rfm"] = np.select(
        [(r >= 4) & (fm >= 4), (r >= 3) & (fm >= 3), r >= 4, (r <= 2) & (fm >= 3), r <= 2],
        ["Champions", "Loyal", "Recent / Developing", "At Risk", "Hibernating"],
        default="Needs Attention")
    return rfm

if __name__ == "__main__":
    rfm = build_rfm(clean()[0])
    OUT.mkdir(parents=True, exist_ok=True)
    rfm.to_csv(OUT / "customer_rfm.csv", index=False, date_format="%Y-%m-%d")
    print(rfm["segment_rfm"].value_counts())
