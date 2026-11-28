# Group similar points without labels
points = [(1, 2), (1.5, 1.8), (1, 0.6), (8, 8), (9, 11), (8, 9), (0.5, 1.5), (9, 9.5)]
centers = [points[0], points[3]]          # start with 2 centers

for step in range(5):
    groups = [[], []]
    for p in points:
        d = [(p[0] - c[0]) ** 2 + (p[1] - c[1]) ** 2 for c in centers]
        groups[d.index(min(d))].append(p)
    centers = [(sum(x for x, _ in g) / len(g), sum(y for _, y in g) / len(g))
               for g in groups]

for i, g in enumerate(groups):
    c = centers[i]
    print(f"Cluster {i + 1}: center ({c[0]:.1f}, {c[1]:.1f}) -> {g}")
