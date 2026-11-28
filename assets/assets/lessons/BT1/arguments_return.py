def average(a, b, c):
    return (a + b + c) / 3

def describe(name, mark=10):      # mark has a default value
    print(name, "got", mark)

def min_max(numbers):
    return min(numbers), max(numbers)    # returns two values

print("Average:", average(12, 15, 18))
describe("Ali", 14)
describe("Sara")                  # uses the default value
low, high = min_max([7, 3, 19, 11])
print("Lowest:", low, "Highest:", high)
