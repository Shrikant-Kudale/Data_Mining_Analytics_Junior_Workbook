"""Day 27 - DBSCAN: eps, MinPts, core/border/noise points."""
import numpy as np
from sklearn.cluster import DBSCAN, KMeans
from sklearn.datasets import make_moons
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.neighbors import NearestNeighbors

rng = np.random.default_rng(27)
moons, truth = make_moons(n_samples=200, noise=0.07, random_state=27)
noise_points = rng.uniform(-1.5, 2.5, size=(10, 2))
X = np.vstack([moons, noise_points])

db = DBSCAN(eps=0.2, min_samples=5).fit(X)
labels = db.labels_

core = np.zeros(len(X), dtype=bool)
core[db.core_sample_indices_] = True
noise = labels == -1
border = ~core & ~noise
n_clusters = len(set(labels)) - (1 if -1 in labels else 0)
print(f"Clusters found: {n_clusters}")
print(f"Core points  : {int(core.sum())}")
print(f"Border points: {int(border.sum())}")
print(f"Noise points : {int(noise.sum())}")

# agreement with the true moon labels (ignoring injected noise)
ari = adjusted_rand_score(truth, labels[:200])
print("ARI vs true moons:", round(ari, 3))

# effect of eps
print("\n eps  clusters  noise")
for eps in [0.05, 0.1, 0.2, 0.4, 0.8]:
    lab = DBSCAN(eps=eps, min_samples=5).fit_predict(X)
    n_c = len(set(lab)) - (1 if -1 in lab else 0)
    print(f"{eps:4.2f} {n_c:8d} {int((lab == -1).sum()):6d}")

# k-distance heuristic: sorted distance to the 5th nearest neighbour
nn = NearestNeighbors(n_neighbors=5).fit(X)
distances, _ = nn.kneighbors(X)
kdist = np.sort(distances[:, -1])
print("\nk-distance percentiles (50/90/95/99):",
      np.percentile(kdist, [50, 90, 95, 99]).round(3).tolist())

# compare with K-Means, which assumes round clusters
km_labels = KMeans(n_clusters=2, n_init=10, random_state=27).fit_predict(moons)
print("\nK-Means ARI on moons:", round(adjusted_rand_score(truth, km_labels), 3))
mask = ~noise
print("DBSCAN silhouette (non-noise):", round(silhouette_score(X[mask], labels[mask]), 3))
