"""Day 03 - Descriptive statistics with pandas and scipy.stats."""
import numpy as np
import pandas as pd
from scipy import stats

rng = np.random.default_rng(7)
salaries = pd.Series(np.round(rng.lognormal(mean=10.8, sigma=0.5, size=200), -2), name="salary")
exam = pd.Series(np.round(rng.normal(65, 10, 200)).clip(0, 100), name="exam_score")
df = pd.concat([salaries, exam], axis=1)


def summarize(s):
    return {
        "mean": s.mean(),
        "median": s.median(),
        "mode": s.mode().iloc[0],
        "variance": s.var(ddof=1),
        "std": s.std(ddof=1),
        "skewness": s.skew(),
        "kurtosis": s.kurt(),      # excess kurtosis
    }


summary = pd.DataFrame({c: summarize(df[c]) for c in df.columns}).round(3)
print(summary)

# cross-check pandas against scipy.stats (both bias-corrected)
print("\nscipy skew:", round(stats.skew(df["salary"], bias=False), 3))
print("scipy kurt:", round(stats.kurtosis(df["salary"], bias=False), 3))


# manual population skewness for learning
def manual_skew(x):
    x = np.asarray(x, dtype=float)
    m = x.mean()
    return ((x - m) ** 3).mean() / (x.std(ddof=0) ** 3)


print("manual skew (population):", round(manual_skew(df["salary"]), 3))


def interpret_skew(value):
    if value > 0.5:
        return "right-skewed (mean > median)"
    if value < -0.5:
        return "left-skewed (mean < median)"
    return "approximately symmetric"


for col in df.columns:
    print(col, "->", interpret_skew(df[col].skew()))
