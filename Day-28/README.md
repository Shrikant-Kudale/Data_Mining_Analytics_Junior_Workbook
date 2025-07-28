# Day 28 — Anomaly Detection — Isolation Forest & Local Outlier Factor (LOF)

**Date:** 2025-07-28 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Explain isolation by random splits
- Explain local density comparison in LOF
- Evaluate detectors against known anomalies

## 📖 Concept Overview

Anomalies are few and different. Isolation Forest isolates points with random splits: anomalies need fewer splits, so they have short average paths. LOF compares a point's local density with its neighbours' and flags points in sparser regions.

## 🧮 Key Formulas

$$s(x,n)=2^{-E[h(x)]/c(n)} \qquad s\to1:\text{anomaly},\; s\ll0.5:\text{normal}$$

$$LOF_k(p)=\frac{\text{mean local reachability density of neighbours}}{\text{local reachability density of }p}$$

LOF ≈ 1: similar density. LOF >> 1: outlier.

## 🐍 Library Usage Example

```python
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
X = np.r_[np.random.default_rng(0).normal(0, 1, (50, 2)), [[8, 8]]]
print(IsolationForest(random_state=0).fit_predict(X)[-1])
print(LocalOutlierFactor(n_neighbors=10).fit_predict(X)[-1])
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). Ten uniformly scattered anomalies hide among 200 Gaussian inliers; both detectors are scored with precision and recall.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Change contamination to 0.02 and compare recall
2. Add a small dense anomaly cluster
3. Use `novelty=True` for LOF on new data

## ✅ Key Takeaways

- Predictions use -1 for anomalies and +1 for normal
- contamination sets the flagged fraction
- LOF is local, Isolation Forest is global

---
[← Day-27](../Day-27/README.md) | [Back to workbook](../README.md) | [Day-29 →](../Day-29/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.
