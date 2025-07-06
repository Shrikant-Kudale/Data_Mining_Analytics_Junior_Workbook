# Day 06 — Data Transformation — Min-Max Normalization, Z-Score Standardization & Log Scaling

**Date:** 2025-07-06 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Rescale features with Min-Max and Z-score formulas
- Reduce skew using log transforms
- Reuse training parameters on new data

## 📖 Concept Overview

Distance-based algorithms such as KNN and K-Means are dominated by large-scale features. Scaling puts features on comparable ranges, and a log transform tames long right tails. Always fit scalers on training data only.

## 🧮 Key Formulas

$$x'=\frac{x-x_{min}}{x_{max}-x_{min}} \qquad z=\frac{x-\mu}{\sigma} \qquad x'=\log(1+x)$$

## 🐍 Library Usage Example

```python
import numpy as np, pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler
X = pd.DataFrame({"age": [20, 30, 40], "income": [20000, 50000, 90000]})
print(MinMaxScaler().fit_transform(X))
print(StandardScaler().fit_transform(X).round(2))
print(np.log1p(X["income"]).round(2).tolist())
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). Manual formulas are verified against sklearn with `np.allclose`.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Add `RobustScaler` and compare on data with outliers
2. Scale a test row with training parameters
3. Try `np.sqrt` as an alternative transform

## ✅ Key Takeaways

- Min-Max is sensitive to outliers
- Z-score gives mean 0, std 1
- Fit on train, transform on test

---
[← Day-05](../Day-05/README.md) | [Back to workbook](../README.md) | [Day-07 →](../Day-07/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.

> Revision note 7: Clarified the learning objectives and tightened the wording.

> Revision note 8: Added a reminder to re-run the lab after changing the random seed.
