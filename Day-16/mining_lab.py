"""Day 16 - Sequential pattern mining (GSP-style level-wise search)."""

# each customer: ordered list of purchases (one item per visit for simplicity)
sequences = {
    "c1": ["laptop", "mouse", "bag", "warranty"],
    "c2": ["laptop", "bag", "mouse"],
    "c3": ["phone", "case", "charger"],
    "c4": ["laptop", "mouse", "warranty"],
    "c5": ["phone", "charger", "case"],
    "c6": ["laptop", "bag", "warranty"],
}
MIN_SUP = 3


def is_subsequence(pattern, seq):
    it = iter(seq)                       # consuming iterator enforces order
    return all(item in it for item in pattern)


def support(pattern):
    return sum(is_subsequence(pattern, s) for s in sequences.values())


items = sorted({i for s in sequences.values() for i in s})
level = [(i,) for i in items if support((i,)) >= MIN_SUP]
all_patterns, k = {}, 1
while level:
    print(f"Length-{k} frequent patterns: {len(level)}")
    for p in level:
        all_patterns[p] = support(p)
    # GSP join: p1 and p2 join when p1 without its first item == p2 without its last
    candidates = {p1 + (p2[-1],) for p1 in level for p2 in level if p1[1:] == p2[:-1]}
    # prune: every subsequence obtained by deleting one item must be frequent
    frequent_set = set(level)
    pruned = [c for c in candidates
              if all(c[:i] + c[i + 1:] in frequent_set for i in range(len(c)))]
    level = [c for c in pruned if support(c) >= MIN_SUP]
    k += 1

print("\nFrequent sequential patterns:")
for pattern, sup in sorted(all_patterns.items(), key=lambda kv: (len(kv[0]), kv[0])):
    print(f"  {' -> '.join(pattern)}  (support={sup})")

print("\nNext-purchase rules (confidence >= 0.7):")
for pattern, sup in all_patterns.items():
    if len(pattern) > 1:
        conf = sup / all_patterns[pattern[:-1]]
        if conf >= 0.7:
            print(f"  after {' -> '.join(pattern[:-1])}: buy {pattern[-1]} (conf={conf:.2f})")
