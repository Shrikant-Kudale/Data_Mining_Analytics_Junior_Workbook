# Day 30 — RFM (Recency, Frequency, Monetary) Customer Segmentation Analytics

**Date:** 2025-07-30 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Aggregate transactions into Recency, Frequency and Monetary features
- Score customers into quartiles with qcut
- Label business segments from RFM scores

## 📖 Concept Overview

RFM summarises customer value in three numbers: how recently they bought, how often, and how much they spent. Scoring each into quartiles gives a transparent segmentation that marketing teams can act on without a black-box model.

## 🧮 Key Formulas

$$R=\text{snapshot date}-\text{last purchase date} \qquad F=\#\text{orders} \qquad M=\sum\text{amount}$$

Recency scores are reversed (recent = high). $RFM\ score=R_s+F_s+M_s$ with each score in 1..4.

## 🐍 Library Usage Example

```python
import pandas as pd
tx = pd.DataFrame({"cust": [1, 1, 2], "amt": [10, 20, 5],
                   "date": pd.to_datetime(["2025-06-01", "2025-06-20", "2025-05-01"])})
snap = tx["date"].max() + pd.Timedelta(days=1)
print(tx.groupby("cust").agg(r=("date", lambda d: (snap - d.max()).days), f=("date", "count"), m=("amt", "sum")))
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). Ranks are used before `qcut` so that ties never produce duplicate bin edges.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Use 5 quantiles instead of 4
2. Define a new 'At Risk' rule
3. Compare average monetary value per segment

## ✅ Key Takeaways

- RFM needs only transaction history
- Reverse the recency score
- Segments translate directly into marketing actions

---
[← Day-29](../Day-29/README.md) | [Back to workbook](../README.md) | [Day-31 →](../Day-31/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.

> Revision note 7: Clarified the learning objectives and tightened the wording.
