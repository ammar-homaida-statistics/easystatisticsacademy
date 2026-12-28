import numpy as np

x = np.arange(1, 11)
y = np.array([2.1, 3.9, 5.2, 7.4, 7.9, 9.6, 9.8, 11.4, 11.1, 12.0])
fold = np.tile(range(1, 6), 2)   # with real data: rng.permutation(np.arange(n) % 5)

for degree in (1, 2, 3):
    X = np.vander(x, degree + 1, increasing=True)   # columns 1, x, x^2, ...
    residual = y - X @ np.linalg.lstsq(X, y)[0]
    error = np.empty(10)
    for f in range(1, 6):
        test = fold == f
        b = np.linalg.lstsq(X[~test], y[~test])[0]
        error[test] = y[test] - X[test] @ b
    h = np.diag(X @ np.linalg.pinv(X))
    print(degree, *(f"{np.mean(e**2):.3f}" for e in (residual, error, residual / (1 - h))))
