# Lesson 3.6: Multicollinearity. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: two more size variables ---
import numpy as np
import pandas as pd
from scipy import stats

cols = ["mpg", "cylinders", "displacement", "horsepower", "weight",
        "acceleration", "model_year", "origin", "car_name"]
auto = pd.read_csv("data/auto-mpg.data", sep=r"\s+", header=None,
                   names=cols, na_values="?", quotechar='"').dropna().reset_index(drop=True)
D = pd.DataFrame({"weight": auto["weight"] / 1000, "horsepower": auto["horsepower"] / 100,
                  "year": auto["model_year"] - 76, "Europe": auto["origin"] == 2, "Japan": auto["origin"] == 3,
                  "displacement": auto["displacement"] / 100, "cylinders": auto["cylinders"]}).astype(float)
y = 100 / auto["mpg"].to_numpy()                          # gallons per 100 miles
n = len(y)
def fit(names):
    X = np.column_stack([np.ones(n), D[names]])
    C = np.linalg.inv(X.T @ X)
    b = C @ X.T @ y
    sse = np.sum((y - X @ b)**2)
    vif = np.diag(np.linalg.inv(np.corrcoef(X[:, 1:].T)))
    s2 = sse / (n - X.shape[1])
    table = pd.DataFrame({"estimate": b[1:], "SE": np.sqrt(s2 * np.diag(C))[1:], "VIF": vif}, index=names)
    return X, C, b, s2, sse, table
small = ["weight", "horsepower", "year", "Europe", "Japan"]
large = small + ["displacement", "cylinders"]
_, _, _, s2_small, sse_small, table_small = fit(small)
X, C, b, s2, sse, table = fit(large)
print(table_small.round(3).to_string())
print(table.round(3).to_string())
F = (sse_small - sse) / 2 / s2
print(f"R2: {1 - sse_small / np.sum((y - y.mean())**2):.3f} and {1 - sse / np.sum((y - y.mean())**2):.3f}")
print(f"displacement and cylinders together: F = {F:.2f}, p = {stats.f.sf(F, 2, n - 8):.3f}")

# --- Section 5.2: the weak directions ---
R = np.corrcoef(X[:, 1:].T)                               # centred predictors
lam, V = np.linalg.eigh(R)                                # smallest eigenvalue first
print("eigenvalues:      ", lam.round(3))
print("condition indexes:", np.sqrt(lam.max() / lam).round(1))
print("weakest direction:", dict(zip(large, (V[:, 0] * np.sign(V[6, 0])).round(2).tolist())))
print(f"sum of 1/eigenvalue {np.sum(1 / lam):.2f}, sum of the VIFs {table['VIF'].sum():.2f}")
Z = X / np.sqrt(np.sum(X**2, axis=0))                     # not centred, with the intercept
lam0, V0 = np.linalg.eigh(Z.T @ Z)
share = V0**2 / lam0
share = share / share.sum(axis=1, keepdims=True)          # variance proportions
print("condition indexes with intercept:", np.sqrt(lam0.max() / lam0).round(1))
print(pd.DataFrame(share[:, :3].T, columns=["intercept"] + large, index=["first", "second", "third"]).round(2).to_string())

# --- Section 5.3: what can be estimated ---
sd = X[:, 1:].std(axis=0, ddof=1)
t = stats.t.ppf(0.975, n - 8)
def change(**steps):                                      # steps in standard deviations
    a = np.zeros(8)
    for name, step in steps.items():
        a[1 + large.index(name)] = step * sd[large.index(name)]
    return a @ b, np.sqrt(s2 * a @ C @ a)
rows = {"weight": change(weight=1), "horsepower": change(horsepower=1),
        "displacement": change(displacement=1), "cylinders": change(cylinders=1),
        "all four up": change(weight=1, horsepower=1, displacement=1, cylinders=1),
        "displ. up, cyl. down": change(displacement=1, cylinders=-1)}
print(pd.DataFrame({k: [e, se, e - t * se, e + t * se] for k, (e, se) in rows.items()},
                   index=["effect", "SE", "lower", "upper"]).T.round(3).to_string())
for label, cylinders in (("8 cylinders", 8), ("4 cylinders", 4)):
    x0 = np.array([1, 4.1, 1.5, 0, 0, 0, 3.5, cylinders])
    h0 = x0 @ C @ x0
    print(f"{label}: mean {x0 @ b:.2f}, SE {np.sqrt(s2 * h0):.3f}, h0 {h0:.3f}")

import matplotlib.pyplot as plt
i, j = 6, 7                                               # displacement and cylinders, per standard deviation
S = s2 * C[np.ix_([i, j], [i, j])] * np.outer(sd[[5, 6]], sd[[5, 6]])
center = b[[i, j]] * sd[[5, 6]]
angle = np.linspace(0, 2 * np.pi, 400)
circle = np.vstack([np.cos(angle), np.sin(angle)])
ellipse = center[:, None] + np.sqrt(2 * stats.f.ppf(0.95, 2, n - 8)) * np.linalg.cholesky(S) @ circle
half = t * np.sqrt(np.diag(S))
fig, ax = plt.subplots(figsize=(6.8, 4.4))
ax.plot(ellipse[0], ellipse[1], color="#1d4ed8", linewidth=2, label="95% region for both")
ax.add_patch(plt.Rectangle(center - half, *(2 * half), fill=False, linestyle="--", edgecolor="#c2410c", label="two separate 95% intervals"))
ax.plot(*center, "o", color="#1d4ed8")
ax.plot(0, 0, "+", color="#111827", markersize=12, markeredgewidth=2, label="no effect of either")
ax.set_xlabel("displacement: effect of one SD"); ax.set_ylabel("cylinders: effect of one SD")
ax.legend(loc="lower left")
plt.tight_layout()
plt.show()
