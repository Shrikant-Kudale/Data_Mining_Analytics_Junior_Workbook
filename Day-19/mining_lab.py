"""Day 19 - Overfitting, pre-pruning and cost-complexity pruning."""
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.tree import DecisionTreeClassifier

X, y = make_classification(n_samples=500, n_features=12, n_informative=4,
                           n_redundant=2, flip_y=0.1, random_state=19)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=19, stratify=y)


def evaluate(model, label):
    model.fit(X_tr, y_tr)
    print(f"{label:26s} train={model.score(X_tr, y_tr):.3f} "
          f"test={model.score(X_te, y_te):.3f} "
          f"leaves={model.get_n_leaves()} depth={model.get_depth()}")
    return model


print("--- Unpruned tree overfits ---")
full = evaluate(DecisionTreeClassifier(random_state=19), "full tree")

print("\n--- Pre-pruning ---")
for depth in [2, 3, 5, 8]:
    evaluate(DecisionTreeClassifier(max_depth=depth, random_state=19), f"max_depth={depth}")
evaluate(DecisionTreeClassifier(min_samples_leaf=10, random_state=19), "min_samples_leaf=10")
evaluate(DecisionTreeClassifier(min_samples_split=30, random_state=19), "min_samples_split=30")

print("\n--- Cost-complexity post-pruning ---")
path = full.cost_complexity_pruning_path(X_tr, y_tr)
alphas = path.ccp_alphas[:-1]            # the last alpha prunes everything to the root
print("Candidate alphas:", len(alphas))
best_alpha, best_cv = 0.0, 0.0
step = max(1, len(alphas) // 15)
for alpha in alphas[::step]:
    model = DecisionTreeClassifier(ccp_alpha=alpha, random_state=19)
    cv = cross_val_score(model, X_tr, y_tr, cv=5).mean()
    if cv > best_cv:
        best_alpha, best_cv = alpha, cv
print(f"Best alpha by 5-fold CV: {best_alpha:.5f} (cv accuracy {best_cv:.3f})")
pruned = evaluate(DecisionTreeClassifier(ccp_alpha=best_alpha, random_state=19), "pruned (best alpha)")
print("\nNodes: full =", full.tree_.node_count, "| pruned =", pruned.tree_.node_count)
