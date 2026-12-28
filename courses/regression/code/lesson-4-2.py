# Lesson 4.2: Cross-Validation. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: every fold from one fit ---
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

def design(names):
    return np.column_stack([np.ones(n)] + [np.asarray(v, float) for t in names for v in terms[t]])

def fit(names, rows=slice(None)):                         # residuals and an orthonormal basis Q, so H = QQ'
    Q, v = np.linalg.qr(design(names)[rows])[0], y[rows]
    return v - Q @ (Q.T @ v), Q

def cv(model, fold):                                      # mean squared error of the cases left out
    e, Q = model
    total = 0
    for f in np.unique(fold):
        D = fold == f
        total += np.sum(np.linalg.solve(np.eye(D.sum()) - Q[D] @ Q[D].T, e[D])**2)
    return total / n

def loo(model):
    e, Q = model
    return np.mean((e / (1 - np.sum(Q**2, axis=1)))**2)

rng = np.random.default_rng(42)
splits = [rng.permutation(np.arange(n) % 10) for _ in range(100)]
five = [["w"], ["w", "hp", "year"], ["w", "hp", "year", "origin"],
        ["w", "hp", "year", "disp", "cyl", "origin"], list(terms)]
rows = []
for names in five:
    m = fit(names)
    tenfold = [cv(m, s) for s in splits]
    rows.append([" ".join(names), m[1].shape[1], np.mean(m[0]**2), loo(m),
                 np.mean(tenfold), min(tenfold), max(tenfold)])
print(pd.DataFrame(rows, columns=["model", "k", "data", "LOO", "tenfold", "lowest", "highest"])
      .to_string(index=False, float_format="{:.4f}".format))

# --- Section 5.2: choosing among 128 models, and the price of the choice ---
subsets = [list(m) for r in range(8) for m in combinations(terms, r)]
models = [fit(m) for m in subsets]
left_out = np.array([loo(m) for m in models])
for i in np.argsort(left_out)[:4]:
    print(f"{left_out[i]:.4f}  {' '.join(subsets[i])}")
winners = [np.argmin([cv(m, s) for m in models]) for s in splits[:20]]
print("different winners in 20 random splits:", len(set(winners)))

def loss(model):                                          # squared error of each car when it is left out
    return (model[0] / (1 - np.sum(model[1]**2, axis=1)))**2

d = loss(fit(five[1])) - loss(fit(five[4]))
print(f"three predictors minus all seven: {d.mean():.4f}, standard error {d.std(ddof=1) / np.sqrt(n):.4f}")

def recipe(fold):                                         # repeat the whole choice inside every fold
    total = 0
    for f in np.unique(fold):
        D = fold == f
        inner = [fit(m, ~D) for m in subsets]
        best = subsets[np.argmin([loo(m) for m in inner])]
        b = np.linalg.lstsq(design(best)[~D], y[~D], rcond=None)[0]
        total += np.sum((y[D] - design(best)[D] @ b)**2)
    return total / n

honest = [recipe(s) for s in splits[:20]]
print(f"smallest value in the table {left_out.min():.4f}, error of the whole recipe {np.mean(honest):.4f}")

# --- Section 5.3: folds that respect the question ---
spelling = {"chevroelt": "chevrolet", "chevy": "chevrolet", "maxda": "mazda", "toyouta": "toyota",
            "vokswagen": "volkswagen", "vw": "volkswagen", "mercedes": "mercedes-benz"}
maker = auto["car_name"].str.split().str[0].replace(spelling).to_numpy()
year = auto["model_year"].to_numpy()

def forward(names):                                       # fit to the years before, predict the next year
    X, e = design(names), []
    for a in range(76, 83):
        old, new = year < a, year == a
        e.append(y[new] - X[new] @ np.linalg.lstsq(X[old], y[old], rcond=None)[0])
    return np.concatenate(e)

for names in (five[1], five[4]):
    m, e = fit(names), forward(names)
    print(f"{' '.join(names)}: single cars {loo(m):.4f}, whole makers {cv(m, maker):.4f}, next year {np.mean(e**2):.4f}")
print("cars predicted one year ahead:", len(e))

import matplotlib.pyplot as plt
position = np.arange(len(five))
series = [("same data", [np.mean(fit(m)[0]**2) for m in five], "o-", "#64748b"),
          ("single cars left out", [loo(fit(m)) for m in five], "s-", "#1d4ed8"),
          ("whole makers left out", [cv(fit(m), maker) for m in five], "D-", "#b45309")]
plt.figure(figsize=(8, 4.2))
for label, values, style, color in series:
    plt.plot(position[1:], values[1:], style, color=color, label=label)
    plt.plot(position[1:][np.argmin(values[1:])], min(values[1:]), "o", markersize=17, fillstyle="none", color=color)
plt.xticks(position[1:], ["weight,\nhorsepower,\nyear", "+ origin", "+ displacement,\ncylinders", "+ acceleration"])
plt.ylabel("mean squared error")
plt.legend()
plt.tight_layout()
plt.show()
