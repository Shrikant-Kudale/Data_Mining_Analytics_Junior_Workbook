# Day 11 — Dimensionality Reduction Intuition — Variance Threshold & PCA Basics (`sklearn.decomposition`)

**Date:** 2025-07-11 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Drop near-constant features with VarianceThreshold
- Interpret explained variance ratios
- Choose the number of components for 90% variance

## 📖 Concept Overview

High-dimensional data is slow and noisy. Feature selection removes useless columns, while PCA builds new uncorrelated axes that capture the most variance. Always standardise before PCA.

## 🧮 Key Formulas

$$\text{Cov}=\frac{1}{n-1}X^\top X \qquad \text{Cov}\,v_i=\lambda_i v_i$$

$$\text{Explained ratio}_i=\frac{\lambda_i}{\sum_j\lambda_j} \qquad Z=XW_k$$

## 🐍 Library Usage Example

```python
import numpy as np
from sklearn.decomposition import PCA
X = np.random.default_rng(0).normal(size=(50, 3))
X[:, 2] = X[:, 0] * 2 + 0.1
p = PCA(n_components=2).fit(X)
print(p.explained_variance_ratio_.round(3))
print(p.components_.round(2))
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). Height, weight and shoe size are strongly correlated, so one or two components carry almost all information.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Change the 90% target to 95%
2. Run PCA without standardising and compare
3. Plot the cumulative variance curve

## ✅ Key Takeaways

- Low-variance features carry little signal
- PCA components are orthogonal
- Scale features before PCA

---
[← Day-10](../Day-10/README.md) | [Back to workbook](../README.md) | [Day-12 →](../Day-12/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.
