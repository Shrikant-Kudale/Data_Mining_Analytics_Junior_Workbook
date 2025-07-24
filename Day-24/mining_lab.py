"""Day 24 - K-Means clustering and the elbow method."""
import numpy as np
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

X, true_labels = make_blobs(n_samples=300, centers=4, cluster_std=1.1, random_state=24)
X = StandardScaler().fit_transform(X)

# Elbow method + silhouette for several k
print(" k   inertia  silhouette")
scores = {}
for k in range(2, 9):
    km = KMeans(n_clusters=k, n_init=10, random_state=24).fit(X)
    scores[k] = silhouette_score(X, km.labels_)
    print(f"{k:2d} {km.inertia_:9.2f} {scores[k]:11.3f}")

best_k = max(scores, key=scores.get)
print("\nBest k by silhouette:", best_k)

# final model
model = KMeans(n_clusters=best_k, n_init=10, random_state=24).fit(X)
print("Cluster sizes:", np.bincount(model.labels_))
print("Centroids:\n", model.cluster_centers_.round(2))

# one manual assignment step: nearest centroid for every point
dists = np.linalg.norm(X[:, None, :] - model.cluster_centers_[None, :, :], axis=2)
manual_labels = dists.argmin(axis=1)
print("\nManual assignment matches sklearn:", bool((manual_labels == model.labels_).all()))

# inertia computed by hand
manual_inertia = sum(((X[model.labels_ == j] - c) ** 2).sum()
                     for j, c in enumerate(model.cluster_centers_))
print("Manual inertia:", round(float(manual_inertia), 2), "| sklearn:", round(float(model.inertia_), 2))

# predict a new point
new_point = np.array([[0.0, 0.0]])
print("New point assigned to cluster:", int(model.predict(new_point)[0]))
