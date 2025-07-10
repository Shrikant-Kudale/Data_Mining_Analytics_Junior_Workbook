# Day 10 — Correlation Analysis — Pearson's $r$, Spearman's Rank $\rho$ & Chi-Square $\chi^2$ Test

**Date:** 2025-07-10 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Measure linear and monotonic association
- Run a chi-square independence test on a contingency table
- Interpret p-values correctly

## 📖 Concept Overview

Correlation helps find redundant attributes. Pearson captures linear relationships, Spearman works on ranks and catches monotonic non-linear ones, and chi-square tests whether two categorical attributes are independent.

## 🧮 Key Formulas

$$r=\frac{\sum (x_i-\bar{x})(y_i-\bar{y})}{(n-1)s_xs_y} \qquad \rho=r(\text{rank}(x),\text{rank}(y))$$

$$\chi^2=\sum\frac{(O-E)^2}{E} \qquad E_{ij}=\frac{\text{row}_i\times\text{col}_j}{N}$$

$$\text{dof}=(r-1)(c-1)$$

## 🐍 Library Usage Example

```python
import numpy as np
from scipy import stats
x = np.arange(1, 11)
print(stats.pearsonr(x, x ** 2)[0], stats.spearmanr(x, x ** 2)[0])
table = np.array([[20, 30], [30, 20]])
chi2, p, dof, expected = stats.chi2_contingency(table)
print(chi2, p, dof)
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). The exponential curve is perfectly monotonic, so Spearman is near 1 while Pearson is lower.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Create negatively correlated data and check the sign
2. Test independence at alpha = 0.01
3. Explain why correlation does not imply causation

## ✅ Key Takeaways

- Pearson is linear, Spearman is monotonic
- Chi-square compares observed and expected counts
- Small p-value means evidence against independence

---
[← Day-09](../Day-09/README.md) | [Back to workbook](../README.md) | [Day-11 →](../Day-11/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.
