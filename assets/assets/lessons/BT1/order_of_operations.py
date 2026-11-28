# Python follows the math order: ** first, then * / // %, then + -
print(2 + 3 * 4)        # 14, not 20
print((2 + 3) * 4)      # parentheses first: 20
print(2 ** 3 * 2)       # 16
print(10 - 4 - 3)       # left to right: 3
print(100 / 10 / 5)     # left to right: 2.0

average = (15 + 12 + 18) / 3
print("Average:", average)
