"""Day 14 - Apriori: frequent itemsets and the pruning principle."""
from itertools import combinations

transactions = [
    {"A", "B", "D"}, {"B", "C", "E"}, {"A", "B", "C", "E"},
    {"B", "E"}, {"A", "B", "C", "E"}, {"B", "C", "D"},
    {"A", "C", "E"}, {"A", "B", "C"},
]
MIN_SUP = 0.4
N = len(transactions)


def support_count(itemset):
    return sum(set(itemset) <= t for t in transactions)


def apriori(min_support):
    items = sorted(set().union(*transactions))
    level = [frozenset([i]) for i in items if support_count([i]) / N >= min_support]
    all_frequent, k = {}, 1
    while level:
        for s in level:
            all_frequent[s] = support_count(s) / N
        print(f"L{k}: {len(level)} frequent itemsets")
        k += 1
        # join step: merge itemsets that produce a k-itemset
        candidates = {a | b for a in level for b in level if len(a | b) == k}
        # prune step: every (k-1)-subset must itself be frequent
        frequent_prev = set(level)
        pruned = {c for c in candidates
                  if all(frozenset(sub) in frequent_prev for sub in combinations(c, k - 1))}
        print(f"   candidates={len(candidates)} after pruning={len(pruned)}")
        level = [c for c in pruned if support_count(c) / N >= min_support]
    return all_frequent


frequent = apriori(MIN_SUP)
print("\nFrequent itemsets (support):")
for s, sup in sorted(frequent.items(), key=lambda kv: (len(kv[0]), sorted(kv[0]))):
    print(f"  {sorted(s)}: {sup:.3f}")

# rule generation from frequent itemsets
print("\nRules with confidence >= 0.8:")
for s in frequent:
    if len(s) < 2:
        continue
    for r in range(1, len(s)):
        for ante in combinations(sorted(s), r):
            ante = frozenset(ante)
            conf = frequent[s] / frequent[ante]
            if conf >= 0.8:
                print(f"  {sorted(ante)} -> {sorted(s - ante)} conf={conf:.2f}")
