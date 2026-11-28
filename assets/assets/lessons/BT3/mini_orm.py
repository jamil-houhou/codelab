# ORM: work with database rows as Python objects
import sqlite3

db = sqlite3.connect(":memory:")

class Model:
    table = ""
    fields = []

    @classmethod
    def create_table(cls):
        cols = ", ".join(f + " TEXT" for f in cls.fields)
        db.execute(f"CREATE TABLE {cls.table} (id INTEGER PRIMARY KEY, {cols})")

    def __init__(self, **values):
        self.id = None
        for f in self.fields:
            setattr(self, f, values.get(f))

    def save(self):
        cols = ", ".join(self.fields)
        marks = ", ".join("?" for _ in self.fields)
        cur = db.execute(f"INSERT INTO {self.table} ({cols}) VALUES ({marks})",
                         [getattr(self, f) for f in self.fields])
        self.id = cur.lastrowid
        return self

    @classmethod
    def where(cls, **cond):
        sql = "SELECT id, " + ", ".join(cls.fields) + " FROM " + cls.table
        if cond:
            sql += " WHERE " + " AND ".join(k + " = ?" for k in cond)
        objects = []
        for row in db.execute(sql, list(cond.values())):
            obj = cls(**dict(zip(cls.fields, row[1:])))
            obj.id = row[0]
            objects.append(obj)
        return objects

    def __repr__(self):
        values = ", ".join(str(getattr(self, f)) for f in self.fields)
        return f"<{type(self).__name__} {self.id}: {values}>"

class Student(Model):
    table = "students"
    fields = ["name", "level"]

Student.create_table()
Student(name="Ali", level="BT3").save()
Student(name="Sara", level="BT3").save()
Student(name="Omar", level="BT2").save()
print(Student.where())
print(Student.where(level="BT3"))
