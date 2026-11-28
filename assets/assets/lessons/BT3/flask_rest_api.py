# Run on your PC:  pip install flask
try:
    from flask import Flask, jsonify, request
except ImportError:
    print("Flask is not installed in this app.")
    print("Run this example on your PC.")
    raise SystemExit

app = Flask(__name__)
tasks = [{"id": 1, "title": "Study Flask", "done": False}]

@app.get("/api/tasks")
def list_tasks():
    return jsonify(tasks)

@app.post("/api/tasks")
def add_task():
    data = request.get_json()
    task = {"id": len(tasks) + 1, "title": data["title"], "done": False}
    tasks.append(task)
    return jsonify(task), 201

app.run(debug=True)
