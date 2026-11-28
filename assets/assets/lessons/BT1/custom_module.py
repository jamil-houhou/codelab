# A module is just a .py file that other programs can import.
# Step 1: this program writes a module called mytools.py
# (you can also create it yourself with "New file").
code = """
def add(a, b):
    return a + b

def is_even(n):
    return n % 2 == 0

SCHOOL = "Technical Institute"
"""
with open("mytools.py", "w") as f:
    f.write(code)

# Step 2: import it and use it
import importlib
importlib.invalidate_caches()
import mytools

print(mytools.add(3, 4))
print(mytools.is_even(10))
print(mytools.SCHOOL)
