"""Day 20 - Rule-based classification: 1R and sequential covering."""
import pandas as pd

data = pd.DataFrame({
    "age": ["young", "young", "middle", "senior", "senior", "senior",
            "middle", "young", "young", "senior", "young", "middle"],
    "student": ["no", "no", "no", "no", "yes", "yes", "yes", "no", "yes", "yes", "yes", "no"],
    "credit": ["fair", "excellent", "fair", "fair", "fair", "excellent",
               "excellent", "fair", "fair", "fair", "excellent", "excellent"],
    "buys": ["no", "no", "yes", "yes", "yes", "no", "yes", "no", "yes", "yes", "yes", "yes"],
})


def one_r(df, target):
    """Return (best_feature, rule_dict, errors) using the 1R algorithm."""
    best = None
    for feature in df.columns.drop(target):
        rules = df.groupby(feature)[target].agg(lambda s: s.value_counts().idxmax())
        errors = int((df[feature].map(rules) != df[target]).sum())
        if best is None or errors < best[2]:
            best = (feature, rules.to_dict(), errors)
    return best


feature, rules, errors = one_r(data, "buys")
print(f"1R chose '{feature}' with {errors} errors out of {len(data)}")
for value, cls in rules.items():
    print(f"  IF {feature} = {value} THEN buys = {cls}")


def learn_one_rule(df, target, positive):
    """Greedily add conditions until the covered rows are pure."""
    conditions, covered = {}, df
    while (covered[target] != positive).any():
        best = None
        for feat in df.columns.drop(target):
            if feat in conditions:
                continue
            for val in covered[feat].unique():
                sub = covered[covered[feat] == val]
                score = ((sub[target] == positive).mean(), len(sub))
                if best is None or score > best[0]:
                    best = (score, feat, val)
        if best is None:
            break
        _, feat, val = best
        conditions[feat] = val
        covered = covered[covered[feat] == val]
    return conditions, covered


def sequential_covering(df, target, positive):
    rules, remaining = [], df.copy()
    while (remaining[target] == positive).any():
        conditions, covered = learn_one_rule(remaining, target, positive)
        if not conditions:
            break
        accuracy = (covered[target] == positive).mean()
        rules.append((conditions, len(covered), accuracy))
        remaining = remaining.drop(covered.index)
    return rules


print("\nSequential covering rules for buys = yes:")
for i, (cond, n_cov, acc) in enumerate(sequential_covering(data, "buys", "yes"), 1):
    text = " AND ".join(f"{k} = {v}" for k, v in cond.items())
    print(f"  Rule {i}: IF {text} THEN buys = yes   (covers {n_cov}, accuracy {acc:.2f})")
