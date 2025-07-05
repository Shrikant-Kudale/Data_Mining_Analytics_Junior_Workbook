# Day 05 — Outlier Detection — IQR Tukey Fences & Z-Score Filtering (`scipy.stats`)

**Date:** 2025-07-05 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Compute Tukey fences from quartiles
- Filter with Z-scores and modified Z-scores
- Compare removing, capping and transforming outliers

## 📖 Concept Overview

Outliers can be errors or genuine rare events. The IQR rule is robust and distribution-free, the Z-score assumes roughly normal data, and the modified Z-score uses median and MAD so the outliers themselves cannot hide.

## 🧮 Key Formulas

$$\text{IQR}=Q_3-Q_1 \qquad [\,Q_1-1.5\,\text{IQR},\; Q_3+1.5\,\text{IQR}\,]$$

$$z_i=\frac{x_i-\bar{x}}{s} \qquad \text{flag if } |z_i|>3$$

$$M_i=\frac{0.6745\,(x_i-\tilde{x})}{\text{MAD}} \qquad \text{flag if } |M_i|>3.5$$

## 🐍 Library Usage Example

```python
import numpy as np
from scipy import stats
x = np.array([10, 11, 12, 11, 10, 95])
q1, q3 = np.percentile(x, [25, 75])
print(q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1))
print(stats.zscore(x).round(2))
print(stats.median_abs_deviation(x))
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). Three outliers are injected into otherwise normal response times, then detected three ways.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Change the fence multiplier to 3.0 and see what is flagged
2. Apply winsorizing with `scipy.stats.mstats.winsorize`
3. Explain why a Z-score can miss outliers in tiny samples

## ✅ Key Takeaways

- IQR is robust to extreme values
- Z-score needs approximately normal data
- Always investigate before deleting an outlier

---
[← Day-04](../Day-04/README.md) | [Back to workbook](../README.md) | [Day-06 →](../Day-06/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.
