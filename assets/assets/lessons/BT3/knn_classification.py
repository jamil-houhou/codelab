# Each fruit: (weight in g, smoothness 1-10) -> label
data = [((150, 8), "apple"), ((170, 7), "apple"), ((140, 9), "apple"),
        ((120, 3), "orange"), ((130, 2), "orange"), ((110, 4), "orange")]

def distance(a, b):
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5

def predict(point, k=3):
    nearest = sorted(data, key=lambda d: distance(d[0], point))[:k]
    labels = [label for _, label in nearest]
    return max(set(labels), key=labels.count)

for fruit in [(160, 8), (115, 3), (135, 5)]:
    print(fruit, "->", predict(fruit))
