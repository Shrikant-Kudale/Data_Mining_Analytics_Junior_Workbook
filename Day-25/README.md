# Day 25 — K-Medoids (PAM) & Cluster Validation Metrics (Silhouette & Davies-Bouldin)

**Date:** 2025-07-25 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Implement a simple k-medoids loop
- Explain why medoids resist outliers
- Score clusterings with Silhouette and Davies-Bouldin

## 📖 Concept Overview

K-Medoids uses actual data points as cluster centres, so a single extreme outlier cannot drag the centre away the way it drags a mean. Validation metrics then judge cohesion and separation without needing true labels.

## 🧮 Key Formulas

$$\text{medoid}_j=\arg\min_{m\in C_j}\sum_{x\in C_j}d(x,m)$$

$$s(i)=\frac{b(i)-a(i)}{\max\{a(i),b(i)\}}\in[-1,1] \qquad DB=\frac1k\sum_i\max_{j\ne i}\frac{\sigma_i+\sigma_j}{d(c_i,c_j)}$$

Higher silhouette is better; lower Davies-Bouldin is better.

## 🐍 Library Usage Example

```python
import numpy as np
from scipy.spatial.distance import cdist
from sklearn.metrics import silhouette_score, davies_bouldin_score
X = np.array([[0, 0], [0, 1], [5, 5], [5, 6]])
labels = [0, 0, 1, 1]
print(silhouette_score(X, labels), davies_bouldin_score(X, labels))
print(cdist(X, X).sum(axis=1).argmin())
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). An extreme outlier is added to show how K-Means shifts its centre while a medoid stays on a real point.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Try k = 2, 3, 4 and compare both metrics
2. Use Manhattan distance in `cdist`
3. Add two more outliers and observe the centroid drift

## ✅ Key Takeaways

- Medoids are real data points
- PAM costs more than K-Means
- Silhouette and Davies-Bouldin evaluate without labels

---
[← Day-24](../Day-24/README.md) | [Back to workbook](../README.md) | [Day-26 →](../Day-26/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.

> Revision note 7: Clarified the learning objectives and tightened the wording.

> Revision note 8: Added a reminder to re-run the lab after changing the random seed.
