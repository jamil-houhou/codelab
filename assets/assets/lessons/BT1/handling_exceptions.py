try:
    a = int(input("a: "))
    b = int(input("b: "))
    print("a / b =", a / b)
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Please type whole numbers")
