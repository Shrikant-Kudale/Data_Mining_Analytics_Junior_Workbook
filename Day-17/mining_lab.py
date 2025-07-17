"""Day 17 - Entropy and Information Gain (ID3)."""
import numpy as np
import pandas as pd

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


def entropy(labels):
    p = labels.value_counts(normalize=True).to_numpy()
    return float(-(p * np.log2(p)).sum())


def information_gain(df, feature, target="play"):
    total = entropy(df[target])
    weighted = sum(len(g) / len(df) * entropy(g[target]) for _, g in df.groupby(feature))
    return total - weighted


print("Class counts:", data["play"].value_counts().to_dict())
print("Entropy(play):", round(entropy(data["play"]), 4))

gains = {f: information_gain(data, f) for f in ["outlook", "humidity", "windy"]}
for feature, gain in sorted(gains.items(), key=lambda kv: -kv[1]):
    print(f"IG({feature}) = {gain:.4f}")

best = max(gains, key=gains.get)
print("Best root split:", best)
for value, group in data.groupby(best):
    print(f"  {best}={value}: n={len(group)} entropy={entropy(group['play']):.3f}")

# binary entropy curve: maximum at p = 0.5
for p in [0.0, 0.1, 0.25, 0.5, 0.75, 0.9]:
    h = 0.0 if p in (0.0, 1.0) else -(p * np.log2(p) + (1 - p) * np.log2(1 - p))
    print(f"H({p:.2f}) = {h:.3f}")
