# A package is a folder of modules with an __init__.py file.
import os
import importlib

os.makedirs("shapes", exist_ok=True)
with open("shapes/__init__.py", "w") as f:
    f.write("")
with open("shapes/circle.py", "w") as f:
    f.write("def area(r):\n    return 3.14159 * r * r\n")
with open("shapes/square.py", "w") as f:
    f.write("def area(side):\n    return side * side\n")

importlib.invalidate_caches()
from shapes import circle, square

print("Circle area:", circle.area(2))
print("Square area:", square.area(3))
