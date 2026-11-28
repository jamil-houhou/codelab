names = sorted(["Omar", "Ali", "Sara", "Lina", "Rami", "Hadi", "Nour"])
print("Sorted list:", names)
target = input("Name to find: ")

lo, hi, steps = 0, len(names) - 1, 0
found = -1
while lo <= hi:
    steps += 1
    mid = (lo + hi) // 2
    print(f"Step {steps}: check {names[mid]}")
    if names[mid] == target:
        found = mid
        break
    elif names[mid] < target:
        lo = mid + 1
    else:
        hi = mid - 1

if found >= 0:
    print(f"Found at position {found} in {steps} steps")
else:
    print("Not found")
