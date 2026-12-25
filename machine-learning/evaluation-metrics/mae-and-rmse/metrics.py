# Prices of five flats (thousand dollars) that no model has seen
import numpy as np
from sklearn.metrics import mean_absolute_error, root_mean_squared_error

actual = np.array([10, 12, 14, 16, 18])
a = np.array([12, 10, 16, 14, 20])
b = np.array([10, 12, 14, 16, 25])
base = np.repeat(15, 5)            # mean price in the training data

for name, p in [("A", a), ("B", b), ("baseline", base)]:
    r2 = 1 - ((actual - p) ** 2).sum() / ((actual - base) ** 2).sum()
    print(f"{name:8} MAE {mean_absolute_error(actual, p):.2f}"
          f"  RMSE {root_mean_squared_error(actual, p):.2f}  R2 {r2:.2f}")
