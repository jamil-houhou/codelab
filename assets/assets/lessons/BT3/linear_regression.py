# Hours of study -> exam mark
hours = [1, 2, 3, 4, 5, 6]
marks = [7, 9, 11.5, 12, 15, 16.5]

n = len(hours)
mean_x = sum(hours) / n
mean_y = sum(marks) / n
slope = sum((x - mean_x) * (y - mean_y) for x, y in zip(hours, marks)) / \
        sum((x - mean_x) ** 2 for x in hours)
intercept = mean_y - slope * mean_x
print(f"Model: mark = {slope:.2f} * hours + {intercept:.2f}")

for h in [2.5, 7]:
    print(f"{h} hours -> predicted mark {slope * h + intercept:.1f}")
