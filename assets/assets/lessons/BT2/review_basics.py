def stats(values):
    total = 0
    for v in values:
        total += v
    return total / len(values), min(values), max(values)

temps = [21.5, 24.0, 19.5, 26.0, 23.0]
avg, low, high = stats(temps)
print(f"Average {avg:.1f}, min {low}, max {high}")

for day, t in enumerate(temps, start=1):
    bar = "#" * int(t - 15)
    print(f"Day {day}: {bar} {t}")
