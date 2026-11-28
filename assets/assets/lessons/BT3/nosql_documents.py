# NoSQL idea: store flexible JSON documents (like MongoDB)
import json

db = {"students": []}

def insert(collection, doc):
    db[collection].append(doc)

def find(collection, **query):
    return [d for d in db[collection]
            if all(d.get(k) == v for k, v in query.items())]

insert("students", {"name": "Ali", "level": "BT3", "skills": ["python", "sql"]})
insert("students", {"name": "Sara", "level": "BT3", "email": "sara@mail.com"})
insert("students", {"name": "Omar", "level": "BT2"})   # fields can differ

print("BT3 students:", [s["name"] for s in find("students", level="BT3")])
print(json.dumps(find("students", name="Sara")[0], indent=2))

# MongoDB version (on a PC):  db.students.find({"level": "BT3"})
