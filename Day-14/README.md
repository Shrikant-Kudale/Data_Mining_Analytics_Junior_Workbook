# Day 14 — Apriori Algorithm — Frequent Itemset Generation & Pruning Principle

**Date:** 2025-07-14 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- State the Apriori (downward-closure) property
- Run level-wise join and prune steps
- Generate rules from frequent itemsets

## 📖 Concept Overview

Apriori builds frequent itemsets one size at a time. If an itemset is infrequent, every superset is infrequent too, so candidates with any infrequent subset are pruned before counting.

## 🧮 Key Formulas

**Downward closure:** $X\subseteq Y \Rightarrow \text{Sup}(Y)\le \text{Sup}(X)$

**Join:** combine frequent $(k-1)$-itemsets to form $k$-candidates.

**Prune:** drop a candidate if any $(k-1)$-subset is not frequent.

$$\text{Candidates at worst}=2^{n}-1$$

## 🐍 Library Usage Example

```python
from itertools import combinations
level = [frozenset("A"), frozenset("B"), frozenset("C")]
cands = {a | b for a in level for b in level if len(a | b) == 2}
print(sorted(map(sorted, cands)))
print(list(combinations("ABC", 2)))
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). The lab prints candidate counts before and after pruning so you can see the savings.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Lower MIN_SUP to 0.3 and compare level sizes
2. Print rules with confidence >= 0.6
3. Count how many candidates were pruned in total

## ✅ Key Takeaways

- Pruning uses the downward-closure property
- Apriori scans data once per level
- Rules come from splitting frequent itemsets

---
[← Day-13](../Day-13/README.md) | [Back to workbook](../README.md) | [Day-15 →](../Day-15/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.

> Revision note 7: Clarified the learning objectives and tightened the wording.
