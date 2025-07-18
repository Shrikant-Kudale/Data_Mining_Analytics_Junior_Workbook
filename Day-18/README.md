# Day 18 — Gini Impurity & Gain Ratio (CART & C4.5 Decision Tree Splitting)

**Date:** 2025-07-18 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Compute Gini impurity and Gini gain
- Compute split information and gain ratio
- Explain why gain ratio penalises ID-like attributes

## 📖 Concept Overview

CART splits with Gini impurity, a cheaper cousin of entropy. C4.5 fixes information gain's bias toward many-valued attributes by dividing by split information. An ID column has perfect gain but a very low gain ratio.

## 🧮 Key Formulas

$$Gini(S)=1-\sum_i p_i^2 \qquad Gini_{split}=\sum_v\frac{|S_v|}{|S|}Gini(S_v)$$

$$SplitInfo(S,A)=-\sum_v\frac{|S_v|}{|S|}\log_2\frac{|S_v|}{|S|} \qquad GainRatio=\frac{IG(S,A)}{SplitInfo(S,A)}$$

## 🐍 Library Usage Example

```python
import numpy as np
p = np.array([0.5, 0.5])
print(1 - (p ** 2).sum())               # 0.5, worst binary case
from sklearn.tree import DecisionTreeClassifier
t = DecisionTreeClassifier(criterion="gini", max_depth=1).fit([[0], [1], [2], [3]], [0, 0, 1, 1])
print(t.tree_.threshold[0])
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). A unique `day_id` column is added on purpose: its information gain is maximal but its gain ratio collapses.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Compute Gini by hand for `windy`
2. Switch sklearn to `criterion='entropy'` and compare trees
3. Remove `day_id` and re-rank

## ✅ Key Takeaways

- Gini ranges 0 to 0.5 for binary classes
- Gain ratio fixes the many-valued bias
- CART builds binary splits

---
[← Day-17](../Day-17/README.md) | [Back to workbook](../README.md) | [Day-19 →](../Day-19/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.
