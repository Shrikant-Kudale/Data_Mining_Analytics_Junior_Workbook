"""Day 13 - Support, confidence and lift."""
from itertools import combinations

transactions = [
    {"bread", "milk"},
    {"bread", "diapers", "beer", "eggs"},
    {"milk", "diapers", "beer", "cola"},
    {"bread", "milk", "diapers", "beer"},
    {"bread", "milk", "diapers", "cola"},
    {"milk", "bread", "eggs"},
]
N = len(transactions)


def support(itemset):
    itemset = set(itemset)
    return sum(itemset <= t for t in transactions) / N


def confidence(antecedent, consequent):
    return support(set(antecedent) | set(consequent)) / support(antecedent)


def lift(antecedent, consequent):
    return confidence(antecedent, consequent) / support(consequent)


print("Total transactions:", N)
items = sorted(set().union(*transactions))
for item in items:
    print(f"support({item}) = {support({item}):.3f}")

print("\nRule evaluation")
rules = [({"diapers"}, {"beer"}), ({"bread"}, {"milk"}),
         ({"milk"}, {"cola"}), ({"beer", "diapers"}, {"bread"})]
for a, c in rules:
    print(f"{sorted(a)} -> {sorted(c)}  sup={support(a | c):.3f} "
          f"conf={confidence(a, c):.3f} lift={lift(a, c):.3f}")

print("\nStrong 1-to-1 rules (conf >= 0.7, lift > 1):")
for a, c in combinations(items, 2):
    for x, y in ((a, c), (c, a)):
        if support({x, y}) > 0 and confidence({x}, {y}) >= 0.7 and lift({x}, {y}) > 1:
            print(f"  {x} -> {y}: conf={confidence({x}, {y}):.2f}, lift={lift({x}, {y}):.2f}")


def interpret(value):
    if value > 1:
        return "positive association"
    return "independent" if value == 1 else "negative association"


print("\ndiapers -> beer is a", interpret(lift({"diapers"}, {"beer"})))
