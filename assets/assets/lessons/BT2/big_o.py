import time

def linear_search(items, target):       # O(n)
    for i, x in enumerate(items):
        if x == target:
            return i
    return -1

def binary_search(items, target):       # O(log n), items must be sorted
    lo, hi = 0, len(items) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

data = list(range(20000))
for search in (linear_search, binary_search):
    start = time.perf_counter()
    for _ in range(10):
        search(data, 19999)
    ms = (time.perf_counter() - start) * 1000
    print(f"{search.__name__}: {ms:.1f} ms")
