"""Day 02 - Attribute types: nominal, ordinal, interval and ratio."""
import numpy as np
import pandas as pd

df = pd.DataFrame({
    "eye_color": ["brown", "blue", "green", "brown", "blue", "brown"],
    "satisfaction": ["low", "high", "medium", "medium", "high", "low"],
    "temp_celsius": [21.5, 25.0, 18.0, 30.5, 22.0, 27.5],
    "weight_kg": [60.0, 72.5, 55.0, 80.0, 68.0, 90.0],
})

# nominal: unordered categories -> equality and mode only
df["eye_color"] = df["eye_color"].astype("category")
# ordinal: ordered categories -> comparisons and median
levels = ["low", "medium", "high"]
df["satisfaction"] = pd.Categorical(df["satisfaction"], categories=levels, ordered=True)

print("Dtypes:\n", df.dtypes, "\n")

# NOMINAL
print("Eye colour mode:", df["eye_color"].mode()[0])
print(df["eye_color"].value_counts(), "\n")

# ORDINAL
codes = df["satisfaction"].cat.codes
print("Median satisfaction:", levels[int(np.median(codes))])
print("Rows with satisfaction >= medium:", int((df["satisfaction"] >= "medium").sum()), "\n")

# INTERVAL: differences are meaningful, ratios are not (no true zero)
t = df["temp_celsius"]
print("Mean temperature (C):", round(t.mean(), 2))
print("Range 30.5C - 18.0C:", t.max() - t.min())
kelvin = t + 273.15
print("Ratio in Celsius:", round(t.max() / t.min(), 3))
print("Ratio in Kelvin :", round(kelvin.max() / kelvin.min(), 3), "-> ratio changed, so invalid for interval data\n")

# RATIO: true zero, so ratios are valid
w = df["weight_kg"]
print("Heaviest is", round(w.max() / w.min(), 2), "x the lightest")
print("Coefficient of variation:", round(w.std() / w.mean(), 3))
