class Student:
    def __init__(self, name, mark):
        self.name = name
        self.mark = mark

    def passed(self):
        return self.mark >= 10

    def show(self):
        result = "passed" if self.passed() else "failed"
        print(f"{self.name}: {self.mark}/20 ({result})")

s1 = Student("Ali", 13.5)
s2 = Student("Omar", 8)
s1.show()
s2.show()
