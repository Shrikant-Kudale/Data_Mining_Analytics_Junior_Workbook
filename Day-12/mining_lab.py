"""Day 12 - OLAP operations with pandas."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(12)
rows = 120
sales = pd.DataFrame({
    "year": rng.choice([2023, 2024], rows),
    "quarter": rng.choice(["Q1", "Q2", "Q3", "Q4"], rows),
    "region": rng.choice(["North", "South", "East", "West"], rows),
    "product": rng.choice(["Laptop", "Phone", "Tablet"], rows),
    "revenue": rng.integers(100, 1000, rows),
})

# The cube: revenue by (year, region) x product
cube = sales.pivot_table(values="revenue", index=["year", "region"],
                         columns="product", aggfunc="sum", fill_value=0)
print("Cube (year, region x product):\n", cube.head(), "\n")

# Roll-up: climb the hierarchy quarter -> year
roll_up = sales.groupby("year")["revenue"].sum()
print("Roll-up to year:\n", roll_up, "\n")

# Drill-down: descend year -> quarter
drill_down = sales.groupby(["year", "quarter"])["revenue"].sum().unstack()
print("Drill-down to quarter:\n", drill_down, "\n")

# Slice: fix one dimension
slice_2024 = sales[sales["year"] == 2024]
print("Slice year=2024, revenue by region:\n",
      slice_2024.groupby("region")["revenue"].sum(), "\n")

# Dice: select a sub-cube on several dimensions
dice = sales[sales["region"].isin(["North", "East"]) &
             sales["product"].isin(["Laptop", "Phone"])]
print("Dice North/East x Laptop/Phone:\n",
      dice.pivot_table(values="revenue", index="region", columns="product",
                       aggfunc="sum", fill_value=0), "\n")

# Pivot with margins (grand totals)
print(sales.pivot_table(values="revenue", index="region", columns="year",
                        aggfunc="sum", margins=True, margins_name="Total"))
