fruits = ["apple", "banana", "cherry"]
print(fruits)
print("First:", fruits[0])
print("Last:", fruits[-1])

fruits.append("orange")     # add at the end
fruits[1] = "kiwi"          # change an item
fruits.remove("cherry")     # remove an item
print(fruits)
print("Count:", len(fruits))

for f in fruits:
    print("-", f)
