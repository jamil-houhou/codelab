# Final project idea: a library manager (OOP + data structures + files)
import json

class Book:
    def __init__(self, title, author, available=True):
        self.title = title
        self.author = author
        self.available = available

class Library:
    def __init__(self):
        self.books = []

    def add(self, book):
        self.books.append(book)

    def borrow(self, title):
        for b in self.books:
            if b.title == title and b.available:
                b.available = False
                return True
        return False

    def report(self):
        for b in sorted(self.books, key=lambda b: b.title):
            state = "available" if b.available else "borrowed"
            print(f"{b.title} by {b.author}: {state}")

    def save(self, filename):
        with open(filename, "w") as f:
            json.dump([vars(b) for b in self.books], f, indent=2)

lib = Library()
lib.add(Book("Python Basics", "A. Smith"))
lib.add(Book("Algorithms", "N. Wirth"))
lib.add(Book("Clean Code", "R. Martin"))
print("Borrow Algorithms:", lib.borrow("Algorithms"))
print("Borrow it again:", lib.borrow("Algorithms"))
lib.report()
lib.save("library.json")
print("Saved to library.json")
