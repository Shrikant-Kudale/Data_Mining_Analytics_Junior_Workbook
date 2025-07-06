"""Day 06 - Min-Max, Z-score and log transformations."""
import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler

df = pd.DataFrame({
    "age": [22, 35, 47, 58, 29, 41],
    "income": [28000, 54000, 91000, 150000, 39000, 72000],
    "purchases": [1, 4, 12, 90, 2, 7],
})


# manual formulas
def min_max(x):
    return (x - x.min()) / (x.max() - x.min())


def z_score(x):
    return (x - x.mean()) / x.std(ddof=0)


manual_mm = df.apply(min_max)
manual_z = df.apply(z_score)

# sklearn equivalents
sk_mm = pd.DataFrame(MinMaxScaler().fit_transform(df), columns=df.columns)
sk_z = pd.DataFrame(StandardScaler().fit_transform(df), columns=df.columns)

print("Min-Max matches sklearn:", np.allclose(manual_mm, sk_mm))
print("Z-score matches sklearn:", np.allclose(manual_z, sk_z))
print("\nMin-Max scaled:\n", sk_mm.round(3))
print("\nZ-score means (~0):", sk_z.mean().round(6).tolist())
print("Z-score stds  (~1):", sk_z.std(ddof=0).round(6).tolist())

# log scaling for skewed data
log_purchases = np.log1p(df["purchases"])
print("\nPurchases skew before:", round(df["purchases"].skew(), 2))
print("Purchases skew after log1p:", round(log_purchases.skew(), 2))

# apply training parameters to a new observation
scaler = MinMaxScaler().fit(df)
new_customer = pd.DataFrame([[30, 60000, 5]], columns=df.columns)
print("\nNew customer scaled:", scaler.transform(new_customer).round(3))
