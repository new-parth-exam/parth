import pickle
import sys
import numpy as np
from sklearn.linear_model import LinearRegression

print("---ML CI pipeline---")
x = np.array([[1],[2],[3]])
y = np.array([4,5,6])

model = LinearRegression()
model.fit(x,y)
print("Model trained")

with open('model.pkl', 'wb') as f:
    pickle.dump(model,f)
print("model saved")

pred = model.predict([[4]])[0]
print(f"Prediction : {pred:.1f} expected(8.0)")

if abs(pred - 8.0) > 0.1:
    print("Success")
    sys.exit(0)
else:
    print("Fail")
    sys.exit(1)