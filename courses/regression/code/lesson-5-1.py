# Lesson 5.1: Ridge Regression. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: least squares with 25 cars ---
import numpy as np
import pandas as pd

cols = ["mpg", "cylinders", "displacement", "horsepower", "weight",
        "acceleration", "model_year", "origin", "car_name"]
auto = pd.read_csv("data/auto-mpg.data", sep=r"\s+", header=None,
                   names=cols, na_values="?", quotechar='"').dropna().reset_index(drop=True)
names = ["weight", "horsepower", "displacement", "cylinders", "acceleration", "year"]
X_all = np.column_stack([auto["weight"] / 1000, auto["horsepower"] / 100, auto["displacement"] / 100,
                         auto["cylinders"], auto["acceleration"], auto["model_year"] - 76])
y_all = 100 / auto["mpg"].to_numpy()                      # gallons per 100 miles

def prepare(rows):                                        # centre, and scale every column to length 1
    X, y = X_all[rows], y_all[rows]
    centre = X.mean(axis=0)
    length = np.sqrt(np.sum((X - centre)**2, axis=0))
    return centre, length, (X - centre) / length, y

rows = np.arange(0, len(y_all), 16)                       # every 16th car of the file
centre, length, Z, y = prepare(rows)
n, p = Z.shape
R = Z.T @ Z                                               # correlation matrix
gamma = np.linalg.solve(R, Z.T @ (y - y.mean()))
s2 = np.sum((y - y.mean() - Z @ gamma)**2) / (n - p - 1)
vif = np.diag(np.linalg.inv(R))
print(pd.DataFrame({"estimate": gamma / length, "SE": np.sqrt(s2 * vif) / length,
                    "scaled": gamma, "VIF": vif}, index=names).round(3).to_string())
print("n =", n, " residual SD =", round(np.sqrt(s2), 3), " eigenvalues:", np.linalg.eigvalsh(R)[::-1].round(3))

# --- Section 5.2: the ridge trace ---
def ridge(Z, y, k):                                       # scaled coefficients, effective number, leave-one-out RMSE
    A = np.linalg.solve(Z.T @ Z + k * np.eye(Z.shape[1]), Z.T)
    g = A @ (y - y.mean())
    h = 1 / len(y) + np.sum(Z * A.T, axis=1)
    e = y - y.mean() - Z @ g
    return g, 1 + np.trace(A @ Z), np.sqrt(np.mean((e / (1 - h))**2))

trace = {}
for k in (0, 0.01, 0.03, 0.1, 0.3, 1, 3):
    g, size, loo = ridge(Z, y, k)
    trace[k] = [*g, size, loo]
print(pd.DataFrame(trace, index=names + ["effective number", "leave-one-out"]).round(3).to_string())

# --- Section 5.3: choose k, and test the rule on the other cars ---
grid = np.concatenate([[0], 10**np.linspace(-4, 1, 101)])
def choose(Z, y):                                         # the formula of 1975, and leave-one-out
    n, p = Z.shape
    g = np.linalg.solve(Z.T @ Z, Z.T @ (y - y.mean()))
    s2 = np.sum((y - y.mean() - Z @ g)**2) / (n - p - 1)
    return p * s2 / np.sum(g**2), grid[np.argmin([ridge(Z, y, k)[2] for k in grid])]

def test_error(rows, k):                                  # RMSE for the cars that were not used
    centre, length, Z, y = prepare(rows)
    other = np.setdiff1d(np.arange(len(y_all)), rows)
    p = y.mean() + (X_all[other] - centre) / length @ ridge(Z, y, k)[0]
    return np.sqrt(np.mean((y_all[other] - p)**2))

k_formula, k_loo = choose(Z, y)
for name, k in (("least squares", 0), ("formula", k_formula), ("leave-one-out", k_loo)):
    g, size, loo = ridge(Z, y, k)
    print(f"{name:14s} k = {k:.4f}, effective number {size:.2f}, leave-one-out {loo:.3f}, other cars {test_error(rows, k):.3f}")

# --- Section 5.4: sixteen samples of the same kind ---
errors = []
for start in range(16):
    rows = np.arange(start, len(y_all), 16)
    k1, k2 = choose(*prepare(rows)[2:])
    errors.append([test_error(rows, 0), test_error(rows, k1), test_error(rows, k2)])
errors = pd.DataFrame(errors, columns=["least squares", "formula", "leave-one-out"])
print(errors.describe().loc[["mean", "min", "max"]].round(3).to_string())
for name in ("formula", "leave-one-out"):
    better, worse = np.sum(errors[name] < errors["least squares"]), np.sum(errors[name] > errors["least squares"])
    print(f"{name}: better than least squares in {better}, worse in {worse} of 16 samples")

# --- Section 5.5: the same estimate from a package ---
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
rows = np.arange(0, len(y_all), 16)
scaler = StandardScaler().fit(X_all[rows])                # divides by the SD with divisor n
fit = Ridge(alpha=len(rows) * k_formula).fit(scaler.transform(X_all[rows]), y_all[rows])
print("package:    ", (fit.coef_ / scaler.scale_).round(4))
print("this lesson:", (ridge(Z, y, k_formula)[0] / length).round(4))

import matplotlib.pyplot as plt
ks = 10**np.linspace(-3, 1, 121)
curves = np.array([ridge(Z, y, k)[0] for k in ks])
fig, axes = plt.subplots(1, 2, figsize=(10, 4.6))
styles = ["-", "--", "-.", ":", (0, (5, 1)), (0, (3, 1, 1, 1))]
colours = ["#0f766e", "#b45309", "#1d4ed8", "#be123c", "#6d28d9", "#334155"]
for j, name in enumerate(names):
    axes[0].plot(ks, curves[:, j], linestyle=styles[j], color=colours[j], linewidth=2, label=name)
axes[0].axhline(0, color="#94a3b8", linewidth=1)
axes[0].set_ylabel("scaled coefficient")
axes[0].legend(fontsize=9)
axes[1].plot(ks, [ridge(Z, y, k)[2] for k in ks], color="#0f766e", linewidth=2, label="leave-one-out, 25 cars")
axes[1].plot(ks, [test_error(rows, k) for k in ks], color="#b45309", linestyle="--", linewidth=2, label="the other 367 cars")
axes[1].set_ylabel("RMSE, gallons per 100 miles")
axes[1].legend(fontsize=9)
for ax in axes:
    ax.set_xscale("log")
    ax.set_xlabel("ridge constant k")
    ax.axvline(k_formula, color="#64748b", linestyle=":", linewidth=1.4)
plt.tight_layout()
plt.show()
