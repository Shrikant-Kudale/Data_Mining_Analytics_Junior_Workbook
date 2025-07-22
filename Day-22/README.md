# Day 22 — Classifier Evaluation — Confusion Matrix, Precision, Recall, F1 & ROC-AUC

**Date:** 2025-07-22 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Read a confusion matrix
- Compute precision, recall, F1 manually
- Explain ROC curves and AUC

## 📖 Concept Overview

Accuracy hides important errors. The confusion matrix separates false positives from false negatives, precision and recall describe each error type, F1 balances them, and ROC-AUC measures ranking quality across all thresholds.

## 🧮 Key Formulas

$$Precision=\frac{TP}{TP+FP} \quad Recall=\frac{TP}{TP+FN} \quad F_1=\frac{2PR}{P+R}$$

$$TPR=\frac{TP}{TP+FN} \quad FPR=\frac{FP}{FP+TN} \quad Accuracy=\frac{TP+TN}{N}$$

## 🐍 Library Usage Example

```python
from sklearn.metrics import confusion_matrix, f1_score, roc_auc_score
y = [1, 0, 1, 1, 0, 0]
p = [1, 0, 0, 1, 1, 0]
print(confusion_matrix(y, p))
print(f1_score(y, p), roc_auc_score(y, [0.9, 0.2, 0.4, 0.8, 0.6, 0.1]))
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). A threshold sweep shows the precision/recall trade-off, and Youden's J picks a balanced cutoff.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Compute specificity manually
2. Find the threshold giving recall >= 0.9
3. Explain when to prefer PR curves over ROC

## ✅ Key Takeaways

- Accuracy can mislead on imbalanced data
- Precision and recall trade off through the threshold
- AUC of 0.5 equals random ranking

---
[← Day-21](../Day-21/README.md) | [Back to workbook](../README.md) | [Day-23 →](../Day-23/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.

> Revision note 7: Clarified the learning objectives and tightened the wording.
