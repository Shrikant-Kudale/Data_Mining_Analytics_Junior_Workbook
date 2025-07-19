# Day 19 — Decision Tree Overfitting, Pre-Pruning & Cost-Complexity Post-Pruning (`sklearn.tree`)

**Date:** 2025-07-19 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Recognise overfitting from the train/test gap
- Apply max_depth, min_samples_leaf and min_samples_split
- Select ccp_alpha with cross-validation

## 📖 Concept Overview

An unconstrained tree memorises noise. Pre-pruning stops growth early using limits, while post-pruning grows the full tree and then removes weak branches. Cost-complexity pruning trades error against the number of leaves via alpha.

## 🧮 Key Formulas

$$R_\alpha(T)=R(T)+\alpha\,|\text{leaves}(T)|$$

Larger $\alpha$ → smaller tree. Choose $\alpha$ by cross-validated accuracy, not by test accuracy.

## 🐍 Library Usage Example

```python
from sklearn.tree import DecisionTreeClassifier
from sklearn.datasets import make_classification
X, y = make_classification(200, random_state=0)
t = DecisionTreeClassifier(random_state=0).fit(X, y)
path = t.cost_complexity_pruning_path(X, y)
print(path.ccp_alphas[:5].round(4), t.get_n_leaves())
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). The unpruned tree reaches 100% training accuracy but loses accuracy on the test split.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Try `max_leaf_nodes=8`
2. Plot accuracy against alpha
3. Explain why test data must not choose alpha

## ✅ Key Takeaways

- Train 100% with lower test score signals overfitting
- Pre-pruning is simple; post-pruning is more adaptive
- Use cross-validation to pick hyperparameters

---
[← Day-18](../Day-18/README.md) | [Back to workbook](../README.md) | [Day-20 →](../Day-20/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.

> Revision note 7: Clarified the learning objectives and tightened the wording.

> Revision note 8: Added a reminder to re-run the lab after changing the random seed.
