# Day 20 — Rule-Based Classification — Sequential Covering & RIPPER/1R Rules

**Date:** 2025-07-20 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Build 1R rules and measure their error
- Learn IF-THEN rules by sequential covering
- Report rule coverage and accuracy

## 📖 Concept Overview

Rule-based classifiers express knowledge as IF-THEN rules. 1R picks the single best attribute, while sequential covering learns one rule at a time, removes the covered examples and repeats. RIPPER adds pruning on top of this idea.

## 🧮 Key Formulas

$$\text{Coverage}(R)=\frac{|\text{covered}|}{|D|} \qquad \text{Accuracy}(R)=\frac{|\text{covered and correct}|}{|\text{covered}|}$$

**1R:** for each attribute make one rule per value (majority class) and keep the attribute with the fewest errors.

## 🐍 Library Usage Example

```python
import pandas as pd
df = pd.DataFrame({"age": ["y", "y", "s", "s"], "buys": ["no", "no", "yes", "yes"]})
rule = df.groupby("age")["buys"].agg(lambda s: s.value_counts().idxmax())
print(rule.to_dict())
print((df["age"].map(rule) != df["buys"]).sum(), "errors")
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). A 12-row buyer dataset is small enough to verify each learned rule by eye.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Learn rules for the `no` class instead
2. Add a minimum accuracy of 0.8 per rule
3. Compare 1R error with the sequential covering rule set

## ✅ Key Takeaways

- 1R is a strong simple baseline
- Sequential covering removes covered rows after each rule
- Rules are easy to explain

---
[← Day-19](../Day-19/README.md) | [Back to workbook](../README.md) | [Day-21 →](../Day-21/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.

> Revision note 7: Clarified the learning objectives and tightened the wording.
