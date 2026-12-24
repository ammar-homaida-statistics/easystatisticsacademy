# Lesson 3.1: What Each Assumption Does. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: exact consequences ---
import numpy as np
import pandas as pd
from scipy import stats

n = 40
x = np.linspace(-1, 1, n)
X = np.column_stack([np.ones(n), x])
C = np.linalg.inv(X.T @ X)
M = np.eye(n) - X @ C @ X.T
a = np.array([1.0, 1.0])                                  # the mean at x0 = 1
lag = np.abs(np.subtract.outer(np.arange(n), np.arange(n)))
spread = 1 + 0.72 * x; spread = spread / np.sqrt(np.mean(spread**2))
line = 1 + 2 * x
cases = {"none":   (line, np.eye(n), 3.0),                # mean of y, covariance of errors, true mean at x0
         "curve":  (line + 1.6 * x**2, np.eye(n), 4.6),
         "spread": (line, np.diag(spread**2), 3.0),
         "serial": (line, 0.72**lag, 3.0)}
rows = {}
for name, (mu, V, target) in cases.items():
    b = C @ X.T @ mu
    cov = C @ X.T @ V @ X @ C                             # Theorem 3.1.1
    s2 = (np.trace(M @ V) + mu @ M @ mu) / (n - 2)        # Theorem 3.1.2
    rows[name] = [b[1] - 2, np.sqrt(cov[1, 1]), np.sqrt(s2 * C[1, 1]),
                  a @ b - target, np.sqrt(a @ cov @ a), np.sqrt(s2 * a @ C @ a)]
print(pd.DataFrame(rows, index=["slope: bias", "slope: true SD", "slope: reported SE",
                                "mean at 1: bias", "mean at 1: true SD", "mean at 1: reported SE"]).round(3).abs().to_string())

# --- Section 5.2: coverage by simulation ---
rng = np.random.default_rng(2026)
reps = 100_000
q = stats.t.ppf(0.975, n - 2)

def coverage(name):
    mu, V, target = cases.get(name, cases["none"])
    if name == "skewed":
        eps = rng.exponential(size=(reps, n)) - 1; new = rng.exponential(size=reps) - 1
    else:
        eps = rng.standard_normal((reps, n)) @ np.linalg.cholesky(V).T; new = rng.standard_normal(reps)
    y = mu + eps
    b = y @ X @ C
    s2 = np.sum((y - b @ X.T)**2, axis=1) / (n - 2)
    fit, h = b @ a, a @ C @ a
    fresh = target + new * (spread[-1] if name == "spread" else 1)
    return [np.mean(np.abs(b[:, 1] - 2) <= q * np.sqrt(s2 * C[1, 1])),
            np.mean(np.abs(fit - target) <= q * np.sqrt(s2 * h)),
            np.mean(np.abs(fit - fresh) <= q * np.sqrt(s2 * (1 + h)))]

table = {name: coverage(name) for name in ["none", "curve", "spread", "serial", "skewed"]}
print((100 * pd.DataFrame(table, index=["slope", "mean at 1", "new case at 1"])).round(1).to_string())

import matplotlib.pyplot as plt
draw = np.random.default_rng(31)
fig, axes = plt.subplots(2, 2, figsize=(6.8, 5.0), sharex=True)
for ax, (name, title) in zip(axes.flat, [("curve", "curved mean (A1)"), ("spread", "unequal variances (A2)"),
                                         ("serial", "serial correlation (A3)"), ("skewed", "skewed errors (A4)")]):
    mu, V, _ = cases.get(name, cases["none"])
    eps = draw.exponential(size=n) - 1 if name == "skewed" else np.linalg.cholesky(V) @ draw.standard_normal(n)
    y = mu + (0.4 if name == "curve" else 1) * eps
    b = C @ X.T @ y
    ax.axhline(0, color="#475569", linewidth=1)
    ax.plot(x, y - X @ b, "o-" if name == "serial" else "o", color="#1d4ed8", markersize=4, linewidth=0.8)
    ax.set_title(title, fontsize=10)
for ax in axes[1]: ax.set_xlabel("x")
for ax in axes[:, 0]: ax.set_ylabel("residual")
plt.tight_layout()
plt.show()

# --- Section 5.3: the car model ---
cols = ["mpg", "cylinders", "displacement", "horsepower", "weight",
        "acceleration", "model_year", "origin", "car_name"]
auto = pd.read_csv("data/auto-mpg.data", sep=r"\s+", header=None,
                   names=cols, na_values="?", quotechar='"').dropna().reset_index(drop=True)
Z = np.column_stack([np.ones(len(auto)), auto["weight"] / 1000, auto["horsepower"] / 100, auto["model_year"] - 76,
                     auto["origin"] == 2, auto["origin"] == 3]).astype(float)
u = 100 / auto["mpg"].to_numpy()
D = np.linalg.inv(Z.T @ Z)
e = u - Z @ (D @ Z.T @ u)
lev = np.sum((Z @ D) * Z, axis=1)
print(f"cars {len(u)}, largest leverage {lev.max():.3f}, average leverage {lev.mean():.3f}")
print(f"skewness {stats.skew(e):.2f}, excess kurtosis {stats.kurtosis(e):.2f}")
print(f"correlation of neighbouring residuals in the file: {np.corrcoef(e[1:], e[:-1])[0, 1]:.2f}")
maker = auto["car_name"].str.split().str[0]
sizes = maker.value_counts()
keep = maker.isin(sizes[sizes >= 5].index).to_numpy()
g, r = maker[keep].to_numpy(), pd.Series(e[keep])
N, k = len(g), len(set(g))
means, m = r.groupby(g).mean(), r.groupby(g).size()
msb = np.sum(m * (means - r.mean())**2) / (k - 1)
msw = np.sum((r - means.loc[g].to_numpy())**2) / (N - k)
m0 = (N - np.sum(m**2) / N) / (k - 1)
print(f"{k} makers with 5 or more cars, {N} cars: intraclass correlation {(msb - msw) / (msb + (m0 - 1) * msw):.2f}")
