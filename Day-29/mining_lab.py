"""Day 29 - Text mining basics: TF-IDF document-term matrices."""
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

docs = [
    "Data mining discovers patterns in large data sets",
    "Association rules reveal products bought together in baskets",
    "Clustering groups similar customers without labels",
    "Decision trees classify customers using attribute splits",
    "Web mining analyses pages links and user clicks",
    "Text mining converts documents into numeric term matrices",
]

# 1. Document-term count matrix
counter = CountVectorizer(stop_words="english")
counts = counter.fit_transform(docs).toarray()
terms = counter.get_feature_names_out()
print("Matrix shape (docs x terms):", counts.shape)

# 2. Manual TF-IDF using the smoothed idf formula
n_docs = counts.shape[0]
doc_freq = (counts > 0).sum(axis=0)
idf = np.log((1 + n_docs) / (1 + doc_freq)) + 1
raw = counts * idf
manual = raw / np.linalg.norm(raw, axis=1, keepdims=True)

# 3. sklearn TF-IDF
tfidf = TfidfVectorizer(stop_words="english")
matrix = tfidf.fit_transform(docs)
print("Manual TF-IDF equals sklearn:", np.allclose(manual, matrix.toarray()))

# 4. Top terms per document
frame = pd.DataFrame(matrix.toarray(), columns=tfidf.get_feature_names_out())
for i in range(len(docs)):
    top = frame.iloc[i].nlargest(3)
    print(f"Doc {i}: " + ", ".join(f"{t} ({w:.2f})" for t, w in top.items()))

# 5. Document similarity matrix
sim = cosine_similarity(matrix)
print("\nMost similar pair (excluding self):")
np.fill_diagonal(sim, 0)
i, j = np.unravel_index(sim.argmax(), sim.shape)
print(f"  docs {i} and {j} with cosine {sim[i, j]:.3f}")

# 6. Tiny search engine
query = "mining customers"
scores = cosine_similarity(tfidf.transform([query]), matrix).ravel()
print(f"\nQuery: '{query}'")
for idx in scores.argsort()[::-1][:3]:
    print(f"  score={scores[idx]:.3f} -> {docs[idx]}")
