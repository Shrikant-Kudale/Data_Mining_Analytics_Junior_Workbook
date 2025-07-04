"""Day 04 - Missing values: MCAR/MAR simulation and imputation."""
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer, KNNImputer

rng = np.random.default_rng(0)
n = 40
df = pd.DataFrame({
    "age": rng.integers(20, 60, n).astype(float),
    "income": rng.normal(50000, 12000, n).round(0),
})
df["spend"] = (df["income"] * 0.3 + rng.normal(0, 2000, n)).round(0)
truth = df.copy()

# MCAR: every income value has the same 15% chance of vanishing
mcar_mask = rng.random(n) < 0.15
df.loc[mcar_mask, "income"] = np.nan
# MAR: spend goes missing more often for older people (depends on observed age)
mar_mask = ((df["age"] > 45) & (rng.random(n) < 0.5)).to_numpy()
df.loc[mar_mask, "spend"] = np.nan
print("Missing counts:\n", df.isna().sum(), "\n")

# Strategy 1: drop incomplete rows
print("Rows kept after dropna:", len(df.dropna()), "of", n)

# Strategy 2: mean / median imputation
mean_imp = pd.DataFrame(SimpleImputer(strategy="mean").fit_transform(df), columns=df.columns)
median_imp = pd.DataFrame(SimpleImputer(strategy="median").fit_transform(df), columns=df.columns)

# Strategy 3: KNN imputation borrows values from similar rows
knn_imp = pd.DataFrame(KNNImputer(n_neighbors=3).fit_transform(df), columns=df.columns)


def rmse(imputed, col, mask):
    if mask.sum() == 0:
        return 0.0
    diff = imputed.loc[mask, col] - truth.loc[mask, col]
    return float(np.sqrt((diff ** 2).mean()))


for name, imp in [("mean", mean_imp), ("median", median_imp), ("knn", knn_imp)]:
    print(f"{name:7s} income RMSE={rmse(imp, 'income', mcar_mask):9.1f}  "
          f"spend RMSE={rmse(imp, 'spend', mar_mask):9.1f}")
