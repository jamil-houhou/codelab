numbers = [10, 5, 0, "x"]
for n in numbers:
    try:
        print("100 /", n, "=", 100 / n)
    except ZeroDivisionError:
        print("Error: division by zero")
    except TypeError:
        print("Error:", repr(n), "is not a number")
    finally:
        print("  (finally always runs)")
