"""Day 21 - K-Nearest Neighbors and KD-trees."""
import numpy as np
from collections import Counter
from sklearn.datasets import make_blobs
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier, KDTree
from sklearn.preprocessing import StandardScaler

X, y = make_blobs(n_samples=200, centers=3, cluster_std=2.0, random_state=21)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=21, stratify=y)


def knn_predict(x, k):
    distances = np.linalg.norm(X_tr - x, axis=1)
    nearest = np.argsort(distances)[:k]
    return Counter(y_tr[nearest]).most_common(1)[0][0]


manual_pred = np.array([knn_predict(x, 5) for x in X_te])
print("Manual KNN (k=5) accuracy:", round(float((manual_pred == y_te).mean()), 3))

# sweep k with sklearn
print("\nEffect of k:")
for k in [1, 3, 5, 9, 15, 31]:
    model = KNeighborsClassifier(n_neighbors=k).fit(X_tr, y_tr)
    print(f"  k={k:2d} train={model.score(X_tr, y_tr):.3f} test={model.score(X_te, y_te):.3f}")

# KD-tree neighbour query
tree = KDTree(X_tr, leaf_size=10)
dist, idx = tree.query(X_te[:1], k=3)
print("\nKD-tree 3 nearest to first test point:", idx[0], dist[0].round(3))
print("Their labels:", y_tr[idx[0]], "| true label:", y_te[0])

# different search algorithms give the same answer
for algo in ["brute", "kd_tree", "ball_tree"]:
    acc = KNeighborsClassifier(n_neighbors=5, algorithm=algo).fit(X_tr, y_tr).score(X_te, y_te)
    print(f"algorithm={algo:9s} accuracy={acc:.3f}")

# scaling matters: add a feature measured in huge units
big = np.hstack([X, np.random.default_rng(0).normal(0, 1000, (len(X), 1))])
b_tr, b_te, by_tr, by_te = train_test_split(big, y, test_size=0.3, random_state=21, stratify=y)
raw_acc = KNeighborsClassifier(5).fit(b_tr, by_tr).score(b_te, by_te)
scaler = StandardScaler().fit(b_tr)
scaled_acc = KNeighborsClassifier(5).fit(scaler.transform(b_tr), by_tr).score(scaler.transform(b_te), by_te)
print(f"\nWith a noisy huge-scale feature: raw={raw_acc:.3f} scaled={scaled_acc:.3f}")
