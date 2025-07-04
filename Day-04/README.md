# Day 04 — Data Cleaning — Handling Missing Values (MCAR, MAR, Imputation Strategies)

**Date:** 2025-07-04 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Distinguish MCAR, MAR and MNAR
- Apply deletion, mean/median and KNN imputation
- Measure imputation error against known truth

## 📖 Concept Overview

Missing data is the most common data-quality problem. The mechanism behind the missingness decides which fix is safe: MCAR can be ignored or imputed simply, MAR needs the observed variables, and MNAR needs domain modelling.

## 🧮 Key Formulas

**MCAR:** $P(\text{missing}\mid X_{obs},X_{mis}) = P(\text{missing})$

**MAR:** $P(\text{missing}\mid X_{obs},X_{mis}) = P(\text{missing}\mid X_{obs})$

**MNAR:** missingness depends on the unseen value itself.

$$\text{RMSE}=\sqrt{\frac1m\sum (\hat{x}_i-x_i)^2}$$

## 🐍 Library Usage Example

```python
import numpy as np, pandas as pd
from sklearn.impute import SimpleImputer, KNNImputer
df = pd.DataFrame({"a": [1, 2, np.nan, 4], "b": [10, np.nan, 30, 40]})
print(df.isna().sum())
print(SimpleImputer(strategy="median").fit_transform(df))
print(KNNImputer(n_neighbors=2).fit_transform(df))
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). Because we keep the original `truth` table, we can score each imputation strategy with RMSE.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Add an MNAR mask (high incomes go missing) and compare errors
2. Try `strategy='most_frequent'`
3. Add a missing-indicator column

## ✅ Key Takeaways

- Know the mechanism before choosing a fix
- Dropping rows can shrink data and bias results
- KNN imputation uses similar rows

---
[← Day-03](../Day-03/README.md) | [Back to workbook](../README.md) | [Day-05 →](../Day-05/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.
