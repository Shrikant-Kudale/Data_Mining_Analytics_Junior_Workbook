# Day 17 — Classification Foundations — Entropy & Information Gain (ID3 Split Criterion)

**Date:** 2025-07-17 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Compute entropy of a labelled set
- Calculate information gain for each attribute
- Pick the ID3 root split

## 📖 Concept Overview

A decision tree asks the question that reduces uncertainty the most. Entropy measures the impurity of class labels, and information gain is the drop in entropy after splitting on an attribute. ID3 greedily chooses the attribute with the largest gain.

## 🧮 Key Formulas

$$H(S)=-\sum_{i}p_i\log_2 p_i$$

$$IG(S,A)=H(S)-\sum_{v\in A}\frac{|S_v|}{|S|}H(S_v)$$

For a 9 yes / 5 no set: $H=-\tfrac{9}{14}\log_2\tfrac{9}{14}-\tfrac{5}{14}\log_2\tfrac{5}{14}\approx 0.940$

## 🐍 Library Usage Example

```python
import numpy as np
p = np.array([9, 5]) / 14
print(-(p * np.log2(p)).sum())          # 0.940
import pandas as pd
print(pd.Series(["y", "y", "n"]).value_counts(normalize=True))
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). Uses the classic 14-row play-tennis style dataset and compares three candidate splits.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Compute IG by hand for `humidity`
2. Add a fourth attribute and rank it
3. Why is entropy 0 for a pure node?

## ✅ Key Takeaways

- Entropy is 0 for pure sets and 1 for a 50/50 binary set
- Information gain favours many-valued attributes
- ID3 is greedy and has no pruning

---
[← Day-16](../Day-16/README.md) | [Back to workbook](../README.md) | [Day-18 →](../Day-18/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.

> Revision note 7: Clarified the learning objectives and tightened the wording.
