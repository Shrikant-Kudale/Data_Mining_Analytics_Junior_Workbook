"""Day 07 - Discretization: equal-width, equal-frequency and quantile cuts."""
import numpy as np
import pandas as pd

ages = pd.Series([4, 8, 15, 16, 24, 25, 28, 34, 38, 41, 45, 52, 58, 63, 71, 88], name="age")

# Equal-width: bins of identical size
width_bins = pd.cut(ages, bins=4)
print("Equal-width (4 bins):\n", width_bins.value_counts().sort_index(), "\n")

# Equal-frequency: each bin holds about the same number of rows
freq_bins = pd.qcut(ages, q=4)
print("Equal-frequency (4 bins):\n", freq_bins.value_counts().sort_index(), "\n")

# Custom labelled bins from domain knowledge
labels = ["child", "young", "adult", "senior"]
custom = pd.cut(ages, bins=[0, 17, 35, 60, 120], labels=labels)
print("Custom labels:\n", custom.value_counts().reindex(labels), "\n")

# Quantile labels
quartiles = pd.qcut(ages, q=[0, 0.25, 0.5, 0.75, 1.0], labels=["Q1", "Q2", "Q3", "Q4"])
print(pd.DataFrame({"age": ages, "quartile": quartiles}).head(6), "\n")

# Smoothing by bin means
df = pd.DataFrame({"age": ages, "bin": freq_bins})
df["smoothed_mean"] = df.groupby("bin", observed=True)["age"].transform("mean").round(1)
print("Smoothing by bin means:\n", df.head(8))

# Manual equal-width edges for comparison
edges = np.linspace(ages.min(), ages.max(), 5)
print("\nManual equal-width edges:", edges)

# Outlier sensitivity: one extreme value squeezes equal-width bins
with_outlier = pd.concat([ages, pd.Series([400], name="age")], ignore_index=True)
print("\nEqual-width counts with an outlier:",
      pd.cut(with_outlier, bins=4).value_counts().sort_index().tolist())
print("Equal-frequency counts with an outlier:",
      pd.qcut(with_outlier, q=4).value_counts().sort_index().tolist())
