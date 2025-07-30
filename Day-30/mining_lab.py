"""Day 30 - RFM customer segmentation."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(30)
n_tx = 400
tx = pd.DataFrame({
    "customer_id": rng.integers(1, 61, n_tx),
    "date": pd.Timestamp("2025-01-01") + pd.to_timedelta(rng.integers(0, 180, n_tx), unit="D"),
    "amount": rng.gamma(shape=2.0, scale=40.0, size=n_tx).round(2),
})

# Step 1: aggregate to one row per customer
snapshot = tx["date"].max() + pd.Timedelta(days=1)
rfm = tx.groupby("customer_id").agg(
    recency=("date", lambda d: (snapshot - d.max()).days),
    frequency=("date", "count"),
    monetary=("amount", "sum"),
)
print("Customers:", len(rfm))
print(rfm.describe().round(1), "\n")

# Step 2: quartile scores (rank first so ties never break qcut)
rfm["R"] = pd.qcut(rfm["recency"].rank(method="first"), 4, labels=[4, 3, 2, 1]).astype(int)
rfm["F"] = pd.qcut(rfm["frequency"].rank(method="first"), 4, labels=[1, 2, 3, 4]).astype(int)
rfm["M"] = pd.qcut(rfm["monetary"].rank(method="first"), 4, labels=[1, 2, 3, 4]).astype(int)
rfm["score"] = rfm["R"] + rfm["F"] + rfm["M"]


# Step 3: business segments
def segment(row):
    if row["R"] >= 3 and row["F"] >= 3 and row["M"] >= 3:
        return "Champions"
    if row["R"] >= 3 and row["F"] >= 2:
        return "Loyal"
    if row["R"] >= 3:
        return "New / Promising"
    if row["F"] >= 3 or row["M"] >= 3:
        return "At Risk"
    return "Hibernating"


rfm["segment"] = rfm.apply(segment, axis=1)

summary = rfm.groupby("segment").agg(
    customers=("score", "count"),
    avg_recency=("recency", "mean"),
    avg_frequency=("frequency", "mean"),
    avg_monetary=("monetary", "mean"),
).round(1).sort_values("customers", ascending=False)
print("Segment summary:\n", summary)

top = rfm.sort_values(["score", "monetary"], ascending=False).head(5)
print("\nTop 5 customers by RFM score:\n", top[["recency", "frequency", "monetary", "score", "segment"]])
print("\nShare of revenue from Champions:",
      round(float(rfm.loc[rfm["segment"] == "Champions", "monetary"].sum() / rfm["monetary"].sum()), 3))
