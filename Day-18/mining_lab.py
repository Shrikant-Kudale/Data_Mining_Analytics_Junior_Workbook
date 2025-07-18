"""Day 18 - Gini impurity and gain ratio (CART and C4.5)."""
import numpy as np
import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text

data = pd.DataFrame({
    "outlook": ["sunny", "sunny", "overcast", "rain", "rain", "rain", "overcast",
                "sunny", "sunny", "rain", "sunny", "overcast", "overcast", "rain"],
    "humidity": ["high", "high", "high", "high", "normal", "normal", "normal",
                 "high", "normal", "normal", "normal", "high", "normal", "high"],
    "windy": [False, True, False, False, False, True, True,
              False, False, False, True, True, False, True],
    "play": ["no", "no", "yes", "yes", "yes", "no", "yes",
             "no", "yes", "yes", "yes", "yes", "yes", "no"],
})
data["day_id"] = [f"d{i}" for i in range(len(data))]   # unique-value trap


def entropy(s):
    p = s.value_counts(normalize=True).to_numpy()
    return float(-(p * np.log2(p)).sum())


def gini(s):
    p = s.value_counts(normalize=True).to_numpy()
    return float(1 - (p ** 2).sum())


def weighted(df, feature, fn):
    return sum(len(g) / len(df) * fn(g["play"]) for _, g in df.groupby(feature))


def split_info(df, feature):
    w = df[feature].value_counts(normalize=True).to_numpy()
    return float(-(w * np.log2(w)).sum())


print(f"Gini(play)={gini(data['play']):.4f}  Entropy(play)={entropy(data['play']):.4f}\n")
print(f"{'feature':10s}{'IG':>8s}{'GiniGain':>10s}{'SplitInfo':>11s}{'GainRatio':>11s}")
for feature in ["outlook", "humidity", "windy", "day_id"]:
    ig = entropy(data["play"]) - weighted(data, feature, entropy)
    gg = gini(data["play"]) - weighted(data, feature, gini)
    si = split_info(data, feature)
    gr = ig / si if si > 0 else 0.0
    print(f"{feature:10s}{ig:8.3f}{gg:10.3f}{si:11.3f}{gr:11.3f}")
print("\nNote: day_id has the highest IG but a poor gain ratio.\n")

# sklearn CART tree with the Gini criterion
X = pd.get_dummies(data[["outlook", "humidity", "windy"]])
tree = DecisionTreeClassifier(criterion="gini", max_depth=2, random_state=0)
tree.fit(X, data["play"])
print(export_text(tree, feature_names=list(X.columns)))
