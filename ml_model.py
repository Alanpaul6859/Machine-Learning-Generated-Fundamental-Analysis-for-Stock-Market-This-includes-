from sklearn.linear_model import LinearRegression
import numpy as np

def predict_score(data):

X = np.array([
data["revenue_growth"],
data["profit_margin"],
data["debt_to_equity"],
data["return_on_equity"]
]).reshape(1,-1)

model = LinearRegression()

train_X = np.random.rand(10,4)
train_y = np.random.rand(10)

model.fit(train_X, train_y)

score = model.predict(X)

return float(score[0])