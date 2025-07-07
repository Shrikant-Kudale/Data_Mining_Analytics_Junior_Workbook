# Day 07 — Discretization & Binning — Equal-Width, Equal-Frequency & Quantile Cuts (`pandas.qcut`)

**Date:** 2025-07-07 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Create equal-width and equal-frequency bins
- Label bins using domain knowledge
- Smooth noisy values by bin means

## 📖 Concept Overview

Discretization converts continuous attributes into categories, which simplifies models such as decision trees and association rules. Equal-width bins are simple but sensitive to outliers; equal-frequency bins balance row counts.

## 🧮 Key Formulas

$$\text{width}=\frac{x_{max}-x_{min}}{k} \qquad \text{edges}=x_{min}+i\cdot\text{width},\; i=0..k$$

Equal-frequency: each bin holds about $n/k$ rows (quantile edges).

## 🐍 Library Usage Example

```python
import pandas as pd
ages = pd.Series([4, 15, 24, 33, 45, 58, 71, 88])
print(pd.cut(ages, bins=3).value_counts().sort_index())
print(pd.qcut(ages, q=4, labels=["Q1", "Q2", "Q3", "Q4"]).tolist())
print(pd.cut(ages, [0, 17, 60, 120], labels=["child", "adult", "senior"]))
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). Compare how `cut` and `qcut` distribute the same 16 ages across four bins.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Change to 5 bins and compare counts
2. Create bins on a skewed column and note the imbalance
3. Add smoothing by bin medians

## ✅ Key Takeaways

- `cut` = equal width, `qcut` = equal frequency
- Domain labels make bins interpretable
- Binning loses detail

---
[← Day-06](../Day-06/README.md) | [Back to workbook](../README.md) | [Day-08 →](../Day-08/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.
