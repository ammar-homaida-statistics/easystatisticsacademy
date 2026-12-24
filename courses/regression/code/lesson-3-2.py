# Lesson 3.2: Residuals, Leverage and the Hat Matrix. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: leverage ---
import numpy as np
import pandas as pd
from scipy import stats

cols = ["mpg", "cylinders", "displacement", "horsepower", "weight",
        "acceleration", "model_year", "origin", "car_name"]
auto = pd.read_csv("data/auto-mpg.data", sep=r"\s+", header=None,
                   names=cols, na_values="?", quotechar='"').dropna().reset_index(drop=True)
X = np.column_stack([np.ones(len(auto)), auto["weight"] / 1000, auto["horsepower"] / 100, auto["model_year"] - 76,
                     auto["origin"] == 2, auto["origin"] == 3]).astype(float)
y = 100 / auto["mpg"].to_numpy()                          # gallons per 100 miles
n, k = X.shape                                            # k = p + 1
Q, _ = np.linalg.qr(X)
h = np.sum(Q**2, axis=1)                                  # leverage without the n x n matrix H
print(f"sum {h.sum():.4f}, average {h.mean():.4f}, 2k/n = {2 * k / n:.4f}: {np.sum(h > 2 * k / n)} cars above it")
show = auto[["car_name", "model_year", "weight", "horsepower"]].assign(leverage=h.round(3))
print(show.sort_values("leverage", ascending=False).head(4).to_string(index=False))
P = X[:, 1:]; dev = P - P.mean(axis=0)
d2 = np.sum(dev @ np.linalg.inv(np.cov(P.T)) * dev, axis=1)
print(f"largest difference from 1/n + d^2/(n - 1): {np.max(np.abs(h - 1 / n - d2 / (n - 1))):.1e}")

# --- Section 5.2: residuals and outliers ---
e = y - Q @ (Q.T @ y)
df = n - k
s2 = e @ e / df
r = e / np.sqrt(s2 * (1 - h))                             # standardized (internal)
t = r * np.sqrt((df - 1) / (df - r**2))                   # studentized (external)
out = auto[["car_name", "mpg"]].assign(fitted_mpg=(100 / (y - e)).round(1), e=e.round(2), leverage=h.round(3),
                                       r=r.round(2), t=t.round(2))
print(out.iloc[np.argsort(-np.abs(t))[:4]].to_string(index=False))
i = np.argmax(np.abs(t))
p_one = 2 * stats.t.sf(abs(t[i]), df - 1)
print(f"largest |t| = {abs(t[i]):.2f}: p = {p_one:.1e}, Bonferroni p = {min(1, n * p_one):.1e}")
print(f"Bonferroni limit {stats.t.ppf(1 - 0.025 / n, df - 1):.2f}; |t| > 2: {np.sum(np.abs(t) > 2)} cars, expected {n * 2 * stats.t.sf(2, df - 1):.0f}")
print(f"correlation of e with fitted values {abs(np.corrcoef(e, y - e)[0, 1]):.2f}, with y {np.corrcoef(e, y)[0, 1]:.2f}")

import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6.8, 4.0))
ax.scatter(h, t, s=12, alpha=0.45, color="#475569")
limit = stats.t.ppf(1 - 0.025 / n, df - 1)
for v in (-limit, limit): ax.axhline(v, color="#c2410c", linestyle="--", linewidth=1.5)
ax.axvline(2 * k / n, color="#1d4ed8", linestyle=":", linewidth=1.5)
for j, name, dx in [(np.argmax(h), "buick estate wagon", -6), (i, "hi 1200d", 6)]:
    ax.scatter(h[j], t[j], s=40, color="#c2410c")
    ax.annotate(name, (h[j], t[j]), xytext=(dx, 8), textcoords="offset points", ha="right" if dx < 0 else "left")
ax.set_ylim(-4.6, 6); ax.set_xlabel("leverage"); ax.set_ylabel("studentized residual")
plt.tight_layout()
plt.show()

# --- Section 5.3: leaving one car out ---
def without(j):
    keep = np.arange(n) != j
    b = np.linalg.lstsq(X[keep], y[keep], rcond=None)[0]
    res = y[keep] - X[keep] @ b
    return b, y[j] - X[j] @ b, np.sqrt(res @ res / (df - 1))

b_all = np.linalg.lstsq(X, y, rcond=None)[0]
for j in (i, np.argmax(h)):
    b, error, s = without(j)
    print(f"{auto['car_name'][j]}: e = {e[j]:.3f}, e/(1 - h) = {e[j] / (1 - h[j]):.3f}, refitted {error:.3f}, "
          f"t = {t[j]:.3f}, refitted {e[j] / (s * np.sqrt(1 - h[j])):.3f}")
    print(f"   weight coefficient {b_all[1]:.3f} -> {b[1]:.3f}, horsepower {b_all[2]:.3f} -> {b[2]:.3f}")
press = np.sum((e / (1 - h))**2)
print(f"SSE {e @ e:.1f}, PRESS {press:.1f}; error for the data {np.sqrt(e @ e / n):.3f}, for left-out cars {np.sqrt(press / n):.3f}")
