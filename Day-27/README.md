# Day 27 — Density-Based Clustering — DBSCAN ($\epsilon$, `MinPts`, Core/Border/Noise Points)

**Date:** 2025-07-27 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Classify points as core, border or noise
- Tune eps with a k-distance plot idea
- Cluster non-spherical shapes

## 📖 Concept Overview

DBSCAN grows clusters from dense regions. A core point has at least MinPts neighbours within radius eps; border points sit within eps of a core point; everything else is noise. It finds arbitrary shapes and needs no k.

## 🧮 Key Formulas

$$N_\varepsilon(p)=\{q: d(p,q)\le\varepsilon\}$$

**Core:** $|N_\varepsilon(p)|\ge \text{MinPts}$ **Border:** not core but in a core point's neighbourhood **Noise:** neither

Rule of thumb: $\text{MinPts}\ge d+1$ (often $2d$); choose $\varepsilon$ at the knee of the sorted k-distance curve.

## 🐍 Library Usage Example

```python
import numpy as np
from sklearn.cluster import DBSCAN
X = np.array([[0, 0], [0, .1], [.1, 0], [5, 5], [5, 5.1], [9, 9]])
db = DBSCAN(eps=0.5, min_samples=2).fit(X)
print(db.labels_)                 # -1 means noise
print(db.core_sample_indices_)
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). Moons plus uniform noise points demonstrate what K-Means cannot do: arbitrary shapes and explicit outliers.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Increase min_samples to 10 and see more noise
2. Run K-Means on the moons and compare
3. Use the k-distance percentiles to pick a new eps

## ✅ Key Takeaways

- Noise is labelled -1
- eps too small shatters clusters, too large merges them
- DBSCAN struggles with varying density

---
[← Day-26](../Day-26/README.md) | [Back to workbook](../README.md) | [Day-28 →](../Day-28/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.
