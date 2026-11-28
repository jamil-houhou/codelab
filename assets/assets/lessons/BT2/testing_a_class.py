class Fraction:
    def __init__(self, num, den):
        if den == 0:
            raise ZeroDivisionError("Denominator cannot be 0")
        self.num, self.den = num, den

    def __add__(self, other):
        return Fraction(self.num * other.den + other.num * self.den,
                        self.den * other.den)

    def __eq__(self, other):
        return self.num * other.den == other.num * self.den

    def __str__(self):
        return f"{self.num}/{self.den}"

a = Fraction(1, 2)
b = Fraction(1, 3)
print(a, "+", b, "=", a + b)

assert a + b == Fraction(5, 6)
assert Fraction(2, 4) == Fraction(1, 2)
print("All checks passed")
