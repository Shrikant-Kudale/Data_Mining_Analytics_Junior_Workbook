"""Day 23 - Imbalanced data: undersampling, oversampling and class weights."""
import numpy as np
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.utils import resample

X, y = make_classification(n_samples=2000, n_features=10, n_informative=5,
                           weights=[0.95, 0.05], flip_y=0, class_sep=0.8, random_state=23)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=23, stratify=y)
print("Train class counts:", np.bincount(y_tr), "| Test class counts:", np.bincount(y_te))


def report(name, model, X_fit, y_fit):
    model.fit(X_fit, y_fit)
    pred = model.predict(X_te)
    print(f"{name:14s} precision={precision_score(y_te, pred, zero_division=0):.3f} "
          f"recall={recall_score(y_te, pred):.3f} f1={f1_score(y_te, pred):.3f}")


# 1. baseline ignores the minority class
report("baseline", LogisticRegression(max_iter=1000), X_tr, y_tr)

# 2. class weights make minority errors costlier
report("class_weight", LogisticRegression(max_iter=1000, class_weight="balanced"), X_tr, y_tr)

idx_major = np.where(y_tr == 0)[0]
idx_minor = np.where(y_tr == 1)[0]

# 3. random undersampling of the majority class
keep = resample(idx_major, replace=False, n_samples=len(idx_minor), random_state=23)
under_idx = np.concatenate([keep, idx_minor])
report("undersample", LogisticRegression(max_iter=1000), X_tr[under_idx], y_tr[under_idx])

# 4. random oversampling of the minority class
extra = resample(idx_minor, replace=True, n_samples=len(idx_major), random_state=23)
over_idx = np.concatenate([idx_major, extra])
report("oversample", LogisticRegression(max_iter=1000), X_tr[over_idx], y_tr[over_idx])

print("\nUndersample size:", len(under_idx), "| Oversample size:", len(over_idx))
print("Accuracy of always predicting majority:", round(float((y_te == 0).mean()), 3))
