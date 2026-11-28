# Flask runs on a computer:  pip install flask
# Run this file on your PC, then open http://127.0.0.1:5000
try:
    from flask import Flask
except ImportError:
    print("Flask is not installed in this app.")
    print("Run this example on your PC.")
    raise SystemExit

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from Flask!"

@app.route("/student/<name>")
def student(name):
    return f"Welcome, {name}!"

app.run(debug=True)
