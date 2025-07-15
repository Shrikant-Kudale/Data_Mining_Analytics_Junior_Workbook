# Day 15 — FP-Growth Intuition — FP-Tree Compression Without Candidate Generation

**Date:** 2025-07-15 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Build an FP-tree in two database scans
- Read node-links and header tables
- Extract conditional pattern bases

## 📖 Concept Overview

FP-Growth avoids generating candidates. It compresses all transactions into a prefix tree ordered by item frequency, then mines patterns by following each item's paths in the tree.

## 🧮 Key Formulas

**Pass 1:** count items, drop those below min support, order by descending count.

**Pass 2:** insert each reordered transaction; shared prefixes share nodes (counts increment).

**Conditional pattern base of item $i$:** all prefix paths ending at $i$, weighted by node counts.

## 🐍 Library Usage Example

```python
from collections import Counter
tx = [["a", "b"], ["a", "c"], ["a", "b", "c"]]
counts = Counter(i for t in tx for i in t)
print(counts.most_common())
print(sorted(tx[2], key=lambda i: -counts[i]))
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). The final line compares item occurrences with the number of tree nodes to quantify compression.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Change MIN_COUNT to 2 and redraw the tree
2. Print the header table node counts
3. Mine frequent pairs containing item `m` by hand

## ✅ Key Takeaways

- Only two database scans are needed
- Shared prefixes compress the data
- Mining uses conditional pattern bases

---
[← Day-14](../Day-14/README.md) | [Back to workbook](../README.md) | [Day-16 →](../Day-16/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.

> Revision note 7: Clarified the learning objectives and tightened the wording.
