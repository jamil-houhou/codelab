# Mini project: student grades manager
students = {}

while True:
    print("\n1) Add student  2) Show all  3) Statistics  0) Quit")
    choice = input("Choice: ")
    if choice == "1":
        name = input("Name: ")
        mark = float(input("Mark /20: "))
        students[name] = mark
    elif choice == "2":
        for name, mark in students.items():
            print(name, ":", mark)
    elif choice == "3":
        if students:
            avg = sum(students.values()) / len(students)
            print("Average:", round(avg, 2))
            print("Best:", max(students, key=students.get))
        else:
            print("No students yet")
    elif choice == "0":
        print("Bye!")
        break
    else:
        print("Invalid choice")
