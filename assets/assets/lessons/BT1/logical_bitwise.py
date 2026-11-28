age = 17
has_id = True

# Logical operators: and, or, not
print("Can enter:", age >= 18 and has_id)
print("Child or senior:", age < 12 or age > 65)
print("Not adult:", not age >= 18)

# Bitwise operators work on binary digits
a = 12   # 1100 in binary
b = 10   # 1010 in binary
print("a & b =", a & b)     # 1000 -> 8
print("a | b =", a | b)     # 1110 -> 14
print("a ^ b =", a ^ b)     # 0110 -> 6
print("a << 1 =", a << 1)   # 24
print("a >> 2 =", a >> 2)   # 3
print("bin(a) =", bin(a))
