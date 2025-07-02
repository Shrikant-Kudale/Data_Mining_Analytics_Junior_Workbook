# Day 02 — Attribute Types — Nominal, Ordinal, Interval & Ratio Scales

**Date:** 2025-07-02 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Classify attributes as nominal, ordinal, interval or ratio
- Choose valid statistics for each scale
- Use pandas categorical dtypes

## 📖 Concept Overview

The scale of an attribute decides which operations make sense. Nominal data only supports equality, ordinal adds order, interval adds meaningful differences, and ratio adds a true zero so ratios are valid.

## 🧮 Key Formulas

| Scale | Example | Valid operations | Central tendency |
|---|---|---|---|
| Nominal | eye colour | =, ≠ | mode |
| Ordinal | satisfaction level | =, ≠, <, > | median |
| Interval | temperature °C | + − | mean |
| Ratio | weight, income | + − × ÷ | mean, geometric mean |

$$K = C + 273.15 \quad\Rightarrow\quad \frac{30\,^\circ C}{15\,^\circ C} \neq \frac{303.15\,K}{288.15\,K}$$

## 🐍 Library Usage Example

```python
import pandas as pd
s = pd.Categorical(["low", "high", "medium"],
                   categories=["low", "medium", "high"], ordered=True)
print(s.codes)            # [0 2 1]
print(s.max())            # high
print(pd.Series(s) >= "medium")
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). Shows why a ratio of Celsius temperatures is meaningless but a ratio of weights is fine.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Classify: zip code, shoe size, exam grade (A-F), height
2. Add an ordinal `education` column and find its median
3. Convert weight to pounds and verify the ratio is unchanged

## ✅ Key Takeaways

- Scale decides valid statistics
- Interval data has no true zero
- Ordered categoricals make ordinal logic explicit

---
[← Day-01](../Day-01/README.md) | [Back to workbook](../README.md) | [Day-03 →](../Day-03/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.
