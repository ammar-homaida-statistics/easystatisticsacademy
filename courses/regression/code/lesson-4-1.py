# Lesson 4.1: Selection Criteria. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: five models, four criteria ---
from itertools import combinations
import numpy as np
import pandas as pd

cols = ["mpg", "cylinders", "displacement", "horsepower", "weight",
        "acceleration", "model_year", "origin", "car_name"]
auto = pd.read_csv("data/auto-mpg.data", sep=r"\s+", header=None,
                   names=cols, na_values="?", quotechar='"').dropna().reset_index(drop=True)
y = 100 / auto["mpg"].to_numpy()                          # gallons per 100 miles
n = len(y)
terms = {"w": [auto["weight"] / 1000], "hp": [auto["horsepower"] / 100],
         "year": [auto["model_year"] - 76], "disp": [auto["displacement"] / 100],
         "cyl": [auto["cylinders"]], "acc": [auto["acceleration"]],
         "origin": [auto["origin"] == 2, auto["origin"] == 3]}

def sse_k(names):                                         # error sum of squares, number of coefficients
    X = np.column_stack([np.ones(n)] + [np.asarray(v, float) for t in names for v in terms[t]])
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    return np.sum((y - X @ b)**2), X.shape[1]

sst = np.sum((y - y.mean())**2)
sse_full, k_full = sse_k(terms)
s2_full = sse_full / (n - k_full)

def criteria(names):
    sse, k = sse_k(names)
    aic = n * np.log(2 * np.pi * sse / n) + n + 2 * (k + 1)
    return {"model": " ".join(names), "k": k, "R2": 1 - sse / sst,
            "adjR2": 1 - (sse / (n - k)) / (sst / (n - 1)), "Cp": sse / s2_full - n + 2 * k,
            "AIC": aic, "BIC": aic + (np.log(n) - 2) * (k + 1)}

five = [["w"], ["w", "hp", "year"], ["w", "hp", "year", "origin"],
        ["w", "hp", "year", "disp", "cyl", "origin"], list(terms)]
show = {"R2": "{:.4f}".format, "adjR2": "{:.4f}".format, "Cp": "{:.1f}".format,
        "AIC": "{:.1f}".format, "BIC": "{:.1f}".format}
print(pd.DataFrame([criteria(m) for m in five]).to_string(index=False, formatters=show))

# --- Section 5.2: all 128 models ---
table = pd.DataFrame([criteria(m) for r in range(8) for m in combinations(terms, r)])
print("models:", len(table))
for c in ["adjR2", "Cp", "AIC", "BIC"]:
    best = table.loc[table[c].idxmax() if c == "adjR2" else table[c].idxmin()]
    print(f"best {c}: {best['model']}")
near = table.assign(dAIC=table["AIC"] - table["AIC"].min(), dBIC=table["BIC"] - table["BIC"].min())
print(near.nsmallest(5, "BIC")[["model", "k", "dAIC", "dBIC"]].round(1).to_string(index=False))

# --- Section 5.2: the figure ---
import matplotlib.pyplot as plt
fig, axes = plt.subplots(1, 2, figsize=(8, 4.2), sharey=True)
for ax, c, d in zip(axes, ["AIC", "BIC"], ["dAIC", "dBIC"]):
    ax.plot(near["k"], near[d], "o", color="#1d4ed8", alpha=0.45, markersize=5)
    low = near.groupby("k")[d].min()
    ax.plot(low.index, low, color="#b45309", linewidth=2)
    ax.plot(near.loc[near[d].idxmin(), "k"], 0, "D", color="#b45309", markersize=9)
    ax.set_xlabel("number of coefficients"); ax.set_title(c)
axes[0].set_ylim(-3, 60); axes[0].set_ylabel("distance from the best model")
plt.tight_layout()
plt.show()
