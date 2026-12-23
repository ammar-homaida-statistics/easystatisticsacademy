# Regression Analysis: From Foundations to Mastery — Lesson 2.8
# https://easystatisticsacademy.com/courses/regression/
# Data: Auto MPG, Quinlan (1993), UCI ML Repository, https://doi.org/10.24432/C5859H (CC BY 4.0).
# Download auto-mpg.data from the UCI page and save it as data/auto-mpg.data next to this script.

"""Lesson 2.8 — The ANOVA Table and Sums of Squares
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

def sse(names):
    X = np.column_stack([np.ones(n)] + [auto[v] for v in names])
    e = y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
    return e @ e

names = ["w", "model_year", "hp"]; p = len(names); m = n - p - 1
SST, SSE = sse([]), sse(names); SSR = SST - SSE; MSE = SSE / m
F = SSR / p / MSE
print(pd.DataFrame({"df": [p, m, n - 1], "SS": [SSR, SSE, SST], "MS": [SSR / p, MSE, np.nan]},
                   index=["regression", "error", "total"]).round(3).to_string())
print(f"F = {F:.2f}, R2 = {SSR / SST:.4f}, F from R2 = {(SSR / SST / p) / ((1 - SSR / SST) / m):.2f}")

# Uses sse, stats, pd, MSE, SSR and m from Section 5.1 (run that code first).
def sequential(order):
    steps = [sse(order[:j]) for j in range(len(order) + 1)]
    return pd.Series(-np.diff(steps), index=order)

partial = pd.Series({v: sse([u for u in names if u != v]) - SSE for v in names})
table = pd.DataFrame({"weight first": sequential(["w", "model_year", "hp"]),
                      "horsepower first": sequential(["hp", "model_year", "w"]),
                      "partial": partial}).loc[names]
print(table.round(2).to_string())
print("column sums:", table.sum().round(2).to_dict(), " SSR =", round(SSR, 2))
print("partial F:", (partial / MSE).round(2).to_dict())
print("partial p:", {v: float(f"{stats.f.sf(f, 1, m):.2g}") for v, f in (partial / MSE).items()})

import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6.8, 2.9))
label = {"w": "weight", "model_year": "model year", "hp": "horsepower"}
colour = {"w": "#1d4ed8", "model_year": "#0d9488", "hp": "#c2410c"}
hatch = {"w": "", "model_year": "//", "hp": ".."}
for row, order in enumerate((["w", "model_year", "hp"], ["hp", "model_year", "w"])):
    left = 0
    for v, ss in sequential(order).items():
        ax.barh(1 - row, ss, left=left, color=colour[v], hatch=hatch[v], edgecolor="white",
                label=label[v] if row == 0 else None)
        left += ss
ax.set_yticks([1, 0], ["weight,\nyear, hp", "hp, year,\nweight"])
ax.set_xlabel("sequential sum of squares (total = SSR)")
ax.legend(frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.2))
plt.tight_layout()
plt.show()

# Self-contained: twelve observations in an unbalanced 2 x 2 layout.
import pandas as pd
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm

d = pd.DataFrame({"A": ["a1"] * 5 + ["a2"] * 7,
                  "B": ["b1"] * 4 + ["b2"] + ["b1"] * 2 + ["b2"] * 5,
                  "y": [10, 12, 14, 12, 20, 13, 15, 17, 19, 18, 18, 18]})
print(d.groupby(["A", "B"])["y"].agg(["size", "mean"]).to_string())
AB, BA = smf.ols("y ~ A * B", d).fit(), smf.ols("y ~ B * A", d).fit()
zero = smf.ols("y ~ C(A, Sum) * C(B, Sum)", d).fit()
tables = {"Type I, A first": anova_lm(AB), "Type I, B first": anova_lm(BA),
          "Type II": anova_lm(AB, typ=2), "Type III, sum-to-zero": anova_lm(zero, typ=3),
          "typ=3, treatment coding": anova_lm(AB, typ=3)}
for name, t in tables.items():
    t = t.rename(index={"C(A, Sum)": "A", "C(B, Sum)": "B", "C(A, Sum):C(B, Sum)": "A:B", "B:A": "A:B"})
    print(f"{name:24s}", "  ".join(f"{k}: SS {t.loc[k, 'sum_sq']:6.3f}, p {t.loc[k, 'PR(>F)']:.4f}" for k in ("A", "B", "A:B")))

# Self-contained: only B has an effect; how often is A declared significant?
import numpy as np
from scipy import stats

size = [16, 4, 8, 20]
A, B = np.repeat([0, 0, 1, 1], size), np.repeat([0, 1, 0, 1], size)
n, R = len(A), 10_000; crit = stats.f.ppf(0.95, 1, n - 3); one = np.ones(n)
def sse(X, Y):
    Q = np.linalg.qr(np.column_stack(X))[0]
    return (Y**2).sum(axis=1) - ((Y @ Q)**2).sum(axis=1)
rng = np.random.default_rng(2026)
Y = 1.0 * B + rng.standard_normal((R, n))
full = sse([one, A, B], Y); mse = full / (n - 3)
first = (sse([one], Y) - sse([one, A], Y)) / mse                # SS(A)
last = (sse([one, B], Y) - full) / mse                          # SS(A | B)
print(f"A declared significant: entered first {np.mean(first > crit):.3f}, after B {np.mean(last > crit):.3f}")
