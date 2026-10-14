import os

import numpy as np
from sklearn.metrics import r2_score

MODEL_PATH = os.environ["MODEL_PATH"]

np.random.seed(7)

x = np.random.uniform(0, 10, 100)
y = np.clip(2 + 0.8 * x + np.random.normal(0, 0.7, 100), 0, 10)

train_x = x[:80]
train_y = y[:80]

test_x = x[80:]
test_y = y[80:]

mymodel = np.poly1d(np.polyfit(train_x, train_y, 1))
print("Model trained successfully")

r2 = r2_score(test_y, mymodel(test_x))

print("Model Score:", r2)

np.save(MODEL_PATH, mymodel)
