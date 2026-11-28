def factorial(n):
    if n == 0:                # base case: stops the recursion
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)

def hanoi(n, src, dst, tmp):
    if n == 1:
        print(f"Move disk 1 from {src} to {dst}")
        return
    hanoi(n - 1, src, tmp, dst)
    print(f"Move disk {n} from {src} to {dst}")
    hanoi(n - 1, tmp, dst, src)

print("5! =", factorial(5))
print("Fibonacci:", [fibonacci(i) for i in range(10)])
hanoi(3, "A", "C", "B")
