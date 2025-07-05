"""Day 05 - Outlier detection with IQR fences and Z-scores."""
import numpy as np
import pandas as pd
from scipy import stats

rng = np.random.default_rng(1)
values = np.concatenate([rng.normal(50, 5, 60), [95, 102, 8]])
s = pd.Series(values, name="response_time")

# IQR (Tukey) method
q1, q3 = s.quantile(0.25), s.quantile(0.75)
iqr = q3 - q1
lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
iqr_mask = (s < lower) | (s > upper)
print(f"Q1={q1:.2f} Q3={q3:.2f} IQR={iqr:.2f} fences=({lower:.2f}, {upper:.2f})")
print("IQR outliers:", s[iqr_mask].round(1).tolist())

# Z-score method
z = pd.Series(stats.zscore(s, ddof=0), index=s.index)
z_mask = z.abs() > 3
print("Z-score outliers (|z|>3):", s[z_mask].round(1).tolist())

# Modified Z-score: robust, uses median and MAD
med = s.median()
mad = stats.median_abs_deviation(s)
mod_z = 0.6745 * (s - med) / mad
print("Modified-Z outliers (>3.5):", s[mod_z.abs() > 3.5].round(1).tolist())

# Three ways to handle them
removed = s[~iqr_mask]
capped = s.clip(lower, upper)
logged = np.log1p(s)
print("\nMean before:", round(s.mean(), 2), "| removed:", round(removed.mean(), 2),
      "| capped:", round(capped.mean(), 2))
print("Std  before:", round(s.std(), 2), "| removed:", round(removed.std(), 2),
      "| capped:", round(capped.std(), 2))
print("Skew before:", round(s.skew(), 2), "| after log1p:", round(logged.skew(), 2))
