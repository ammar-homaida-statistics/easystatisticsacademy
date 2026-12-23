# Regression Analysis: From Foundations to Mastery — Lesson 2.7
# https://easystatisticsacademy.com/courses/regression/
# Data: Auto MPG, Quinlan (1993), UCI ML Repository, https://doi.org/10.24432/C5859H (CC BY 4.0).
# Download auto-mpg.data from the UCI page and save it as data/auto-mpg.data next to this script.

"""Lesson 2.7 — Hypothesis Tests and Model Comparison
 Standalone script. Run from the lesson folder (data/auto-mpg.data).
"""

import numpy as np
import pandas as pd
from scipy import stats

cols = ["mpg", "cylinders", "displacement", "horsepower", "weight",
        "acceleration", "model_year", "origin", "car_name"]
auto = pd.read_csv("data/auto-mpg.data", sep=r"\s+", header=None,
                   names=cols, na_values="?", quotechar='"').dropna().reset_index(drop=True)
auto["w"], auto["hp"], auto["disp"] = auto["weight"] / 1000, auto["horsepower"] / 100, auto["displacement"] / 100
y = auto["mpg"].to_numpy(); n = len(y)

def fit(data, names, response="mpg"):
    X = np.column_stack([np.ones(len(data))] + [data[v] for v in names])
    C = np.linalg.inv(X.T @ X); b = C @ X.T @ data[response].to_numpy()
    e = data[response].to_numpy() - X @ b
    return b, C, e @ e, len(data) - X.shape[1]              # estimates, (X'X)^-1, SSE, df

b, C, SSE_F, m = fit(auto, ["w", "model_year", "hp", "disp", "acceleration"])
_, _, SSE_R, m_R = fit(auto, ["w", "model_year"])
se = np.sqrt(SSE_F / m * np.diag(C)); t = b / se
print(pd.DataFrame({"estimate": b, "se": se, "t": t, "p": 2 * stats.t.sf(np.abs(t), m)},
      index=["intercept", "weight", "year", "horsepower", "displacement", "acceleration"]).round(4).to_string())
q = m_R - m
F = (SSE_R - SSE_F) / q / (SSE_F / m)
print(f"SSE reduced = {SSE_R:.2f}, SSE full = {SSE_F:.2f}, F = {F:.4f} on {q} and {m} df, "
      f"p = {stats.f.sf(F, q, m):.4f}, critical value = {stats.f.ppf(0.95, q, m):.3f}")
SST = ((y - y.mean())**2).sum()
adj = lambda SSE, df: 1 - (SSE / df) / (SST / (n - 1))
print(f"R2: {1 - SSE_R / SST:.5f} -> {1 - SSE_F / SST:.5f}; adjusted R2: {adj(SSE_R, m_R):.5f} -> {adj(SSE_F, m):.5f}")

# The same F from the estimates of the full model only (Theorem 2.7.1)
L = np.hstack([np.zeros((3, 3)), np.eye(3)])
d = L @ b
print(f"F from Theorem 2.7.1 = {d @ np.linalg.solve(L @ C @ L.T, d) / q / (SSE_F / m):.4f}")

# Uses auto, fit, np, pd and stats from Section 5.1 (run that code first).
cars73 = auto[auto["model_year"] == 73]
b73, C73, SSE73, m73 = fit(cars73, ["disp", "w"])
se73 = np.sqrt(SSE73 / m73 * np.diag(C73)); t73 = b73 / se73
y73 = cars73["mpg"].to_numpy(); SST73 = ((y73 - y73.mean())**2).sum()
print(f"n = {len(y73)}, correlation of displacement and weight = {np.corrcoef(cars73['disp'], cars73['w'])[0, 1]:.3f}")
print(pd.DataFrame({"estimate": b73, "se": se73, "t": t73, "p": 2 * stats.t.sf(np.abs(t73), m73)},
      index=["intercept", "displacement", "weight"]).round(4).to_string())
F73 = (SST73 - SSE73) / 2 / (SSE73 / m73)
print(f"SST = {SST73:.2f}, SSE = {SSE73:.2f}, F = {F73:.2f} on 2 and {m73} df, p = {stats.f.sf(F73, 2, m73):.1e}")
bw, Cw, SSEw, mw = fit(cars73, ["w"])
print(f"weight alone: slope = {bw[1]:.3f}, t = {bw[1] / np.sqrt(SSEw / mw * Cw[1, 1]):.2f}")

# Uses auto, y, n, fit, np and stats from Section 5.1 (run that code first).
b2, C2, S2, m2 = fit(auto, ["w", "model_year"])
print("estimates:", b2[1:].round(4))
for theta in ([-6.5, 0.75], [-6.0, 0.75]):
    d = b2[1:] - theta
    F2 = d @ np.linalg.solve(C2[1:, 1:], d) / 2 / (S2 / m2)
    print(f"H0: slopes = {theta}: F = {F2:.3f}, p = {stats.f.sf(F2, 2, m2):.4f}")
# The same test as a comparison of models: subtract the hypothesised part and fit the intercept only
r = y - (-6.0 * auto["w"] + 0.75 * auto["model_year"]).to_numpy()
S_R = ((r - r.mean())**2).sum()
print(f"restricted SSE = {S_R:.2f}, F = {(S_R - S2) / 2 / (S2 / m2):.3f}")

# Self-contained: reads the 392 predictor rows and needs nothing from earlier sections.
import numpy as np
import pandas as pd
from scipy import stats

cols = ["mpg", "cylinders", "displacement", "horsepower", "weight",
        "acceleration", "model_year", "origin", "car_name"]
auto = pd.read_csv("data/auto-mpg.data", sep=r"\s+", header=None,
                   names=cols, na_values="?", quotechar='"').dropna().reset_index(drop=True)
auto["w"], auto["hp"], auto["disp"] = auto["weight"] / 1000, auto["horsepower"] / 100, auto["displacement"] / 100
X = np.column_stack([np.ones(len(auto)), auto["w"], auto["model_year"], auto["hp"], auto["disp"], auto["acceleration"]])
n = len(X); q, m, sigma, R = 3, n - 6, 3.43, 10_000
QF, QR = np.linalg.qr(X)[0], np.linalg.qr(X[:, :3])[0]
sse = lambda Q, Y: (Y**2).sum(axis=1) - ((Y @ Q)**2).sum(axis=1)
W = np.linalg.inv(X.T @ X)[3:, 3:]; crit = stats.f.ppf(0.95, q, m)
rng = np.random.default_rng(2026)
for extra in (np.zeros(3), np.array([-2.0, -1.0, 0.0])):
    mu = X @ np.r_[-14.3, -6.63, 0.757, extra]
    Y = mu + sigma * rng.standard_normal((R, n))
    sF = sse(QF, Y); F = (sse(QR, Y) - sF) / q / (sF / m)
    lam = extra @ np.linalg.solve(W, extra) / sigma**2
    power = stats.ncf.sf(crit, q, m, lam) if lam > 0 else 0.05
    print(f"lambda = {lam:.2f}: rejected {np.mean(F > crit):.4f} (theory {power:.4f}), F > 1 in {np.mean(F > 1):.4f}")
print(f"P(F > 1) under H0 = {stats.f.sf(1, q, m):.4f}")

x = np.linspace(0.001, 12, 600)
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6.8, 3.8))
ax.plot(x, stats.f.pdf(x, q, m), color="black", linewidth=2, label="all three slopes zero")
ax.plot(x, stats.ncf.pdf(x, q, m, lam), color="#1d4ed8", linewidth=2, linestyle="--", label="slopes (-2, -1, 0)")
ax.axvline(crit, color="#c2410c", linestyle=":", linewidth=2, label=f"critical value {crit:.2f}")
ax.set_xlabel("F statistic"); ax.set_ylabel("density"); ax.set_ylim(bottom=0); ax.legend(frameon=False)
plt.tight_layout()
plt.show()
