"""Day 01 - KDD & CRISP-DM lifecycle: a tiny end-to-end walk-through."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

# Phase 1 - Business understanding
BUSINESS_GOAL = "Identify customers likely to churn next month"

# Phase 2 - Data understanding: synthetic raw data
raw = pd.DataFrame({
    "customer_id": range(1, 21),
    "age": rng.integers(18, 70, 20),
    "monthly_spend": rng.normal(60, 15, 20).round(2),
    "support_calls": rng.poisson(2, 20),
})
raw.loc[[3, 9], "monthly_spend"] = np.nan          # inject missing values
raw["churn"] = (raw["support_calls"] >= 3).astype(int)
noise = (rng.random(20) < 0.15).astype(int)         # label noise
raw["churn"] = raw["churn"] ^ noise


def data_understanding(df):
    print("Shape:", df.shape)
    print(df.describe().round(2))
    print("Missing values per column:\n", df.isna().sum())


def data_preparation(df):
    df = df.copy()
    df["monthly_spend"] = df["monthly_spend"].fillna(df["monthly_spend"].median())
    df["spend_per_year"] = df["monthly_spend"] * 12
    return df


def modeling(df):
    # simple rule model: many support calls -> churn
    return (df["support_calls"] >= 3).astype(int)


def evaluation(y_true, y_pred):
    return round(float((y_true == y_pred).mean()), 3)


if __name__ == "__main__":
    print("Goal:", BUSINESS_GOAL)
    data_understanding(raw)
    prepared = data_preparation(raw)
    predictions = modeling(prepared)
    print("Accuracy:", evaluation(prepared["churn"], predictions))
    print("Deployment: schedule the rule as a weekly report")
