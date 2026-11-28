# Build a list in one line
squares = [x * x for x in range(1, 6)]
print("Squares:", squares)

evens = [x for x in range(20) if x % 2 == 0]
print("Evens:", evens)

names = ["ali", "sara", "omar"]
print([n.upper() for n in names])
