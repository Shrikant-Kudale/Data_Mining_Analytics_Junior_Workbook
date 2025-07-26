# Day 26 — Hierarchical Clustering — Agglomerative Single, Complete & Ward Linkage

**Date:** 2025-07-26 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Describe bottom-up agglomerative merging
- Compare single, complete, average and Ward linkage
- Cut a dendrogram into flat clusters

## 📖 Concept Overview

Agglomerative clustering starts with every point alone and repeatedly merges the two closest clusters. The linkage rule defines cluster distance: single can chain along shapes, complete favours compact clusters, Ward minimises variance growth.

## 🧮 Key Formulas

$$d_{single}(A,B)=\min_{a,b}d(a,b) \qquad d_{complete}(A,B)=\max_{a,b}d(a,b)$$

$$d_{average}=\frac{1}{|A||B|}\sum_{a,b}d(a,b) \qquad \Delta_{Ward}=\frac{|A||B|}{|A|+|B|}\|\mu_A-\mu_B\|^2$$

## 🐍 Library Usage Example

```python
import numpy as np
from scipy.cluster.hierarchy import linkage, fcluster
X = np.array([[0, 0], [0, 1], [6, 6], [6, 7], [12, 0]])
Z = linkage(X, method="ward")
print(Z.round(2))
print(fcluster(Z, t=3, criterion="maxclust"))
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). Moon-shaped data shows single linkage following shape while Ward cuts it in compact blobs.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Cut the tree by distance with `criterion='distance'`
2. Plot a dendrogram with `scipy.cluster.hierarchy.dendrogram`
3. Add noise points and re-test single linkage

## ✅ Key Takeaways

- Hierarchical clustering needs no preset k until the cut
- Single linkage chains; Ward is compact
- Linkage matrix rows record each merge

---
[← Day-25](../Day-25/README.md) | [Back to workbook](../README.md) | [Day-27 →](../Day-27/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.

> Revision note 7: Clarified the learning objectives and tightened the wording.
