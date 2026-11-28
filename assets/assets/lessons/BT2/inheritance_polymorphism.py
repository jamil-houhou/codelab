class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

    def introduce(self):
        print(f"I am {self.name} and I say {self.speak()}")

class Dog(Animal):
    def speak(self):
        return "Woof"

class Cat(Animal):
    def speak(self):
        return "Meow"

class Puppy(Dog):
    def speak(self):
        return super().speak() + " (small)"

# Polymorphism: the same call, a different behavior for each class
for a in [Dog("Rex"), Cat("Mimi"), Puppy("Bobby")]:
    a.introduce()

print(isinstance(Puppy("x"), Animal))
