# Lesson 3.4: Unequal Variances. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: find the pattern ---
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
C = np.linalg.inv(X.T @ X)
b = C @ X.T @ y
fit, e = X @ b, y - X @ b
def koenker(Z, u):                                        # Z contains a column of ones
    g = np.linalg.lstsq(Z, u, rcond=None)[0]
    stat = n * (1 - np.sum((u - Z @ g)**2) / np.sum((u - u.mean())**2))
    return stat, stats.chi2.sf(stat, Z.shape[1] - 1)
print("Koenker test, all predictors: %.1f, p = %.0e" % koenker(X, e**2))
print("Koenker test, fitted values:  %.1f, p = %.0e" % koenker(np.column_stack([np.ones(n), fit]), e**2))
quarter = pd.qcut(fit, 4, labels=False)
spread = pd.DataFrame({"fitted": fit, "e2": e**2}).groupby(quarter).mean()
spread["rms"] = np.sqrt(spread["e2"]); spread["rms/fitted"] = spread["rms"] / spread["fitted"]
print(spread.drop(columns="e2").round(3).to_string())
power = np.polyfit(np.log(fit), np.log(e**2), 1)[0]
print(f"variance grows like fitted^{power:.2f}")

import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6.8, 4.0))
ax.scatter(fit, e, s=12, alpha=0.45, color="#475569")
grid = np.array([fit.min(), fit.max()])
ratio = np.sqrt(np.mean((e / fit)**2))
for sign in (-2, 2):
    ax.plot(grid, sign * ratio * grid, color="#c2410c", linestyle="--", linewidth=1.5)
    ax.axhline(sign * np.sqrt(e @ e / (n - k)), color="#1d4ed8", linestyle=":", linewidth=1.5)
ax.set_xlabel("fitted fuel use (gallons per 100 miles)"); ax.set_ylabel("residual")
plt.tight_layout()
plt.show()

# --- Section 5.2: robust standard errors ---
h = np.sum(X @ C * X, axis=1)
usual = np.sqrt(e @ e / (n - k) * np.diag(C))
def sandwich(v):
    return np.sqrt(np.diag(C @ (X.T * v) @ X @ C))
hc0, hc3 = sandwich(e**2), sandwich((e / (1 - h))**2)
print(pd.DataFrame({"estimate": b, "usual": usual, "HC0": hc0, "HC3": hc3, "HC3/usual": hc3 / usual}, index=names).round(3).to_string())
change = X @ C * (e / (1 - h))[:, None]                   # deletion changes from Lesson 3.3
print(f"HC3 equals the sum of squared deletion changes: {np.allclose(hc3**2, np.sum(change**2, axis=0))}")

# --- Section 5.3: weighted least squares ---
w = 1 / fit**2                                            # standard deviation proportional to the mean
Cw = np.linalg.inv((X.T * w) @ X)
bw = Cw @ (X.T * w) @ y
ew = y - X @ bw
s2w = np.sum(w * ew**2) / (n - k)
hw = w * np.sum(X @ Cw * X, axis=1)
model_se = np.sqrt(s2w * np.diag(Cw))
robust_se = np.sqrt(np.diag(Cw @ (X.T * (w * ew / (1 - hw))**2) @ X @ Cw))
print(pd.DataFrame({"OLS": b, "HC3": hc3, "WLS": bw, "WLS_usual": model_se, "WLS_HC3": robust_se}, index=names).round(3).to_string())
print("Koenker test after weighting: %.1f, p = %.2f" % koenker(np.column_stack([np.ones(n), fit]), w * ew**2))
q = stats.t.ppf(0.975, n - k)
half_ols = q * np.sqrt(e @ e / (n - k) * (1 + h))
half_wls = q * np.sqrt(s2w * (1 / w + np.sum(X @ Cw * X, axis=1)))
inside = pd.DataFrame({"half_OLS": half_ols, "inside_OLS": np.abs(e) <= half_ols,
                       "half_WLS": half_wls, "inside_WLS": np.abs(ew) <= half_wls}).groupby(quarter).mean()
print(inside.round(3).to_string())
