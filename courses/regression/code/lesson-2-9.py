# Regression Analysis: From Foundations to Mastery — Lesson 2.9
# https://easystatisticsacademy.com/courses/regression/
# Data: Auto MPG, Quinlan (1993), UCI ML Repository, https://doi.org/10.24432/C5859H (CC BY 4.0).
# Download auto-mpg.data from the UCI page and save it as data/auto-mpg.data next to this script.

"""Lesson 2.9 — Categorical Predictors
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

def dummies(reference):
    return {g: (auto["region"] == g).astype(float) for g in ["USA", "Europe", "Japan"] if g != reference}

print(auto.groupby("region").agg(n=("mpg", "size"), mpg=("mpg", "mean"), w=("w", "mean")).round(3).to_string())
print(ols(dummies("USA"))["table"].to_string())
usa = ols({"w": auto["w"], **dummies("USA")})
print(usa["table"].to_string())

import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6.8, 3.8))
style = {"USA": ("#1d4ed8", "o", "-"), "Europe": ("#0d9488", "s", "--"), "Japan": ("#c2410c", "^", ":")}
for g, (colour, marker, line) in style.items():
    d = auto[auto["region"] == g]; x = np.array([d["w"].min(), d["w"].max()])
    shift = {"USA": 0, "Europe": usa["b"][2], "Japan": usa["b"][3]}[g]
    ax.scatter(d["w"], d["mpg"], s=12, alpha=0.35, color=colour, marker=marker)
    ax.plot(x, usa["b"][0] + shift + usa["b"][1] * x, line, color=colour, linewidth=2.5, label=g)
ax.set_xlabel("weight (1000 lb)"); ax.set_ylabel("mpg"); ax.legend(frameon=False)
plt.tight_layout()
plt.show()

# Uses auto, ols, dummies and usa from Section 5.1 (run that code first).
japan = ols({"w": auto["w"], **dummies("Japan")})
print(japan["table"].to_string())
print(f"largest change of a fitted value: {abs(usa['fit'] - japan['fit']).max():.1e}")
print(f"SSE: {usa['sse']:.2f} and {japan['sse']:.2f}")

# Japan - Europe from the first fit: difference, SE and t
L = np.array([0, 0, -1, 1]); d = L @ usa["b"]; se = np.sqrt(L @ usa["cov"] @ L)
print(f"Japan - Europe: {d:.4f}, SE {se:.4f}, t = {d / se:.4f}")

# Uses auto, ols, partial_f and usa from Section 5.1 (run that code first).
print("region given weight: ", partial_f(ols({"w": auto["w"]}), usa))
code = auto["origin"].astype(float)
number = ols({"w": auto["w"], "code": code})
print(number["table"].to_string())
print("factor against codes:", partial_f(number, usa))
other = ols({"w": auto["w"], "code": code.map({1: 1.0, 2: 3.0, 3: 2.0})})
print(f"SSE with codes 1, 2, 3: {number['sse']:.2f}; with codes 1, 3, 2: {other['sse']:.2f}")

# Self-contained: six groups with equal means; how often is something declared significant?
import numpy as np
from scipy import stats

k, size, R = 6, 10, 100_000; m = k * (size - 1)
rng = np.random.default_rng(2026)
Y = rng.standard_normal((R, k, size))
means = Y.mean(axis=2); mse = Y.var(axis=2, ddof=1).mean(axis=1)
t = (means[:, 1:] - means[:, :1]) / np.sqrt(mse * 2 / size)[:, None]     # five dummies, group 1 is the reference
F = size * means.var(axis=1, ddof=1) / mse
print(f"at least one of the {k - 1} t-tests: {np.mean((abs(t) > stats.t.ppf(0.975, m)).any(axis=1)):.4f}")
print(f"partial F-test of the factor:    {np.mean(F > stats.f.ppf(0.95, k - 1, m)):.4f}")
