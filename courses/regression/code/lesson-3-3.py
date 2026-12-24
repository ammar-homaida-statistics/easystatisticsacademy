# Lesson 3.3: Influential Cases. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: three measures ---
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
n, k = X.shape                                            # k = p + 1
m = n - k
C = np.linalg.inv(X.T @ X)
b = C @ X.T @ y
e = y - X @ b
h = np.sum(X @ C * X, axis=1)
s2 = e @ e / m
r = e / np.sqrt(s2 * (1 - h))
t = r * np.sqrt((m - 1) / (m - r**2))
cook = r**2 / k * h / (1 - h)
dffits = t * np.sqrt(h / (1 - h))
out = auto[["car_name"]].assign(leverage=h.round(3), t=t.round(2), cook=cook.round(3), dffits=dffits.round(2))
print(out.iloc[np.argsort(-cook)[:4]].to_string(index=False))
print(f"median of F({k}, {m}): {stats.f.ppf(0.5, k, m):.2f}")
print(f"above 4/n = {4 / n:.4f}: {np.sum(cook > 4 / n)} cars; |DFFITS| above {2 * np.sqrt(k / n):.3f}: {np.sum(np.abs(dffits) > 2 * np.sqrt(k / n))} cars")

# --- Section 5.2: which coefficient changes? ---
change = X @ C * (e / (1 - h))[:, None]                   # row i: all coefficients minus those without case i
s_i = np.sqrt((m * s2 - e**2 / (1 - h)) / (m - 1))
dfbetas = change / (s_i[:, None] * np.sqrt(np.diag(C)))
i = np.argmax(np.abs(dfbetas[:, 2]))
keep = np.arange(n) != i
refit = np.linalg.lstsq(X[keep], y[keep], rcond=None)[0]
print(f"largest difference from a real refit: {np.max(np.abs(b - refit - change[i])):.0e}")
top = np.argsort(-np.abs(dfbetas[:, 2]))[:4]
table = pd.DataFrame(dfbetas[top][:, 1:3].round(2), columns=["weight", "horsepower"])
table.insert(0, "car", auto["car_name"].to_numpy()[top])
table["b_hp_without"] = (b[2] - change[top, 2]).round(3)
print(table.to_string(index=False))
print(f"horsepower coefficient with all cars: {b[2]:.3f} (standard error {np.sqrt(s2 * C[2, 2]):.3f})")

import matplotlib.pyplot as plt
others = np.delete(X, 2, axis=1)
part = lambda v: v - others @ np.linalg.lstsq(others, v, rcond=None)[0]
hp_part, y_part = part(X[:, 2]), part(y)
fig, ax = plt.subplots(figsize=(6.8, 4.0))
ax.scatter(hp_part, y_part, s=12, alpha=0.45, color="#475569")
line = np.array([hp_part.min(), hp_part.max()])
ax.plot(line, b[2] * line, color="#1d4ed8", linewidth=2)
for j, dx, dy in [(top[0], 8, -4), (top[1], 8, -4)]:
    ax.scatter(hp_part[j], y_part[j], s=40, color="#c2410c")
    ax.annotate(auto["car_name"][j], (hp_part[j], y_part[j]), xytext=(dx, dy), textcoords="offset points")
ax.set_ylim(-1.8, 3.2); ax.set_xlabel("horsepower (100 hp), adjusted for the other predictors")
ax.set_ylabel("fuel use, adjusted")
plt.tight_layout()
plt.show()

# --- Section 5.3: a group of cars ---
trucks = np.flatnonzero(auto["car_name"].isin(["hi 1200d", "chevy c20", "ford f250", "dodge d200"]))
def group_change(g):
    return C @ X[g].T @ np.linalg.solve(np.eye(len(g)) - X[g] @ C @ X[g].T, e[g])
d = group_change(trucks)
keep = ~np.isin(np.arange(n), trucks)
refit = np.linalg.lstsq(X[keep], y[keep], rcond=None)[0]
print(f"formula and refit agree: {np.allclose(b - refit, d)}")
print("Cook's distance, one truck at a time:", cook[trucks].round(3), "sum", cook[trucks].sum().round(3))
print(f"the four trucks together: {d @ X.T @ X @ d / (k * s2):.3f}")
print(pd.DataFrame({"all": b, "without_trucks": refit, "change_in_SE": -d / np.sqrt(s2 * np.diag(C))}, index=names).round(3).to_string())
