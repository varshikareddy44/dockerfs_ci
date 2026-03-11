import numpy as np
from sklearn.linear_model import LinearRegression
X = np.array([1, 2, 3, 4, 5]).reshape(-1, 1)
y = np.array([6, 12, 18, 24, 30])
def train_model():
    model = LinearRegression()
    model.fit(X, y)
    return model
def predict(x):
    model = train_model()
    pred = model.predict(np.array([[x]]))
    return pred[0]
if __name__ == "__main__":
    print("Prediction for 5:", predict(5))