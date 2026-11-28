class Circle:
    def __init__(self, r):
        self.r = r
    def area(self):
        return 3.14159 * self.r ** 2

class Square:
    def __init__(self, side):
        self.side = side
    def area(self):
        return self.side ** 2

def shape_factory(kind, size):
    shapes = {"circle": Circle, "square": Square}
    if kind not in shapes:
        raise ValueError("Unknown shape: " + kind)
    return shapes[kind](size)

for kind, size in [("circle", 2), ("square", 3)]:
    shape = shape_factory(kind, size)
    print(kind, round(shape.area(), 2))
