import numpy as np

# Speed (mph) and stopping distance (ft) of 50 cars
speed = np.repeat([4, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22, 23, 24, 25],
                  [2, 2, 1, 1, 3, 2, 4, 4, 4, 3, 2, 3, 4, 3, 5, 1, 1, 4, 1])
dist = np.array([2, 10, 4, 22, 16, 10, 18, 26, 34, 17, 28, 14, 20, 24, 28, 26, 34,
                 34, 46, 26, 36, 60, 80, 20, 26, 54, 32, 40, 32, 40, 50, 42, 56, 76,
                 84, 36, 46, 68, 32, 48, 52, 56, 64, 66, 54, 70, 92, 93, 120, 85])
fold = np.arange(50) % 10          # the same ten folds for every model
x = (speed - 15) / 10

mse = np.empty((10, 6))            # one row per fold, one column per degree
for degree in range(1, 7):
    X = np.vander(x, degree + 1, increasing=True)
    for f in range(10):
        test = fold == f
        b = np.linalg.lstsq(X[~test], dist[~test], rcond=None)[0]
        mse[f, degree - 1] = np.mean((dist[test] - X[test] @ b)**2)

error = mse.mean(axis=0)
se = mse.std(axis=0, ddof=1) / np.sqrt(10)
best = np.argmin(error)
limit = error[best] + se[best]
gap = mse - mse[:, [best]]         # differences from the best model, fold by fold
se_gap = gap.std(axis=0, ddof=1) / np.sqrt(10)
for d in range(6):
    print(d + 1, f"{error[d]:.1f} {se[d]:.1f} {gap[:, d].mean():.1f} {se_gap[d]:.1f}")
print("best:", best + 1, f"limit: {limit:.1f}", "chosen:", np.argmax(error <= limit) + 1)
