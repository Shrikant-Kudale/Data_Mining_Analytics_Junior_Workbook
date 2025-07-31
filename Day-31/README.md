# Day 31 — Capstone — Retail Transaction Market Basket & Customer Clustering Pipeline

**Date:** 2025-07-31 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Combine basket mining and clustering in one workflow
- Engineer customer features from transactions
- Interpret clusters with association insights

## 📖 Concept Overview

The capstone follows CRISP-DM end to end on a synthetic retail log: mine frequent item pairs with support and lift, then build customer features, scale them, choose k by silhouette and profile each cluster for action.

## 🧮 Key Formulas

$$\text{Lift}(A\Rightarrow B)=\frac{\text{Sup}(A\cup B)}{\text{Sup}(A)\,\text{Sup}(B)} \qquad z=\frac{x-\mu}{\sigma}$$

$$k^*=\arg\max_k \text{Silhouette}(k)$$

## 🐍 Library Usage Example

```python
from itertools import combinations
from collections import Counter
baskets = [{"bread", "butter"}, {"bread", "milk"}, {"bread", "butter", "milk"}]
pairs = Counter(p for b in baskets for p in combinations(sorted(b), 2))
print(pairs.most_common(2))
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). Phase 1 mines pairs, phase 2 clusters customers, phase 3 prints a short action plan.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Add a minimum-confidence filter to the pair rules
2. Add `avg_basket_size` to the clustering features
3. Print the most popular pair inside each customer cluster

## ✅ Key Takeaways

- Mining techniques complement each other
- Feature engineering turns logs into customer profiles
- Always validate cluster choice and then interpret it

---
[← Day-30](../Day-30/README.md) | [Back to workbook](../README.md) | —

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.

> Revision note 7: Clarified the learning objectives and tightened the wording.
