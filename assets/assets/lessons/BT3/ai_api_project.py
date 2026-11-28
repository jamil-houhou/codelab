# Final project idea: an "AI web API" (simulated offline)
# It combines classes, a trained model and JSON requests/responses.
import json

class MarkPredictor:
    def fit(self, xs, ys):
        n = len(xs)
        mx, my = sum(xs) / n, sum(ys) / n
        self.a = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / \
                 sum((x - mx) ** 2 for x in xs)
        self.b = my - self.a * mx
        return self

    def predict(self, hours):
        return max(0, min(20, self.a * hours + self.b))

model = MarkPredictor().fit([1, 2, 3, 4, 5, 6], [7, 9, 11.5, 12, 15, 16.5])

def api(request_json):
    try:
        req = json.loads(request_json)
        hours = float(req["hours"])
        mark = round(model.predict(hours), 1)
        return json.dumps({"status": 200, "predicted_mark": mark})
    except (KeyError, ValueError) as e:
        return json.dumps({"status": 400, "error": "missing or bad field: " + str(e)})

print(api('{"hours": 3.5}'))
print(api('{"hours": 10}'))
print(api('{"minutes": 30}'))
# On a PC, put api() inside a Flask route: @app.post("/predict")
