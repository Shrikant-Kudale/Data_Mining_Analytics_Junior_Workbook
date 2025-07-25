"""Day 25 - K-Medoids (PAM-style) and cluster validation metrics."""
import numpy as np
from scipy.spatial.distance import cdist
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs
from sklearn.metrics import davies_bouldin_score, silhouette_score

X, _ = make_blobs(n_samples=120, centers=3, cluster_std=1.0, random_state=25)
X = np.vstack([X, [[40.0, 40.0]]])           # one extreme outlier


def k_medoids(data, k, max_iter=50, seed=0):
    rng = np.random.default_rng(seed)
    D = cdist(data, data)                      # full pairwise distance matrix
    medoids = rng.choice(len(data), k, replace=False)
    for _ in range(max_iter):
        labels = D[:, medoids].argmin(axis=1)
        new_medoids = medoids.copy()
        for c in range(k):
            members = np.where(labels == c)[0]
            if len(members):
                within = D[np.ix_(members, members)].sum(axis=1)
                new_medoids[c] = members[within.argmin()]
        if np.array_equal(new_medoids, medoids):
            break
        medoids = new_medoids
    labels = D[:, medoids].argmin(axis=1)
    cost = D[np.arange(len(data)), medoids[labels]].sum()
    return medoids, labels, cost


medoids, med_labels, cost = k_medoids(X, k=3)
print("Medoid indices:", medoids.tolist(), "| total cost:", round(float(cost), 2))
print("Medoid points:\n", X[medoids].round(2))

km = KMeans(n_clusters=3, n_init=10, random_state=25).fit(X)
print("\nK-Means centroids (outlier may distort them):\n", km.cluster_centers_.round(2))

# validation metrics for both clusterings
for name, labels in [("k-medoids", med_labels), ("k-means", km.labels_)]:
    if len(set(labels)) > 1:
        print(f"{name:10s} silhouette={silhouette_score(X, labels):.3f} "
              f"davies_bouldin={davies_bouldin_score(X, labels):.3f}")

# validation across several k using k-medoids
print("\n k  silhouette  davies_bouldin")
for k in [2, 3, 4, 5]:
    _, labels, _ = k_medoids(X, k)
    print(f"{k:2d} {silhouette_score(X, labels):10.3f} {davies_bouldin_score(X, labels):15.3f}")
