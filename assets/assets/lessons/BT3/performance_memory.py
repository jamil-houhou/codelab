import sys
import time

# 1) A list keeps every value; a generator makes them one at a time
big_list = [x * x for x in range(100000)]
big_gen = (x * x for x in range(100000))
print("List size:", sys.getsizeof(big_list), "bytes")
print("Generator size:", sys.getsizeof(big_gen), "bytes")

# 2) Searching: list vs set
items_list = list(range(20000))
items_set = set(items_list)

start = time.perf_counter()
for _ in range(200):
    found = 19999 in items_list
t_list = time.perf_counter() - start

start = time.perf_counter()
for _ in range(200):
    found = 19999 in items_set
t_set = time.perf_counter() - start
print(f"Search in list: {t_list * 1000:.2f} ms, in set: {t_set * 1000:.3f} ms")
