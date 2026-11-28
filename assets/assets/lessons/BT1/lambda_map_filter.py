from functools import reduce

numbers = [1, 2, 3, 4, 5, 6]

double = lambda x: x * 2
print(double(7))

print(list(map(lambda x: x * x, numbers)))           # square each one
print(list(filter(lambda x: x % 2 == 0, numbers)))   # keep the even ones
print(reduce(lambda a, b: a + b, numbers))           # add them all

prices = [12.5, 8, 20]
print(list(map(lambda p: round(p * 1.11, 2), prices)))   # add 11% tax
