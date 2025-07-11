"""Day 11 - Variance threshold and PCA basics."""
import numpy as np
import pandas as pd
from sklearn.feature_selection import VarianceThreshold
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(11)
n = 100
height = rng.normal(170, 10, n)
df = pd.DataFrame({
    "height_cm": height,
    "weight_kg": 0.5 * height - 20 + rng.normal(0, 3, n),
    "shoe_size": 0.15 * height + rng.normal(0, 0.8, n),
    "constant_flag": np.ones(n),
    "noise": rng.normal(0, 1, n),
})

# Step 1: remove near-constant features
selector = VarianceThreshold(threshold=0.01)
selector.fit(df)
kept = df.columns[selector.get_support()].tolist()
print("Variance per feature:\n", df.var().round(3))
print("Kept by VarianceThreshold:", kept, "\n")

# Step 2: standardise, then PCA
X = StandardScaler().fit_transform(df[kept])
pca = PCA(n_components=None).fit(X)
ratios = pca.explained_variance_ratio_
print("Explained variance ratio:", ratios.round(3))
print("Cumulative:", np.cumsum(ratios).round(3))

k = int(np.searchsorted(np.cumsum(ratios), 0.90) + 1)
print(f"Components needed for 90% variance: {k}")

# Step 3: project onto k components
pca_k = PCA(n_components=k)
Z = pca_k.fit_transform(X)
print("Reduced shape:", Z.shape)
cols = [f"PC{i + 1}" for i in range(k)]
loadings = pd.DataFrame(pca_k.components_.T, index=kept, columns=cols)
print("Loadings:\n", loadings.round(3))

# Step 4: reconstruction error
X_back = pca_k.inverse_transform(Z)
print("Reconstruction MSE:", round(float(((X - X_back) ** 2).mean()), 4))
