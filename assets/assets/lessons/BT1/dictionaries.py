student = {"name": "Ali", "age": 17, "class": "BT1"}
print(student["name"])

student["age"] = 18           # change a value
student["city"] = "Saida"     # add a new key
print(student)

for key, value in student.items():
    print(key, "->", value)

print("Has email?", "email" in student)
print(student.get("email", "no email"))
