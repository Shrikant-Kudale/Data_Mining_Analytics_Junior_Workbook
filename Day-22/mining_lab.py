"""Day 22 - Confusion matrix, precision, recall, F1 and ROC-AUC."""
import numpy as np
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, confusion_matrix, f1_score,
                             precision_score, recall_score, roc_auc_score, roc_curve)
from sklearn.model_selection import train_test_split

X, y = make_classification(n_samples=600, n_features=8, n_informative=4,
                           weights=[0.7, 0.3], flip_y=0.05, random_state=22)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=22, stratify=y)

model = LogisticRegression(max_iter=1000).fit(X_tr, y_tr)
proba = model.predict_proba(X_te)[:, 1]
pred = (proba >= 0.5).astype(int)

cm = confusion_matrix(y_te, pred)
tn, fp, fn, tp = cm.ravel()
print("Confusion matrix [[TN FP] [FN TP]]:\n", cm)

# manual metrics
precision = tp / (tp + fp)
recall = tp / (tp + fn)
f1 = 2 * precision * recall / (precision + recall)
accuracy = (tp + tn) / cm.sum()
print(f"\nManual  : acc={accuracy:.3f} precision={precision:.3f} recall={recall:.3f} f1={f1:.3f}")
print(f"sklearn : acc={accuracy_score(y_te, pred):.3f} precision={precision_score(y_te, pred):.3f} "
      f"recall={recall_score(y_te, pred):.3f} f1={f1_score(y_te, pred):.3f}")

# threshold sweep shows the precision/recall trade-off
print("\nthreshold  precision  recall")
for t in [0.2, 0.35, 0.5, 0.65, 0.8]:
    p_t = (proba >= t).astype(int)
    print(f"{t:9.2f}{precision_score(y_te, p_t, zero_division=0):11.3f}"
          f"{recall_score(y_te, p_t):8.3f}")

# ROC curve and AUC
auc = roc_auc_score(y_te, proba)
fpr, tpr, thresholds = roc_curve(y_te, proba)
best = np.argmax(tpr - fpr)                      # Youden's J statistic
print(f"\nROC-AUC = {auc:.3f}")
print(f"Best threshold by Youden's J = {thresholds[best]:.3f} (TPR={tpr[best]:.3f}, FPR={fpr[best]:.3f})")
