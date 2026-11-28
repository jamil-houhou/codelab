marks = {"Ali": 14, "Sara": 17.5, "Omar": 9, "Lina": 12, "Rami": 7.5}

passed = [name for name, m in marks.items() if m >= 10]
failed = [name for name, m in marks.items() if m < 10]
average = sum(marks.values()) / len(marks)
best = max(marks, key=marks.get)

print("Class average:", round(average, 2))
print("Passed:", passed)
print("Failed:", failed)
print("Best student:", best, marks[best])

# Students sorted by mark, highest first
for name in sorted(marks, key=marks.get, reverse=True):
    print(name.ljust(6), marks[name])
