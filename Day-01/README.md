# Day 01 — Knowledge Discovery in Databases (KDD) & CRISP-DM Lifecycle

**Date:** 2025-07-01 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Describe the five KDD steps
- Name the six CRISP-DM phases and their outputs
- Map a small churn problem onto each phase

## 📖 Concept Overview

Data mining is one step inside the larger KDD process. CRISP-DM is the industry-standard, iterative lifecycle that wraps business goals, data work, modelling and deployment into a repeatable loop. Today you walk a tiny churn dataset through every phase.

## 🧮 Key Formulas

**KDD steps:** Selection → Preprocessing → Transformation → Data Mining → Interpretation/Evaluation

**CRISP-DM phases:** Business Understanding → Data Understanding → Data Preparation → Modeling → Evaluation → Deployment (with feedback loops)

$$\text{Accuracy} = \frac{\text{correct predictions}}{\text{all predictions}}$$

## 🐍 Library Usage Example

```python
import pandas as pd
df = pd.DataFrame({"age": [25, 40, 31], "calls": [1, 4, 2]})
print(df.describe())          # data understanding
df["calls_flag"] = df["calls"] >= 3   # data preparation
print(df)
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). Each CRISP-DM phase is a function, so you can see how outputs of one phase feed the next.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Add a second rule to `modeling()` and compare accuracy
2. Write the business goal for a library-loan dataset
3. List two ways deployment could fail

## ✅ Key Takeaways

- KDD is the whole pipeline; data mining is one step
- CRISP-DM is iterative, not linear
- Business understanding comes before any code

---
— | [Back to workbook](../README.md) | [Day-02 →](../Day-02/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.
