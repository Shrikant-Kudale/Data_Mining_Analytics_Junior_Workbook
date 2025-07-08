# Day 08 — Similarity & Dissimilarity Measures — Euclidean, Manhattan, Minkowski & Cosine

**Date:** 2025-07-08 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Implement four distance measures with numpy
- Verify results with scipy.spatial.distance
- Explain when cosine beats Euclidean

## 📖 Concept Overview

Clustering, KNN and recommendation all depend on a notion of closeness. Euclidean and Manhattan are special cases of Minkowski, while cosine looks only at direction and ignores magnitude.

## 🧮 Key Formulas

$$d_{Euc}=\sqrt{\sum (x_i-y_i)^2} \qquad d_{Man}=\sum |x_i-y_i|$$

$$d_{Mink}=\Big(\sum |x_i-y_i|^p\Big)^{1/p} \qquad \cos\theta=\frac{x\cdot y}{\|x\|\,\|y\|}$$

Cosine distance $=1-\cos\theta$.

## 🐍 Library Usage Example

```python
import numpy as np
from scipy.spatial import distance
a, b = np.array([1, 2, 3]), np.array([2, 4, 6])
print(distance.euclidean(a, b), distance.cityblock(a, b))
print(distance.minkowski(a, b, p=3), distance.cosine(a, b))
print(distance.squareform(distance.pdist([a, b])))
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). Vectors `a` and `b` point the same way, so their cosine distance is 0 even though Euclidean distance is large.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Add Chebyshev distance (`p→∞`)
2. Compute the distance matrix for 5 random points
3. Standardise `people` and recompute the distances

## ✅ Key Takeaways

- Euclidean and Manhattan are Minkowski with p=2 and p=1
- Cosine ignores magnitude
- Unscaled features let large units dominate

---
[← Day-07](../Day-07/README.md) | [Back to workbook](../README.md) | [Day-09 →](../Day-09/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.

> Revision note 7: Clarified the learning objectives and tightened the wording.
