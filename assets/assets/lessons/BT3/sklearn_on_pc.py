# On your PC:  pip install scikit-learn
try:
    from sklearn.linear_model import LinearRegression
except ImportError:
    print("scikit-learn is not installed in this app.")
    print("Run this example on your PC, or open the next examples:")
    print("they build the same AI ideas in pure Python.")
    raise SystemExit

hours = [[1], [2], [3], [4], [5]]
marks = [8, 10, 12, 14, 16]
model = LinearRegression().fit(hours, marks)
print("Prediction for 6 hours:", model.predict([[6]])[0])
