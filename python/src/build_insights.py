"""Write reports/business_insights.md and kpi_reference.md from the data (no hand-typed figures)."""
from data_cleaning import ROOT, clean
from customer_segmentation import build_rfm
from eda import kpis, summarise

o = clean()[0]
k = kpis(o); rfm = build_rfm(o)
cat, sub, reg = summarise(o, "category"), summarise(o, "sub_category"), summarise(o, "region")
band, state = summarise(o, "discount_band"), summarise(o, "state_province")
year = summarise(o, "order_year")
money = lambda v: f"{'-' if v < 0 else ''}${abs(v):,.0f}"

deep = o[o["discount"] > 0.2]
losers = state[state["profit"] < 0].sort_values("profit")
top20 = rfm.nlargest(int(len(rfm) * 0.2), "monetary")["monetary"].sum() / rfm["monetary"].sum() * 100
risk = rfm[rfm["segment_rfm"] == "At Risk"]
q4 = o[o["order_date"].dt.month >= 10]["sales"].sum() / o["sales"].sum() * 100
ret = {r: kpis(d)["return_rate_pct"] for r, d in o.groupby("region")}
worst_region = max(ret, key=ret.get)
others = [v for r, v in ret.items() if r != worst_region]
machines = sub.loc["Machines"]; tables = sub.loc["Tables"]
first, last = year.index[0], year.index[-1]

# (title, observation, metric, analysis, implication, action)
items = [
 ("Discounts above 20% lose money", "Lines discounted more than 20% are loss-making overall.",
  f"{money(deep['sales'].sum())} sales, {money(deep['profit'].sum())} profit",
  "Undiscounted and lightly discounted lines earn a positive margin; both higher bands are negative.",
  "Some revenue is being bought at a loss.", "Require approval above 20% and test the effect on volume."),
 ("Furniture sells well but earns little", "Furniture's margin is far below the other categories.",
  f"Margin {cat.loc['Furniture','margin_pct']}% vs Office Supplies {cat.loc['Office Supplies','margin_pct']}% and Technology {cat.loc['Technology','margin_pct']}%",
  "Losses in Tables and Bookcases pull the category down.", "Sales growth in Furniture adds limited profit.",
  "Review Furniture pricing and supplier cost by sub-category."),
 ("Tables is the biggest loss-making sub-category", "Tables has sizeable sales and negative profit.",
  f"{money(tables['sales'])} sales, {money(tables['profit'])} profit",
  "Undiscounted Tables lines are profitable; discounted ones are not.", "The problem is linked to discounting.",
  "Cap Tables discounts and review shipping and product cost."),
 ("Some states are consistently unprofitable overall", f"{len(losers)} states or provinces have negative total profit.",
  "; ".join(f"{s} {money(v)}" for s, v in losers["profit"].head(3).items()),
  "Compare their average discount with profitable states: "
  f"{o[o['state_province'].isin(losers.index)]['discount'].mean():.0%} vs {o[~o['state_province'].isin(losers.index)]['discount'].mean():.0%}.",
  "Regional totals can hide state-level losses.", "Audit discount approvals in these states."),
 ("Central region has the weakest margin", "Central trails the other regions on profitability.",
  f"Central {reg.loc['Central','margin_pct']}% vs West {reg.loc['West','margin_pct']}%",
  "Margin differs much more than a sales-only view shows.", "Central sales convert poorly to profit.",
  "Review Central's product mix and discounting with its manager."),
 (f"{worst_region} has a much higher return rate", "Returns are concentrated in one region.",
  f"{ret[worst_region]}% of orders vs {min(others)}-{max(others)}% elsewhere",
  "The data gives no return reason, so the cause is unknown.", "Extra handling cost is likely.",
  "Start recording return reasons and check by product and carrier."),
 ("Sales concentrate in a fifth of customers", "The top 20% of customers give a large share of sales.",
  f"{top20:.1f}% of sales", "Ranked by total sales over the whole period.",
  "Losing a few large customers matters.", "Give these customers retention attention."),
 ("Valuable customers have gone quiet", "The At Risk segment has strong history but no recent order.",
  f"{len(risk)} customers, {money(risk['monetary'].sum())} past sales",
  "Recency score 1-2 with mid-to-high frequency and spend.", "This is a ready win-back list.",
  "Run a targeted campaign and measure against a holdout group."),
 ("Demand is seasonal", "The last quarter is the strongest.", f"Oct-Dec = {q4:.1f}% of all sales",
  "Calendar months are pooled across all years.", "Stock and staffing needs rise late in the year.",
  "Plan inventory before September."),
 ("The business has grown", f"Sales rose from {first} to {last}.",
  f"{money(year.loc[first,'sales'])} to {money(year.loc[last,'sales'])} ({(year.loc[last,'sales']/year.loc[first,'sales']-1)*100:.1f}%)",
  f"Orders went from {int(year.loc[first,'orders'])} to {int(year.loc[last,'orders'])}; {first+1} sales dipped.",
  "Growth is coming with more orders.", "Track margin alongside sales so growth stays profitable."),
 ("Machines barely breaks even", "Machines has a very low margin.",
  f"{money(machines['sales'])} sales, {machines['margin_pct']}% margin",
  "A few heavily discounted items make large losses.", "Big-ticket discounts carry high risk.",
  "Set item-level price floors for expensive machines."),
]
text = "# Business Insights\n\nObservations come from the data; actions are recommendations that have not been tested.\n"
for i, (title, obs, metric, why, impl, act) in enumerate(items, 1):
    text += (f"\n## {i}. {title}\n- **Observation:** {obs}\n- **Metric:** {metric}\n- **Analysis:** {why}\n"
             f"- **Implication:** {impl}\n- **Recommendation:** {act}\n")
(ROOT / "reports" / "business_insights.md").write_text(text, encoding="utf-8")
ref = "# KPI reference (no filters)\n\nYour dashboards must match these.\n\n| KPI | Value |\n|---|---|\n"
ref += "".join(f"| {n} | {v:,.2f} |\n" for n, v in k.items())
for name, t in [("Category", cat), ("Region", reg), ("Year", year)]:
    ref += f"\n## {name}\n| {name} | Sales | Profit | Orders | Margin % |\n|---|---|---|---|---|\n"
    ref += "".join(f"| {i} | {r.sales:,.2f} | {r.profit:,.2f} | {int(r.orders)} | {r.margin_pct} |\n" for i, r in t.iterrows())
(ROOT / "reports" / "kpi_reference.md").write_text(ref, encoding="utf-8")
