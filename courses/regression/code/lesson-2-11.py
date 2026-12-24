# Regression Analysis: From Foundations to Mastery — Lesson 2.11
# https://easystatisticsacademy.com/courses/regression/
# Data: Auto MPG, Quinlan (1993), UCI ML Repository, https://doi.org/10.24432/C5859H (CC BY 4.0).
# Download auto-mpg.data from the UCI page and save it as data/auto-mpg.data next to this script.

"""Lesson 2.11 — Polynomial Terms and Model Specification
 Standalone script. Run from the lesson folder (data/auto-mpg.data).
"""

import numpy as np
import pandas as pd
from scipy import stats

cols = ["mpg", "cylinders", "displacement", "horsepower", "weight",
        "acceleration", "model_year", "origin", "car_name"]
auto = pd.read_csv("data/auto-mpg.data", sep=r"\s+", header=None,
                   names=cols, na_values="?", quotechar='"').dropna().reset_index(drop=True)
x = auto["horsepower"].to_numpy() / 100; y = auto["mpg"].to_numpy()

def ols(columns, y):
    X = np.column_stack([np.ones(len(y))] + list(columns.values()))
    C = np.linalg.inv(X.T @ X); b = C @ X.T @ y; e = y - X @ b
    n, k = X.shape; m = n - k; s2 = e @ e / m; se = np.sqrt(s2 * np.diag(C))
    table = pd.DataFrame({"estimate": b, "SE": se, "t": b / se, "p": 2 * stats.t.sf(abs(b / se), m)},
                         index=["(intercept)"] + list(columns))
    aic = n * np.log(e @ e / n) + n * (1 + np.log(2 * np.pi)) + 2 * (k + 1)
    return {"table": table.round(4), "X": X, "b": b, "C": C, "cov": s2 * C, "e": e,
            "sse": e @ e, "m": m, "s": np.sqrt(s2), "fit": X @ b, "aic": aic}

def reset(columns, y):                       # add powers of the fitted values, partial F-test
    small = ols(columns, y); f = (small["fit"] - small["fit"].mean()) / small["fit"].std()
    big = ols({**columns, "fit^2": f**2, "fit^3": f**3}, y)
    F = (small["sse"] - big["sse"]) / 2 / (big["sse"] / big["m"])
    return f"F = {F:.2f} on 2 and {big['m']} df, p = {stats.f.sf(F, 2, big['m']):.2g}"

for k in range(1, 6):
    fit = ols({f"x^{j}": x**j for j in range(1, k + 1)}, y); top = fit["table"].iloc[-1]
    print(f"degree {k}: SSE {fit['sse']:.1f}, AIC {fit['aic']:.1f}, highest term t = {top['t']:.2f}, p = {top['p']:.4f}")
logx = ols({"log x": np.log(x)}, y)
print(f"log(x):   SSE {logx['sse']:.1f}, AIC {logx['aic']:.1f}")

import matplotlib.pyplot as plt
grid = np.linspace(0.40, 2.60, 200); inside = (grid >= x.min()) & (grid <= x.max())
fig, ax = plt.subplots(figsize=(6.8, 3.8))
ax.scatter(100 * x, y, s=10, alpha=0.3, color="#475569")
for k, colour, line in [(1, "#1d4ed8", "--"), (2, "#c2410c", "-"), (5, "#0d9488", ":")]:
    curve = np.polynomial.Polynomial.fit(x, y, k)(grid)
    ax.plot(100 * grid, curve, line, color=colour, linewidth=1)
    ax.plot(100 * grid[inside], curve[inside], line, color=colour, linewidth=2.5, label=f"degree {k}")
ax.set_ylim(0, 50); ax.set_xlabel("horsepower"); ax.set_ylabel("mpg"); ax.legend(frameon=False)
plt.tight_layout()
plt.show()

# Uses auto, ols, stats, x, y, np and pd from Section 5.1 (run that code first).
quad = ols({"x": x, "x^2": x**2}, y)
print(quad["table"].to_string())
b, V, q = quad["b"], quad["cov"], stats.t.ppf(0.975, quad["m"])
h = np.array([0.7, 1.0, 1.5, 2.0])
slope = b[1] + 2 * b[2] * h
se = np.sqrt(V[1, 1] + 4 * h * V[1, 2] + 4 * h**2 * V[2, 2])
print(pd.DataFrame({"hp": 100 * h, "slope": slope, "SE": se, "lower": slope - q * se,
                    "upper": slope + q * se}).round(2).to_string(index=False))
turn = -b[1] / (2 * b[2])
print(f"turning point {100 * turn:.1f} hp; cars above it: {np.sum(x > turn)} of {len(x)}")
c = x - x.mean()
cen = ols({"c": c, "c^2": c**2}, y)
print(f"centred at {100 * x.mean():.1f} hp: linear {cen['b'][1]:.2f}, quadratic {cen['b'][2]:.2f}, SSE {cen['sse']:.1f}")
print(f"correlation of the two columns: raw {np.corrcoef(x, x**2)[0, 1]:.3f}, centred {np.corrcoef(c, c**2)[0, 1]:.3f}")

# Uses reset, auto, x, y and np from Section 5.1 (run that code first).
gp100 = 100 / y                              # gallons per 100 miles
print("mpg on x:            ", reset({"x": x}, y))
print("mpg on x, x^2:       ", reset({"x": x, "x^2": x**2}, y))
print("mpg on log x:        ", reset({"log x": np.log(x)}, y))
print("gallons/100 mi on x: ", reset({"x": x}, gp100))

# Self-contained: y = x + g z + error; the slope of x with and without z.
import numpy as np
from scipy import stats

n, R, r = 50, 100_000, 0.7
rng = np.random.default_rng(2026)
u, v = rng.standard_normal((2, n)); u -= u.mean(); v -= v.mean()
u /= np.sqrt(np.mean(u**2)); v -= np.mean(u * v) * u; v /= np.sqrt(np.mean(v**2))
x, z = u, r * u + np.sqrt(1 - r**2) * v      # mean 0, variance 1, correlation exactly 0.7
E = rng.standard_normal((R, n))
for g in (0.1, 0.5):
    Y = x + g * z + E
    for name, X in {"x only": np.column_stack([np.ones(n), x]), "x and z": np.column_stack([np.ones(n), x, z])}.items():
        C = np.linalg.inv(X.T @ X); b = Y @ X @ C; m = n - X.shape[1]
        s2 = ((Y - b @ X.T)**2).sum(axis=1) / m
        cover = np.mean(abs(b[:, 1] - 1) < stats.t.ppf(0.975, m) * np.sqrt(s2 * C[1, 1]))
        print(f"g = {g}, {name:7s}: mean {b[:, 1].mean():.3f}, SD {b[:, 1].std():.3f}, "
              f"RMSE {np.sqrt(np.mean((b[:, 1] - 1)**2)):.3f}, coverage {cover:.3f}")
