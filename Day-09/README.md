# Day 09 — Binary & Set Similarity — Jaccard Coefficient & Hamming Distance

**Date:** 2025-07-09 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Compute Jaccard similarity on sets and binary vectors
- Contrast SMC with Jaccard for asymmetric binary data
- Calculate Hamming distance on vectors and strings

## 📖 Concept Overview

For sparse binary data such as shopping baskets or page likes, joint absences carry no information. Jaccard ignores 0-0 matches, SMC counts them, and Hamming counts positions that differ.

## 🧮 Key Formulas

$$J(A,B)=\frac{|A\cap B|}{|A\cup B|}=\frac{f_{11}}{f_{11}+f_{10}+f_{01}}$$

$$SMC=\frac{f_{11}+f_{00}}{f_{11}+f_{00}+f_{10}+f_{01}} \qquad d_{H}(x,y)=\sum [x_i\neq y_i]$$

## 🐍 Library Usage Example

```python
import numpy as np
from scipy.spatial import distance
a, b = np.array([1, 1, 0, 0, 1]), np.array([1, 0, 0, 1, 1])
print(distance.jaccard(a, b))      # distance = 1 - J
print(distance.hamming(a, b))      # fraction of differing positions
print(len({"x", "y"} & {"y", "z"}) / len({"x", "y"} | {"y", "z"}))
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). Alice and Bob share two of five distinct interests, so Jaccard is 0.4 while SMC looks inflated by shared zeros.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Compute the full Jaccard matrix for 4 users
2. Find two strings with Hamming distance 3
3. Explain why SMC is misleading for sparse data

## ✅ Key Takeaways

- Jaccard ignores 0-0 matches
- SMC rewards shared absences
- Hamming counts mismatching positions

---
[← Day-08](../Day-08/README.md) | [Back to workbook](../README.md) | [Day-10 →](../Day-10/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.

> Revision note 7: Clarified the learning objectives and tightened the wording.
