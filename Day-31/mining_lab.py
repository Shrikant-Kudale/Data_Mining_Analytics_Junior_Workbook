"""Day 31 - Capstone: market basket mining + customer clustering."""
from collections import Counter
from itertools import combinations

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(31)
items = ["milk", "bread", "eggs", "butter", "cheese", "apples", "coffee", "tea"]

# Step 1: synthetic retail log with built-in associations
rows = []
for tid in range(300):
    basket = {str(x) for x in rng.choice(items, size=int(rng.integers(2, 6)), replace=False)}
    if "bread" in basket and rng.random() < 0.7:
        basket.add("butter")
    if "coffee" in basket and rng.random() < 0.6:
        basket.add("milk")
    rows.append({
        "tid": tid,
        "customer": int(rng.integers(1, 81)),
        "date": pd.Timestamp("2025-06-01") + pd.Timedelta(days=int(rng.integers(0, 60))),
        "items": basket,
        "spend": round(float(len(basket) * rng.uniform(3, 9)), 2),
    })
tx = pd.DataFrame(rows)
print("Transactions:", len(tx), "| customers:", tx["customer"].nunique())

# Step 2: market basket analysis on item pairs
n = len(tx)
item_count = Counter(i for b in tx["items"] for i in b)
pair_count = Counter(p for b in tx["items"] for p in combinations(sorted(b), 2))
rules = []
for (a, b), c in pair_count.items():
    sup = c / n
    if sup >= 0.05:
        lift = sup / ((item_count[a] / n) * (item_count[b] / n))
        rules.append((a, b, sup, c / item_count[a], lift))
rules.sort(key=lambda r: -r[4])
print("\nTop pairs by lift (support >= 5%):")
for a, b, sup, conf, lift in rules[:5]:
    print(f"  {a} -> {b}: support={sup:.3f} confidence={conf:.2f} lift={lift:.2f}")

# Step 3: customer features, scaling and clustering
snapshot = tx["date"].max() + pd.Timedelta(days=1)
cust = tx.groupby("customer").agg(
    recency=("date", lambda d: (snapshot - d.max()).days),
    frequency=("tid", "count"),
    monetary=("spend", "sum"),
    avg_basket=("items", lambda s: float(np.mean([len(b) for b in s]))),
)
X = StandardScaler().fit_transform(cust)

best_k, best_score = 2, -1.0
for k in range(2, 6):
    labels = KMeans(n_clusters=k, n_init=10, random_state=31).fit_predict(X)
    score = silhouette_score(X, labels)
    print(f"k={k} silhouette={score:.3f}")
    if score > best_score:
        best_k, best_score = k, score

cust["cluster"] = KMeans(n_clusters=best_k, n_init=10, random_state=31).fit_predict(X)
print(f"\nChosen k={best_k}. Cluster profiles:")
print(cust.groupby("cluster").mean().round(1).assign(size=cust["cluster"].value_counts().sort_index()))

# Step 4: action summary
top_cluster = cust.groupby("cluster")["monetary"].mean().idxmax()
print(f"\nAction: reward cluster {top_cluster} (highest spend) and cross-sell "
      f"{rules[0][0]} with {rules[0][1]}.")
