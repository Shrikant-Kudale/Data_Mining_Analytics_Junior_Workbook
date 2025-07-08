"""Day 08 - Euclidean, Manhattan, Minkowski and Cosine measures."""
import numpy as np
from scipy.spatial import distance

a = np.array([1.0, 2.0, 3.0, 4.0])
b = np.array([2.0, 4.0, 6.0, 8.0])
c = np.array([4.0, 3.0, 2.0, 1.0])


def euclidean(x, y):
    return float(np.sqrt(((x - y) ** 2).sum()))


def manhattan(x, y):
    return float(np.abs(x - y).sum())


def minkowski(x, y, p):
    return float((np.abs(x - y) ** p).sum() ** (1 / p))


def cosine_sim(x, y):
    return float(x @ y / (np.linalg.norm(x) * np.linalg.norm(y)))


pairs = {"a-b": (a, b), "a-c": (a, c), "b-c": (b, c)}
print(f"{'pair':5s}{'euclid':>9s}{'manhat':>9s}{'mink3':>9s}{'cos_sim':>9s}{'cos_dist':>10s}")
for name, (x, y) in pairs.items():
    cs = cosine_sim(x, y)
    print(f"{name:5s}{euclidean(x, y):9.3f}{manhattan(x, y):9.3f}"
          f"{minkowski(x, y, 3):9.3f}{cs:9.3f}{1 - cs:10.3f}")

# verify against scipy
print("\nscipy euclidean:", round(distance.euclidean(a, b), 3))
print("scipy cityblock:", round(distance.cityblock(a, b), 3))
print("scipy minkowski:", round(distance.minkowski(a, b, p=3), 3))
print("scipy cosine   :", round(distance.cosine(a, b), 3))

# pairwise distance matrix
X = np.vstack([a, b, c])
print("\nPairwise Euclidean matrix:\n", distance.squareform(distance.pdist(X)).round(2))

# scale matters: large units dominate unscaled distances
people = np.array([[25, 50000], [26, 80000], [60, 51000]], dtype=float)
print("\nRaw distance p0-p1:", round(euclidean(people[0], people[1]), 1))
print("Raw distance p0-p2:", round(euclidean(people[0], people[2]), 1), "(income dominates)")
