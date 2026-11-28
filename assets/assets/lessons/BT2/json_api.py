import json

# A REST API sends and receives data as JSON text.
products = [
    {"id": 1, "name": "Laptop", "price": 650.0},
    {"id": 2, "name": "Mouse", "price": 12.5},
]

def handle(method, path, body=None):
    # A tiny API that works like the routes of a web server
    if method == "GET" and path == "/products":
        return 200, products
    if method == "GET" and path.startswith("/products/"):
        pid = int(path.split("/")[-1])
        for p in products:
            if p["id"] == pid:
                return 200, p
        return 404, {"error": "Not found"}
    if method == "POST" and path == "/products":
        item = json.loads(body)
        item["id"] = len(products) + 1
        products.append(item)
        return 201, item
    return 400, {"error": "Bad request"}

requests = [
    ("GET", "/products/2", None),
    ("POST", "/products", '{"name": "Keyboard", "price": 25}'),
    ("GET", "/products/9", None),
]
for method, path, body in requests:
    status, data = handle(method, path, body)
    print(method, path, "->", status, json.dumps(data))
