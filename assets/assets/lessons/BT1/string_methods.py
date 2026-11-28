text = "  Python is Fun  "
print(text.strip())
print(text.upper())
print(text.lower())
print(text.replace("Fun", "Great"))
print(text.strip().split(" "))

word = "programming"
print(word[0:3])          # slicing: 'pro'
print(word[::-1])         # reversed
print(word.count("m"))
print(word.find("gram"))
print("-".join(["2026", "11", "28"]))

name = "Sara"
print(f"Hello {name}, your name has {len(name)} letters")
