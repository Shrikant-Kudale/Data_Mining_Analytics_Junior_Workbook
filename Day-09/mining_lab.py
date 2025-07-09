"""Day 09 - Jaccard coefficient and Hamming distance."""
import numpy as np
from scipy.spatial import distance

# set view: topics liked by users
alice = {"python", "sql", "ml", "statistics"}
bob = {"python", "ml", "deep-learning"}
carol = {"cooking", "travel"}


def jaccard_sets(x, y):
    return len(x & y) / len(x | y) if (x | y) else 1.0


users = {"alice": alice, "bob": bob, "carol": carol}
names = list(users)
print("Jaccard similarity matrix")
for n1 in names:
    row = [round(jaccard_sets(users[n1], users[n2]), 3) for n2 in names]
    print(f"{n1:6s}", row)
print("alice-bob Jaccard distance:", round(1 - jaccard_sets(alice, bob), 3), "\n")

# binary vector view
vocab = sorted(alice | bob | carol)


def to_vec(s):
    return np.array([1 if w in s else 0 for w in vocab])


va, vb = to_vec(alice), to_vec(bob)
print("Vocabulary:", vocab)
print("alice vector:", va)
print("bob vector  :", vb)

# SMC vs Jaccard
f11 = int(((va == 1) & (vb == 1)).sum())
f00 = int(((va == 0) & (vb == 0)).sum())
f10 = int(((va == 1) & (vb == 0)).sum())
f01 = int(((va == 0) & (vb == 1)).sum())
smc = (f11 + f00) / (f11 + f00 + f10 + f01)
jac = f11 / (f11 + f10 + f01)
print(f"f11={f11} f00={f00} f10={f10} f01={f01}  SMC={smc:.3f}  Jaccard={jac:.3f}")

# Hamming distance
print("Hamming count:", int((va != vb).sum()))
print("scipy hamming (fraction):", round(distance.hamming(va, vb), 3))
print("scipy jaccard distance  :", round(distance.jaccard(va, vb), 3))

# Hamming on strings (error detection)
s1, s2 = "10110100", "10011100"
print("String Hamming:", sum(c1 != c2 for c1, c2 in zip(s1, s2)))
