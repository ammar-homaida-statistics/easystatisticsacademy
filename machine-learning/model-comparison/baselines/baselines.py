import numpy as np

# Step 1: one constant for every case: the mean or the median?
y = np.array([2, 3, 3, 4, 18])
for name, guess in (("mean", np.mean(y)), ("median", np.median(y))):
    print(name, guess, f"MSE {np.mean((y - guess)**2):.1f}", f"MAE {np.mean(np.abs(y - guess)):.1f}")

# Step 2: monthly sales, a model, and "same as last month"
sales = np.array([97, 100, 104, 109, 111, 116, 121, 123, 128, 134, 137, 141, 146])
model = np.array([106, 98, 115, 105, 122, 114, 130, 121, 140, 130, 148, 139])
actual, last = sales[1:], sales[:-1]
r2 = 1 - np.sum((actual - model)**2) / np.sum((actual - np.mean(actual))**2)
mae_model = np.mean(np.abs(actual - model))
mae_last = np.mean(np.abs(actual - last))
print(f"R2 {r2:.2f}", f"MAE model {mae_model:.2f}", f"MAE last month {mae_last:.2f}")
print(f"skill {1 - mae_model / mae_last:.2f}")
