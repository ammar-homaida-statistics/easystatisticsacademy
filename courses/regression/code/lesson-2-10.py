# Regression Analysis: From Foundations to Mastery — Lesson 2.10
# https://easystatisticsacademy.com/courses/regression/
# Data: Auto MPG, Quinlan (1993), UCI ML Repository, https://doi.org/10.24432/C5859H (CC BY 4.0).
# Download auto-mpg.data from the UCI page and save it as data/auto-mpg.data next to this script.

"""Lesson 2.10 — Interaction Terms
 Standalone script. Run from the lesson folder (data/auto-mpg.data).
"""

import numpy as np
import pandas as pd
from scipy import stats

cols = ["mpg", "cylinders", "displacement", "horsepower", "weight",
        "acceleration", "model_year", "origin", "car_name"]
auto = pd.read_csv("data/auto-mpg.data", sep=r"\s+", header=None,
                   names=cols, na_values="?", quotechar='"').dropna().reset_index(drop=True)
auto["w"], auto["hp"] = auto["weight"] / 1000, auto["horsepower"] / 100
auto["region"] = auto["origin"].map({1: "USA", 2: "Europe", 3: "Japan"})
y = auto["mpg"].to_numpy()

def ols(columns, y=y):
    X = np.column_stack([np.ones(len(y))] + list(columns.values()))
    C = np.linalg.inv(X.T @ X); b = C @ X.T @ y; e = y - X @ b
    m = len(y) - X.shape[1]; s2 = e @ e / m; se = np.sqrt(s2 * np.diag(C))
    table = pd.DataFrame({"estimate": b, "SE": se, "t": b / se, "p": 2 * stats.t.sf(abs(b / se), m)},
                         index=["(intercept)"] + list(columns))
    return {"table": table.round(4), "b": b, "cov": s2 * C, "sse": e @ e, "m": m, "fit": X @ b}

def partial_f(reduced, full):
    q = reduced["m"] - full["m"]; F = (reduced["sse"] - full["sse"]) / q / (full["sse"] / full["m"])
    return f"F = {F:.2f} on {q} and {full['m']} df, p = {stats.f.sf(F, q, full['m']):.2g}"

D = {g: (auto["region"] == g).astype(float) for g in ["Europe", "Japan"]}
w = auto["w"]
parallel = ols({"w": w, **D})
full = ols({"w": w, **D, "w:Europe": w * D["Europe"], "w:Japan": w * D["Japan"]})
print(full["table"].to_string())
print("equal slopes:", partial_f(parallel, full))
print("one line:    ", partial_f(ols({"w": w}), full))
for g, d in auto.groupby("region"):
    slope, intercept = np.polyfit(d["w"], d["mpg"], 1)
    print(f"{g:6s} alone: intercept {intercept:.4f}, slope {slope:.4f}")

import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6.8, 3.8))
style = {"USA": ("#1d4ed8", "o", "-"), "Europe": ("#0d9488", "s", "--"), "Japan": ("#c2410c", "^", ":")}
for g, (colour, marker, line) in style.items():
    d = auto[auto["region"] == g]; x = np.array([d["w"].min(), d["w"].max()])
    ax.scatter(d["w"], d["mpg"], s=12, alpha=0.35, color=colour, marker=marker)
    ax.plot(x, np.polyval(np.polyfit(d["w"], d["mpg"], 1), x), line, color=colour, linewidth=2.5, label=g)
ax.set_xlabel("weight (1000 lb)"); ax.set_ylabel("mpg"); ax.legend(frameon=False)
plt.tight_layout()
plt.show()

# Uses auto, ols, stats, np and pd from Section 5.1 (run that code first).
w, hp = auto["w"], auto["hp"]
fit = ols({"w": w, "hp": hp, "w:hp": w * hp})
print(fit["table"].to_string())
b, V, q = fit["b"], fit["cov"], stats.t.ppf(0.975, fit["m"])
h = np.array([0.7, 1.0, 1.5, 2.0])
slope = b[1] + b[3] * h
se = np.sqrt(V[1, 1] + 2 * h * V[1, 3] + h**2 * V[3, 3])
print(pd.DataFrame({"hp": 100 * h, "slope": slope, "SE": se, "lower": slope - q * se,
                    "upper": slope + q * se}).round(2).to_string(index=False))

# Uses auto, ols, fit, w and hp from Sections 5.1 and 5.2 (run that code first).
cw, ch = w - w.mean(), hp - hp.mean()
centred = ols({"cw": cw, "ch": ch, "cw:ch": cw * ch})
print(centred["table"].to_string())
print(f"means: weight {w.mean():.3f}, hp {hp.mean():.3f}; largest change of a fitted value {abs(fit['fit'] - centred['fit']).max():.1e}")
print(f"correlation of w and product: raw {np.corrcoef(w, w * hp)[0, 1]:.2f}, centred {np.corrcoef(cw, cw * ch)[0, 1]:.2f}")
for name, x in {"raw weight": w, "centred weight": cw}.items():
    print(f"main effect of hp left out, {name}: SSE = {ols({'x': x, 'x:hp': x * hp})['sse']:.1f}")

# Self-contained: two parallel lines; how often does the test find an interaction?
import numpy as np
from scipy import stats

n, R = 60, 100_000; d = np.repeat([0.0, 1.0], n // 2); x = np.tile(np.linspace(2, 5, n // 2), 2)
rng = np.random.default_rng(2026)
Y = 2 * x + 1.0 * d + rng.standard_normal((R, n))
def reject(*columns):                          # last column: the product x * d
    X = np.column_stack([np.ones(n), *columns]); C = np.linalg.inv(X.T @ X); m = n - X.shape[1]
    b = Y @ X @ C; s2 = ((Y - b @ X.T)**2).sum(axis=1) / m
    return np.mean(abs(b[:, -1] / np.sqrt(s2 * C[-1, -1])) > stats.t.ppf(0.975, m))
print(f"x, d, x*d:       {reject(x, d, x * d):.4f}")
print(f"x, x*d only:     {reject(x, x * d):.4f}")
