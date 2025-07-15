"""Day 15 - FP-tree construction (compression without candidates)."""
from collections import Counter, defaultdict

transactions = [
    ["f", "a", "c", "d", "g", "i", "m", "p"],
    ["a", "b", "c", "f", "l", "m", "o"],
    ["b", "f", "h", "j", "o"],
    ["b", "c", "k", "s", "p"],
    ["a", "f", "c", "e", "l", "p", "m", "n"],
]
MIN_COUNT = 3


class Node:
    def __init__(self, item, parent):
        self.item, self.parent, self.count, self.children = item, parent, 1, {}


# Pass 1: count items and keep the frequent ones
counts = Counter(i for t in transactions for i in t)
frequent = {i: c for i, c in counts.items() if c >= MIN_COUNT}
order = sorted(frequent.items(), key=lambda kv: (-kv[1], kv[0]))
rank = {item: r for r, (item, _) in enumerate(order)}
print("Frequent items in order:", order)

# Pass 2: build the tree, sharing common prefixes
root = Node(None, None)
header = defaultdict(list)      # item -> nodes (node-links)
for t in transactions:
    ordered = sorted((i for i in t if i in frequent), key=lambda i: rank[i])
    node = root
    for item in ordered:
        if item in node.children:
            node.children[item].count += 1
        else:
            node.children[item] = Node(item, node)
            header[item].append(node.children[item])
        node = node.children[item]


def show(node, depth=0):
    for child in node.children.values():
        print("  " * depth + f"{child.item}:{child.count}")
        show(child, depth + 1)


print("\nFP-tree:")
show(root)


def prefix_paths(item):
    """Conditional pattern base: prefix path and count for every node of item."""
    paths = []
    for node in header[item]:
        path, p = [], node.parent
        while p.item is not None:
            path.append(p.item)
            p = p.parent
        if path:
            paths.append((list(reversed(path)), node.count))
    return paths


for item in ["p", "m"]:
    print(f"\nConditional pattern base of {item}:", prefix_paths(item))

total_nodes = sum(len(v) for v in header.values())
total_items = sum(sum(1 for i in t if i in frequent) for t in transactions)
print(f"\nCompression: {total_items} item occurrences stored in {total_nodes} nodes")
