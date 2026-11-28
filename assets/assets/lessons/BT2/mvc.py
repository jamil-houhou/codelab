# MVC = Model (data) + View (display) + Controller (logic)

class StudentModel:                     # Model
    def __init__(self):
        self.students = []
    def add(self, name, mark):
        self.students.append({"name": name, "mark": mark})
    def all(self):
        return self.students

class StudentView:                      # View
    def show(self, students):
        print("-- Students --")
        for s in students:
            print(s["name"].ljust(8), str(s["mark"]).rjust(5))

class StudentController:                # Controller
    def __init__(self, model, view):
        self.model, self.view = model, view
    def add_student(self, name, mark):
        if 0 <= mark <= 20:
            self.model.add(name, mark)
        else:
            print("Invalid mark for", name)
    def show_all(self):
        self.view.show(self.model.all())

app = StudentController(StudentModel(), StudentView())
app.add_student("Ali", 14)
app.add_student("Sara", 18)
app.add_student("Omar", 25)
app.show_all()
