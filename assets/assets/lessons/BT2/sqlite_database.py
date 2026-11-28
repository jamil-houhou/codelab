import sqlite3

db = sqlite3.connect(":memory:")    # use "school.db" to save in a file
cur = db.cursor()
cur.execute("CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT, mark REAL)")
cur.executemany("INSERT INTO students (name, mark) VALUES (?, ?)",
                [("Ali", 14), ("Sara", 18), ("Omar", 9), ("Lina", 12)])
db.commit()

print("All students:")
for row in cur.execute("SELECT id, name, mark FROM students"):
    print(row)

print("Passed (mark >= 10):")
for name, mark in cur.execute(
        "SELECT name, mark FROM students WHERE mark >= 10 ORDER BY mark DESC"):
    print(" ", name, mark)

avg = cur.execute("SELECT AVG(mark) FROM students").fetchone()[0]
print("Average:", round(avg, 2))
db.close()
