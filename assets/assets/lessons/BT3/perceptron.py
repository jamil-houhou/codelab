# One artificial neuron learns the AND function
import random
random.seed(1)

data = [((0, 0), 0), ((0, 1), 0), ((1, 0), 0), ((1, 1), 1)]
w1, w2, bias = random.random(), random.random(), random.random()
rate = 0.1

def predict(x1, x2):
    return 1 if x1 * w1 + x2 * w2 + bias > 0 else 0

for epoch in range(100):
    errors = 0
    for (x1, x2), target in data:
        error = target - predict(x1, x2)
        if error:
            errors += 1
            w1 += rate * error * x1
            w2 += rate * error * x2
            bias += rate * error
    if errors == 0:
        print("Learned after", epoch + 1, "epochs")
        break

for (x1, x2), target in data:
    print(f"{x1} AND {x2} = {predict(x1, x2)}  (expected {target})")
