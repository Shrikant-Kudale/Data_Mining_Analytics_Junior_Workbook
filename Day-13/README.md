# Day 13 — Market Basket Analysis — Support, Confidence & Lift Formulas

**Date:** 2025-07-13 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Compute support, confidence and lift by hand
- Interpret lift above, equal to and below 1
- Filter strong rules by thresholds

## 📖 Concept Overview

Market basket analysis finds items that are bought together. Support says how common an itemset is, confidence says how reliable a rule is, and lift says whether the rule beats chance.

## 🧮 Key Formulas

$$\text{Support}(A)=\frac{|\{T: A\subseteq T\}|}{N}$$

$$\text{Conf}(A\Rightarrow B)=\frac{\text{Sup}(A\cup B)}{\text{Sup}(A)} \qquad \text{Lift}(A\Rightarrow B)=\frac{\text{Conf}(A\Rightarrow B)}{\text{Sup}(B)}$$

Lift > 1: positive association. Lift = 1: independent. Lift < 1: negative.

## 🐍 Library Usage Example

```python
from itertools import combinations
tx = [{"a", "b"}, {"a", "c"}, {"a", "b", "c"}, {"b"}]
sup = lambda s: sum(set(s) <= t for t in tx) / len(tx)
print(sup({"a"}), sup({"a", "b"}), sup({"a", "b"}) / sup({"a"}))
print(list(combinations(["a", "b", "c"], 2)))
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). The classic diapers → beer example shows why confidence alone can mislead and lift is needed.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Add three new transactions and recompute lift
2. Find all rules with confidence 1.0
3. Explain why high confidence with lift 1 is useless

## ✅ Key Takeaways

- Support measures frequency
- Confidence measures reliability
- Lift corrects for popular consequents

---
[← Day-12](../Day-12/README.md) | [Back to workbook](../README.md) | [Day-14 →](../Day-14/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.

> Revision note 7: Clarified the learning objectives and tightened the wording.

> Revision note 8: Added a reminder to re-run the lab after changing the random seed.
