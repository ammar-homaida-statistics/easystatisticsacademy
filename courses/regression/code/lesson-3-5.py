# Lesson 3.5: Correlated Errors. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: cars from the same maker ---
import numpy as np
import pandas as pd
from scipy import stats

cols = ["mpg", "cylinders", "displacement", "horsepower", "weight",
        "acceleration", "model_year", "origin", "car_name"]
auto = pd.read_csv("data/auto-mpg.data", sep=r"\s+", header=None,
                   names=cols, na_values="?", quotechar='"').dropna().reset_index(drop=True)
names = ["intercept", "weight", "horsepower", "year", "Europe", "Japan"]
X = np.column_stack([np.ones(len(auto)), auto["weight"] / 1000, auto["horsepower"] / 100, auto["model_year"] - 76,
                     auto["origin"] == 2, auto["origin"] == 3]).astype(float)
y = 100 / auto["mpg"].to_numpy()                          # gallons per 100 miles
n, k = X.shape
spelling = {"chevroelt": "chevrolet", "chevy": "chevrolet", "maxda": "mazda", "toyouta": "toyota",
            "vokswagen": "volkswagen", "vw": "volkswagen", "mercedes": "mercedes-benz"}
maker = auto["car_name"].str.split().str[0].replace(spelling).to_numpy()
makers, g = np.unique(maker, return_inverse=True)         # g: number of the cluster of each car
G, m = len(makers), np.bincount(g)
C = np.linalg.inv(X.T @ X)
b = C @ X.T @ y
e, h = y - X @ b, np.sum(X @ C * X, axis=1)
usual = np.sqrt(e @ e / (n - k) * np.diag(C))
hc3 = np.sqrt(np.diag(C @ (X.T * (e / (1 - h))**2) @ X @ C))
def cluster_se(X, C, e):                                  # sum the scores within each maker first
    scores = np.zeros((G, k))
    np.add.at(scores, g, X * e[:, None])
    return np.sqrt(G / (G - 1) * (n - 1) / (n - k) * np.diag(C @ scores.T @ scores @ C))
robust = cluster_se(X, C, e)
print(f"{G} makers, {n} cars, largest cluster {m.max()}, clusters with one car {np.sum(m == 1)}")
print(pd.DataFrame({"estimate": b, "usual": usual, "HC3": hc3, "cluster": robust,
                    "cluster/usual": robust / usual}, index=names).round(3).to_string())
print(f"factor for 95% intervals: {stats.t.ppf(0.975, G - 1):.3f} with {G - 1} df, {stats.t.ppf(0.975, n - k):.3f} with {n - k} df")

# --- Section 5.2: generalized least squares with one correlation per maker ---
means = np.bincount(g, e) / m
msb = np.sum(m * (means - e.mean())**2) / (G - 1)
msw = np.sum((e - means[g])**2) / (n - G)
m0 = (n - np.sum(m**2) / n) / (G - 1)
rho = (msb - msw) / (msb + (m0 - 1) * msw)
print(f"intraclass correlation of the residuals: {rho:.3f}")
R = np.where(g[:, None] == g[None, :], rho, 0.0)
np.fill_diagonal(R, 1.0)
Ri = np.linalg.inv(R)
Cg = np.linalg.inv(X.T @ Ri @ X)
bg = Cg @ X.T @ Ri @ y
eg = y - X @ bg
model_se = np.sqrt(eg @ Ri @ eg / (n - k) * np.diag(Cg))
scores = np.zeros((G, k))
np.add.at(scores, g, X * (Ri @ eg)[:, None])
robust_gls = np.sqrt(G / (G - 1) * (n - 1) / (n - k) * np.diag(Cg @ scores.T @ scores @ Cg))
print(pd.DataFrame({"OLS": b, "cluster": robust, "GLS": bg, "GLS_usual": model_se,
                    "GLS_cluster": robust_gls}, index=names).round(3).to_string())

# --- Section 5.3: the same correlation, three designs ---
n, rho = 40, 0.6
t = np.arange(n)
R = rho ** np.abs(t[:, None] - t[None, :])                # AR(1) errors with variance 1
designs = {"trend": t / (n - 1), "before/after": (t >= n / 2).astype(float), "alternating": (t % 2).astype(float)}
rows = {}
for name, x in designs.items():
    X = np.column_stack([np.ones(n), x])
    C = np.linalg.inv(X.T @ X)
    true = np.sqrt((C @ X.T @ R @ X @ C)[1, 1])
    s2 = np.trace(R - X @ C @ X.T @ R) / (n - 2)          # mean of the usual variance estimate
    gls = np.sqrt(np.linalg.inv(X.T @ np.linalg.solve(R, X))[1, 1])
    rows[name] = [true, np.sqrt(s2 * C[1, 1]), true / np.sqrt(s2 * C[1, 1]), gls]
print(pd.DataFrame(rows, index=["true SD", "reported SE", "ratio", "SD of GLS"]).T.round(3).to_string())

import matplotlib.pyplot as plt
grid = np.linspace(-0.8, 0.8, 81)
fig, ax = plt.subplots(figsize=(6.8, 4.0))
for (name, x), color, line in zip(designs.items(), ["#1d4ed8", "#0f766e", "#c2410c"], ["-", "--", ":"]):
    X = np.column_stack([np.ones(n), x])
    C = np.linalg.inv(X.T @ X)
    ratio = []
    for r in grid:
        V = r ** np.abs(t[:, None] - t[None, :])
        ratio.append(np.sqrt((C @ X.T @ V @ X @ C)[1, 1] / (np.trace(V - X @ C @ X.T @ V) / (n - 2) * C[1, 1])))
    ax.plot(grid, ratio, line, color=color, linewidth=2, label=name)
ax.axhline(1, color="#475569", linewidth=1)
ax.set_xlabel("correlation of neighbouring errors"); ax.set_ylabel("true SD / reported SE of the slope")
ax.legend()
plt.tight_layout()
plt.show()
