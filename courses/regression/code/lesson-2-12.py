# Regression Analysis: From Foundations to Mastery — Lesson 2.12
# https://easystatisticsacademy.com/courses/regression/
# Data: Auto MPG, Quinlan (1993), UCI ML Repository, https://doi.org/10.24432/C5859H (CC BY 4.0).
# Download auto-mpg.data from the UCI page and save it as data/auto-mpg.data next to this script.

"""Lesson 2.12 — Case Study: Weight and Fuel Use
 Standalone script. Run from the lesson folder (data/auto-mpg.data).
"""

import numpy as np
import pandas as pd
from scipy import stats

cols = ["mpg", "cylinders", "displacement", "horsepower", "weight",
        "acceleration", "model_year", "origin", "car_name"]
auto = pd.read_csv("data/auto-mpg.data", sep=r"\s+", header=None,
                   names=cols, na_values="?", quotechar='"').dropna().reset_index(drop=True)
raw = pd.read_csv("data/auto-mpg.data", sep=r"\s+", header=None, names=cols, na_values="?", quotechar='"')
auto["w"], auto["hp"], auto["year"] = auto["weight"] / 1000, auto["horsepower"] / 100, auto["model_year"] - 76
auto["region"] = auto["origin"].map({1: "USA", 2: "Europe", 3: "Japan"})
auto["use"] = 100 / auto["mpg"]              # gallons per 100 miles
print(f"cars: {len(raw)}, complete: {len(auto)}, missing horsepower: {raw['horsepower'].isna().sum()}")
print(auto.groupby("region")[["use", "w", "hp"]].mean().round(2).assign(cars=auto["region"].value_counts()).to_string())
print(auto[["use", "w", "hp", "year"]].corr().round(2).to_string())

# Uses auto, np, pd and stats from Section 5.1 (run that code first).
def ols(columns, y):
    X = np.column_stack([np.ones(len(y))] + list(columns.values()))
    C = np.linalg.inv(X.T @ X); b = C @ X.T @ y; e = y - X @ b
    n, k = X.shape; m = n - k; s2 = e @ e / m; se = np.sqrt(s2 * np.diag(C))
    table = pd.DataFrame({"estimate": b, "SE": se, "t": b / se, "p": 2 * stats.t.sf(abs(b / se), m)},
                         index=["(intercept)"] + list(columns))
    aic = n * np.log(e @ e / n) + n * (1 + np.log(2 * np.pi)) + 2 * (k + 1)
    return {"table": table.round(4), "X": X, "b": b, "C": C, "cov": s2 * C, "e": e,
            "sse": e @ e, "m": m, "s": np.sqrt(s2), "fit": X @ b, "aic": aic}

def reset(columns, y):                       # add powers of the fitted values, partial F-test
    small = ols(columns, y); f = (small["fit"] - small["fit"].mean()) / small["fit"].std()
    big = ols({**columns, "fit^2": f**2, "fit^3": f**3}, y)
    F = (small["sse"] - big["sse"]) / 2 / (big["sse"] / big["m"])
    return f"F = {F:.2f} on 2 and {big['m']} df, p = {stats.f.sf(F, 2, big['m']):.2g}"

base = {"w": auto["w"], "hp": auto["hp"], "year": auto["year"],
        "Europe": (auto["region"] == "Europe").astype(float), "Japan": (auto["region"] == "Japan").astype(float)}
base = {k: v.to_numpy() for k, v in base.items()}
mpg, use = auto["mpg"].to_numpy(), auto["use"].to_numpy()
curved = {**base, "w^2": base["w"]**2, "hp^2": base["hp"]**2}
print("mpg, straight lines:       ", reset(base, mpg))
print("log(mpg), straight lines:  ", reset(base, np.log(mpg)))
print("mpg, w^2 and hp^2 added:   ", reset(curved, mpg))
print("gallons/100 mi, straight:  ", reset(base, use))

def cv_rmse(columns, y, back, folds):        # error in mpg for cars that were left out
    X = np.column_stack([np.ones(len(y))] + list(columns.values())); err = np.empty(len(y))
    for k in np.unique(folds):
        out = folds == k; b = np.linalg.lstsq(X[~out], y[~out], rcond=None)[0]
        err[out] = mpg[out] - back(X[out] @ b)
    return np.sqrt(np.mean(err**2))
rng = np.random.default_rng(2026); same = lambda v: v
splits = [rng.permutation(np.arange(len(mpg)) % 10) for _ in range(50)]
for name, args in {"mpg, straight": (base, mpg, same), "mpg, curved": (curved, mpg, same),
                   "log(mpg)": (base, np.log(mpg), np.exp), "gallons/100 mi": (base, use, lambda v: 100 / v)}.items():
    print(f"{name:15s} CV error {np.mean([cv_rmse(*args, f) for f in splits]):.2f} mpg")

# Uses base, use, ols, auto, np, pd and stats from Sections 5.1 and 5.2 (run that code first).
fit = ols(base, use); X, e, C = fit["X"], fit["e"], fit["C"]
h = np.sum(X @ C * X, axis=1); n, p = X.shape
r2_aux = 1 - ols(base, e**2)["sse"] / np.sum((e**2 - np.mean(e**2))**2)
print(f"Breusch-Pagan (Koenker form): {n * r2_aux:.1f} on {p - 1} df, p = {stats.chi2.sf(n * r2_aux, p - 1):.2g}")
hc3 = C @ (X.T * (e / (1 - h))**2) @ X @ C
q = stats.t.ppf(0.975, fit["m"]); se = np.sqrt(np.diag(hc3))
table = fit["table"][["estimate", "SE"]].assign(HC3=se, lower=fit["b"] - q * se, upper=fit["b"] + q * se)
print(table.round(3).to_string())
print(f"sigma-hat {fit['s']:.3f}, R^2 {1 - fit['sse'] / np.sum((use - use.mean())**2):.3f}")
vif = {k: 1 / (1 - (1 - ols({j: v for j, v in base.items() if j != k}, base[k])["sse"]
                   / np.sum((base[k] - base[k].mean())**2))) for k in base}
print("VIF:", ", ".join(f"{k} {v:.1f}" for k, v in vif.items()))
cook = e**2 * h / (p * fit["s"]**2 * (1 - h)**2); i = np.argmax(cook)
keep = np.arange(n) != i
less = ols({k: v[keep] for k, v in base.items()}, use[keep])
print(f"largest Cook's distance {cook[i]:.3f}: {auto['car_name'][i]}; slope of w without it {less['b'][1]:.3f}")

import matplotlib.pyplot as plt
fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.4))
for ax, y, title in zip(axes, (auto["mpg"].to_numpy(), use), ("Response: mpg", "Response: gallons per 100 miles")):
    f = ols(base, y); order = np.argsort(f["fit"])
    ax.scatter(f["fit"], f["e"] / f["s"], s=9, alpha=0.4, color="#1d4ed8"); ax.axhline(0, color="#0f172a", linewidth=1)
    bins = np.array_split(order, 12)
    ax.plot([f["fit"][k].mean() for k in bins], [np.mean(f["e"][k] / f["s"]) for k in bins], color="#c2410c", linewidth=2.5)
    ax.set_title(title, fontsize=10); ax.set_xlabel("fitted value")
axes[0].set_ylabel("residual / sigma-hat")
plt.tight_layout()
plt.show()

# Uses base, use, ols, fit, hc3, np, stats from Sections 5.1 to 5.3 (run that code first).
for name, cols_ in {"weight only": ["w"], "weight, horsepower": ["w", "hp"], "all predictors": list(base)}.items():
    f = ols({k: base[k] for k in cols_}, use)
    print(f"{name:19s} slope of weight {f['b'][1]:.2f}, SE {np.sqrt(f['cov'][1, 1]):.2f}")
x0 = np.array([1, 3.0, 1.0, 0, 0, 0])        # 3000 lb, 100 hp, model year 1976, USA
q = stats.t.ppf(0.975, fit["m"]); centre = x0 @ fit["b"]
mean = centre + np.array([-1, 1]) * q * np.sqrt(x0 @ hc3 @ x0)
new = centre + np.array([-1, 1]) * q * fit["s"] * np.sqrt(1 + x0 @ fit["C"] @ x0)
print(f"fitted {centre:.2f} gallons/100 mi; mean {mean[0]:.2f} to {mean[1]:.2f}; one car {new[0]:.2f} to {new[1]:.2f}")
print(f"in mpg: fitted {100 / centre:.1f}; one car {100 / new[1]:.1f} to {100 / new[0]:.1f}")
light = fit["fit"] < np.quantile(fit["fit"], 1 / 3); heavy = fit["fit"] > np.quantile(fit["fit"], 2 / 3)
print(f"residual SD: lowest third {fit['e'][light].std():.2f}, highest third {fit['e'][heavy].std():.2f}")
