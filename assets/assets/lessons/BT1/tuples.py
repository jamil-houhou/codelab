point = (3, 4)          # a tuple cannot be changed
print("x =", point[0], "y =", point[1])

x, y = point            # unpacking
print("Distance from origin:", (x ** 2 + y ** 2) ** 0.5)

days = ("Mon", "Tue", "Wed", "Thu", "Fri")
print("Days:", len(days))
print("Is Sat a weekday?", "Sat" in days)
