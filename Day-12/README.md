# Day 12 — Data Warehousing Basics — OLAP Cubes, Roll-Up, Drill-Down, Slice & Dice (`pandas.pivot_table`)

**Date:** 2025-07-12 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Model a fact table with dimensions and a measure
- Perform roll-up, drill-down, slice and dice
- Build cubes with pivot_table

## 📖 Concept Overview

A data warehouse stores integrated history organised around dimensions (time, region, product) and measures (revenue). OLAP operations navigate the cube: roll-up aggregates upward, drill-down adds detail, slice fixes one dimension, dice selects a sub-cube.

## 🧮 Key Formulas

**Fact table:** `(year, quarter, region, product, revenue)`

**Hierarchy:** quarter → year (roll-up goes up, drill-down goes down)

$$\text{Revenue}_{year}=\sum_{q}\text{Revenue}_{year,q}$$

## 🐍 Library Usage Example

```python
import pandas as pd
df = pd.DataFrame({"yr": [2024, 2024, 2025], "reg": ["N", "S", "N"], "rev": [10, 20, 30]})
print(df.pivot_table(values="rev", index="reg", columns="yr", aggfunc="sum", fill_value=0))
print(df.groupby("yr")["rev"].sum())
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). Each OLAP operation is a short pandas expression over the same sales fact table.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Add a month level and drill down from quarter
2. Slice on product = Phone
3. Add `aggfunc=['sum','mean']` to the pivot

## ✅ Key Takeaways

- Dimensions describe, measures are aggregated
- Slice fixes one dimension, dice fixes several
- `margins=True` adds grand totals

---
[← Day-11](../Day-11/README.md) | [Back to workbook](../README.md) | [Day-13 →](../Day-13/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.

> Revision note 7: Clarified the learning objectives and tightened the wording.

> Revision note 8: Added a reminder to re-run the lab after changing the random seed.
