# Day 24 — Partitioning Clustering — K-Means Algorithm & Elbow Method (`sklearn.cluster`)

**Date:** 2025-07-24 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Describe the assign/update loop of K-Means
- Choose k with the elbow and silhouette
- Interpret cluster centres

## 📖 Concept Overview

K-Means alternates between assigning points to the nearest centroid and moving each centroid to the mean of its points until nothing changes. It minimises within-cluster sum of squares, so it prefers round, similarly sized clusters.

## 🧮 Key Formulas

$$J=\sum_{j=1}^{k}\sum_{x\in C_j}\|x-\mu_j\|^2 \qquad \mu_j=\frac1{|C_j|}\sum_{x\in C_j}x$$

**Elbow:** plot $J$ (inertia) against $k$ and look for the bend.

## 🐍 Library Usage Example

```python
import numpy as np
from sklearn.cluster import KMeans
X = np.array([[1, 1], [1.5, 2], [8, 8], [9, 9]])
km = KMeans(n_clusters=2, n_init=10, random_state=0).fit(X)
print(km.labels_, km.cluster_centers_, km.inertia_)
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). A manual assignment step is compared with the labels learned by sklearn's KMeans.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Run with `init='random'` and compare inertia
2. Cluster unscaled vs scaled data
3. Predict the cluster of a new point

## ✅ Key Takeaways

- K-Means needs k in advance
- Results depend on initialisation, so use `n_init`
- Scale features before clustering

---
[← Day-23](../Day-23/README.md) | [Back to workbook](../README.md) | [Day-25 →](../Day-25/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.
