# Day 29 — Web & Text Mining Basics — TF-IDF Document Term Matrices (`sklearn.feature_extraction`)

**Date:** 2025-07-29 | **Level:** Junior / Undergraduate | **Files:** `mining_lab.py`, `metadata.json`

## 🎯 Learning Objectives

- Build a document-term matrix
- Compute TF-IDF by hand and verify with sklearn
- Rank documents by cosine similarity to a query

## 📖 Concept Overview

Text must become numbers before mining. A document-term matrix counts words per document, and TF-IDF reweights counts so words that are frequent in one document but rare overall become the most informative.

## 🧮 Key Formulas

$$tf(t,d)=\text{count of }t\text{ in }d \qquad idf(t)=\ln\frac{1+n}{1+df(t)}+1$$

$$tfidf(t,d)=tf(t,d)\cdot idf(t) \quad(\text{then L2-normalise each row})$$

$$\text{cosine}(q,d)=\frac{q\cdot d}{\|q\|\|d\|}$$

## 🐍 Library Usage Example

```python
from sklearn.feature_extraction.text import TfidfVectorizer
docs = ["data mining finds patterns", "mining gold is hard", "data patterns matter"]
v = TfidfVectorizer(stop_words="english")
M = v.fit_transform(docs)
print(v.get_feature_names_out(), M.shape)
```

## 🧪 Lab Walkthrough

`mining_lab.py` is a standalone script with synthetic data built inline (no downloads needed). The manual calculation uses sklearn's smoothed IDF formula, so `np.allclose` confirms the two match.

```bash
pip install numpy pandas scipy scikit-learn
python mining_lab.py
```

## ✍️ Practice Exercises

1. Add bigrams with `ngram_range=(1, 2)`
2. Search with a different query
3. Drop terms with `min_df=2` and see the matrix shrink

## ✅ Key Takeaways

- TF-IDF down-weights common words
- Rows are L2-normalised, so dot product equals cosine similarity
- Stop-word removal shrinks the vocabulary

---
[← Day-28](../Day-28/README.md) | [Back to workbook](../README.md) | [Day-30 →](../Day-30/README.md)

> Revision note 1: Clarified the learning objectives and tightened the wording.

> Revision note 2: Added a reminder to re-run the lab after changing the random seed.

> Revision note 3: Reviewed formulas and verified notation against course notes.

> Revision note 4: Added a suggestion to compare results with a library implementation.

> Revision note 5: Polished the practice exercises and key takeaways.

> Revision note 6: Re-read the lab output and added interpretation hints.
