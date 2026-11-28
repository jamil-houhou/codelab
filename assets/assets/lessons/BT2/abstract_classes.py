from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    def describe(self):
        print(type(self).__name__, "area =", round(self.area(), 2))

class Rectangle(Shape):
    def __init__(self, w, h):
        self.w, self.h = w, h
    def area(self):
        return self.w * self.h

class Triangle(Shape):
    def __init__(self, base, height):
        self.base, self.height = base, height
    def area(self):
        return self.base * self.height / 2

for s in [Rectangle(4, 5), Triangle(6, 3)]:
    s.describe()

try:
    Shape()
except TypeError as e:
    print("Cannot create a Shape:", e)
