"""Day 28 - Anomaly detection with Isolation Forest and LOF."""
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.metrics import precision_score, recall_score
from sklearn.neighbors import LocalOutlierFactor

rng = np.random.default_rng(28)
inliers = rng.normal(0, 1, size=(200, 2))
anomalies = rng.uniform(-6, 6, size=(10, 2))
X = np.vstack([inliers, anomalies])
y_true = np.array([0] * 200 + [1] * 10)          # 1 = real anomaly

# Isolation Forest: short isolation paths mean anomaly
iso = IsolationForest(n_estimators=100, contamination=0.05, random_state=28).fit(X)
iso_flag = (iso.predict(X) == -1).astype(int)
iso_score = -iso.score_samples(X)                 # higher = more anomalous

# Local Outlier Factor: compares local density with neighbours
lof = LocalOutlierFactor(n_neighbors=20, contamination=0.05)
lof_flag = (lof.fit_predict(X) == -1).astype(int)
lof_score = -lof.negative_outlier_factor_         # higher = more anomalous

for name, flag in [("IsolationForest", iso_flag), ("LOF", lof_flag)]:
    print(f"{name:16s} flagged={int(flag.sum()):3d} "
          f"precision={precision_score(y_true, flag):.3f} "
          f"recall={recall_score(y_true, flag):.3f}")

# most anomalous points according to each detector
print("\nTop-5 Isolation Forest scores (index, score, truth):")
for i in np.argsort(-iso_score)[:5]:
    print(f"  idx={i:3d} score={iso_score[i]:.3f} true_anomaly={y_true[i]}")

print("\nTop-5 LOF scores (index, LOF, truth):")
for i in np.argsort(-lof_score)[:5]:
    print(f"  idx={i:3d} lof={lof_score[i]:.3f} true_anomaly={y_true[i]}")

# agreement between the two detectors
both = int(((iso_flag == 1) & (lof_flag == 1)).sum())
print("\nPoints flagged by both detectors:", both)

# effect of contamination on Isolation Forest
for c in [0.01, 0.05, 0.10]:
    flag = (IsolationForest(contamination=c, random_state=28).fit_predict(X) == -1).astype(int)
    print(f"contamination={c:.2f} recall={recall_score(y_true, flag):.3f} "
          f"precision={precision_score(y_true, flag, zero_division=0):.3f}")
