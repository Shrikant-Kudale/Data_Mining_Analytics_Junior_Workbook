"""Day 26 - Hierarchical clustering: single, complete, average and Ward linkage."""
import numpy as np
from scipy.cluster.hierarchy import fcluster, linkage
from sklearn.cluster import AgglomerativeClustering
from sklearn.datasets import make_blobs, make_moons
from sklearn.metrics import adjusted_rand_score, silhouette_score

blobs, blob_truth = make_blobs(n_samples=60, centers=3, cluster_std=1.2, random_state=26)
moons, moon_truth = make_moons(n_samples=100, noise=0.05, random_state=26)

for title, X, truth, k in [("Blobs", blobs, blob_truth, 3), ("Moons", moons, moon_truth, 2)]:
    print(f"=== {title} ===")
    for method in ["single", "complete", "average", "ward"]:
        Z = linkage(X, method=method)
        labels = fcluster(Z, t=k, criterion="maxclust")
        sizes = np.bincount(labels)[1:]
        ari = adjusted_rand_score(truth, labels)
        sil = silhouette_score(X, labels)
        print(f"{method:9s} sizes={sizes.tolist()} ARI={ari:6.3f} silhouette={sil:6.3f} "
              f"last merge dist={Z[-1, 2]:.2f}")
    print()

# linkage matrix anatomy: [cluster_a, cluster_b, distance, size]
Z = linkage(blobs, method="ward")
print("First 3 merges:\n", Z[:3].round(3))
print("Last 3 merges:\n", Z[-3:].round(3))

# cut by distance instead of by number of clusters
threshold = 0.7 * Z[-1, 2]
labels_dist = fcluster(Z, t=threshold, criterion="distance")
print("\nClusters at distance threshold", round(float(threshold), 2), ":", len(set(labels_dist)))

# sklearn's AgglomerativeClustering agrees with scipy for Ward
sk_labels = AgglomerativeClustering(n_clusters=3, linkage="ward").fit_predict(blobs)
sp_labels = fcluster(Z, t=3, criterion="maxclust")
print("sklearn vs scipy agreement (ARI):", round(adjusted_rand_score(sk_labels, sp_labels), 3))
