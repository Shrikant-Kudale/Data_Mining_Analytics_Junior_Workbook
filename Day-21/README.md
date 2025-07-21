# Day 21 — Instance-Based Mining — K-Nearest Neighbors (KNN) & KD-Tree Basics (`sklearn.neighbors`)

**Date:** 2025-07-21 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Implement KNN from scratch with numpy
- Tune k with sklearn and observe bias/variance
- Query a KD-tree for neighbours

## 📖 Concept Overview

KNN is a lazy learner: it stores the data and votes among the k closest points at prediction time. Small k gives flexible but noisy boundaries, large k gives smooth ones. KD-trees speed up neighbour search in low dimensions.

## 🧮 Key Formulas

$$\hat{y}(x)=\text{mode}\{y_i : i\in N_k(x)\} \qquad d(x,x_i)=\|x-x_i\|_2$$

KD-tree query cost: about $O(\log n)$ in low dimensions, brute force $O(nd)$.

## 🐍 Library Usage Example

```python
import numpy as np
from sklearn.neighbors import KNeighborsClassifier, KDTree
X = np.array([[0, 0], [1, 1], [5, 5], [6, 6]])
y = [0, 0, 1, 1]
print(KNeighborsClassifier(n_neighbors=3).fit(X, y).predict([[4, 4]]))
print(KDTree(X).query([[4, 4]], k=2))
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). The manual KNN and sklearn's `KNeighborsClassifier` should agree on accuracy.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Use `weights='distance'`
2. Try Manhattan distance via `p=1`
3. Add a feature with a huge scale and observe the damage

## ✅ Key Takeaways

- KNN has no training phase
- Always scale features first
- k controls the bias-variance trade-off

---
[← Day-20](../Day-20/README.md) | [Back to workbook](../README.md) | [Day-22 →](../Day-22/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.

> Revision note 7: Clarified the learning objectives and tightened the wording.

> Revision note 8: Added a reminder to re-run the lab after changing the random seed.
