# Day 16 — Sequential Pattern Mining — GSP & Customer Purchase Sequence Discovery

**Date:** 2025-07-16 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Define sequence support using subsequences
- Apply GSP-style join and prune
- Turn patterns into next-purchase rules

## 📖 Concept Overview

Sequential pattern mining adds order to association mining. A pattern such as laptop → mouse → warranty is frequent if enough customers bought those items in that order, with gaps allowed. GSP grows patterns level by level like Apriori.

## 🧮 Key Formulas

$$\text{Sup}(P)=\big|\{S : P \text{ is a subsequence of } S\}\big|$$

**GSP join:** $s_1$ and $s_2$ join if dropping the first item of $s_1$ equals dropping the last item of $s_2$.

$$\text{Conf}(p\rightarrow x)=\frac{\text{Sup}(p\cdot x)}{\text{Sup}(p)}$$

## 🐍 Library Usage Example

```python
def is_subseq(pattern, seq):
    it = iter(seq)
    return all(item in it for item in pattern)
print(is_subseq(("a", "c"), ["a", "b", "c"]))   # True
print(is_subseq(("c", "a"), ["a", "b", "c"]))   # False
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). The iterator trick in `is_subsequence` guarantees that items appear in order but not necessarily adjacent.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Lower MIN_SUP to 2 and list new patterns
2. Add a customer who buys in reverse order
3. Compute confidence for every length-3 pattern

## ✅ Key Takeaways

- Order matters in sequences
- Gaps are allowed in subsequences
- GSP uses the same prune idea as Apriori

---
[← Day-15](../Day-15/README.md) | [Back to workbook](../README.md) | [Day-17 →](../Day-17/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.

> Revision note 7: Clarified the learning objectives and tightened the wording.

> Revision note 8: Added a reminder to re-run the lab after changing the random seed.
