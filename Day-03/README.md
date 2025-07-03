# Day 03 — Descriptive Statistics — Mean, Median, Mode, Variance, Skewness & Kurtosis (`pandas`)

**Date:** 2025-07-03 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Compute central tendency and spread with pandas
- Interpret skewness and kurtosis
- Cross-check pandas against scipy.stats

## 📖 Concept Overview

Descriptive statistics summarise a dataset in a few numbers. Comparing mean and median reveals skew, while kurtosis tells you how heavy the tails are. pandas computes bias-corrected versions of skewness and kurtosis by default.

## 🧮 Key Formulas

$$\bar{x}=\frac1n\sum x_i \qquad s^2=\frac{1}{n-1}\sum (x_i-\bar{x})^2$$

$$\text{Skewness}=\frac{\frac1n\sum (x_i-\bar{x})^3}{\sigma^3} \qquad \text{Excess kurtosis}=\frac{\frac1n\sum (x_i-\bar{x})^4}{\sigma^4}-3$$

Right skew: mean > median. Left skew: mean < median.

## 🐍 Library Usage Example

```python
import pandas as pd
from scipy import stats
s = pd.Series([2, 3, 3, 4, 5, 40])
print(s.mean(), s.median(), s.mode()[0])
print(s.var(), s.skew(), s.kurt())
print(stats.skew(s, bias=False))
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). A lognormal salary column is strongly right-skewed while exam scores are roughly symmetric.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Generate a left-skewed sample and verify mean < median
2. Compute the IQR of both columns
3. Explain why variance uses n-1

## ✅ Key Takeaways

- Mean is sensitive to outliers; median is robust
- Skewness measures asymmetry
- pandas `.kurt()` returns excess kurtosis

---
[← Day-02](../Day-02/README.md) | [Back to workbook](../README.md) | [Day-04 →](../Day-04/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.

> Revision note 7: Clarified the learning objectives and tightened the wording.
