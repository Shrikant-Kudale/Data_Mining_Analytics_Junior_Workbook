# Day 23 — Handling Imbalanced Datasets — Undersampling, Oversampling & Class Weights

**Date:** 2025-07-23 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Explain why accuracy fails on rare classes
- Apply random under- and oversampling with sklearn.utils
- Use class_weight to re-balance the loss

## 📖 Concept Overview

When one class is rare, models learn to ignore it. You can resample the training data, or keep the data and make mistakes on the rare class more costly with class weights. Resampling must happen on the training split only.

## 🧮 Key Formulas

$$w_c=\frac{N}{K\cdot n_c} \qquad (\text{sklearn `balanced` weights})$$

Imbalance ratio $=\dfrac{n_{majority}}{n_{minority}}$

## 🐍 Library Usage Example

```python
import numpy as np
from sklearn.utils import resample
y = np.array([0] * 95 + [1] * 5)
minority = np.where(y == 1)[0]
print(resample(minority, replace=True, n_samples=95, random_state=0)[:5])
from sklearn.linear_model import LogisticRegression
print(LogisticRegression(class_weight="balanced"))
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). Compare baseline, class-weighted, undersampled and oversampled models on the same untouched test set.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Try a 99:1 imbalance
2. Combine moderate under- and oversampling
3. Report ROC-AUC alongside F1

## ✅ Key Takeaways

- Never resample the test set
- Class weights avoid discarding data
- Judge with recall, precision and F1, not accuracy

---
[← Day-22](../Day-22/README.md) | [Back to workbook](../README.md) | [Day-24 →](../Day-24/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.
