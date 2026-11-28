# Deploying a Flask app with Docker (run these on your PC or server).
dockerfile = """FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]"""

print("--- Dockerfile ---")
print(dockerfile)
print()
print("--- Commands ---")
print("docker build -t myapp .")
print("docker run -p 5000:5000 myapp")
