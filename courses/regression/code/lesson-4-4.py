# Lesson 4.4: Validation on New Data. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: two rules fitted to the cars of 1970 to 1978 ---
import numpy as np
import pandas as pd
from scipy import stats

cols = ["mpg", "cylinders", "displacement", "horsepower", "weight",
        "acceleration", "model_year", "origin", "car_name"]
auto = pd.read_csv("data/auto-mpg.data", sep=r"\s+", header=None,
                   names=cols, na_values="?", quotechar='"').dropna()
auto["gp100m"] = 100 / auto["mpg"]                        # gallons per 100 miles
old, new = auto[auto["model_year"] <= 78], auto[auto["model_year"] >= 79]

def design(d, year):                                      # weight and horsepower, with or without the year
    X = [np.ones(len(d)), d["weight"] / 1000, d["horsepower"] / 100]
    return np.column_stack(X + [d["model_year"] - 76] if year else X)

rules = {}
for name, year in (("without year", False), ("with year", True)):
    X, y = design(old, year), old["gp100m"].to_numpy()
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    h = np.sum(X * np.linalg.solve(X.T @ X, X.T).T, axis=1)
    loo = np.sqrt(np.mean(((y - X @ b) / (1 - h))**2))
    rules[name] = b
    print(f"{name}: coefficients {np.round(b, 3)}, leave-one-out RMSE {loo:.3f}")

# --- Section 5.2: the cars of 1979 to 1982 ---
def validate(y, p):
    r = y - p
    slope, intercept = np.polyfit(p, y, 1)
    return {"cars": len(y), "RMSE": np.sqrt(np.mean(r**2)), "mean error": r.mean(),
            "SD of errors": r.std(), "intercept": intercept, "slope": slope}

y_new = new["gp100m"].to_numpy()
pred = {name: design(new, name == "with year") @ b for name, b in rules.items()}
print(pd.DataFrame({name: validate(y_new, p) for name, p in pred.items()}).round(3).to_string())

# --- Section 5.3: how certain is this? ---
maker = new["car_name"].str.split().str[0].replace(
    {"vw": "volkswagen", "vokswagen": "volkswagen", "maxda": "mazda", "chevy": "chevrolet", "mercedes-benz": "mercedes"})
for name, p in pred.items():
    r = y_new - p
    m, g = len(r), maker.nunique()
    simple = r.std(ddof=1) / np.sqrt(m)
    group = np.sqrt(g / (g - 1) * np.sum(pd.Series(r - r.mean(), index=new.index).groupby(maker).sum()**2)) / m
    rmse = np.sqrt(np.mean(r**2))
    se = np.std(r**2, ddof=1) / np.sqrt(m) / (2 * rmse)
    print(f"{name}: mean error {r.mean():.3f}, SE {simple:.3f}, SE by {g} makers {group:.3f}; "
          f"RMSE {rmse:.3f}, SE {se:.3f}")
errors = pd.DataFrame({name: y_new - p for name, p in pred.items()}).groupby(new["model_year"].to_numpy())
print(errors.mean().assign(cars=errors.size()).round(2).to_string())

# --- Section 5.4: update with 1979, test on 1980 to 1982 ---
first = (new["model_year"] == 79).to_numpy()
for name, p in pred.items():
    shift = np.mean(y_new[first] - p[first])
    before, after = y_new[~first] - p[~first], y_new[~first] - p[~first] - shift
    print(f"{name}: shift {shift:.3f}; 1980 to 1982: RMSE {np.sqrt(np.mean(before**2)):.3f} before, "
          f"{np.sqrt(np.mean(after**2)):.3f} after, mean error {before.mean():.3f} and {after.mean():.3f}")

import matplotlib.pyplot as plt
fig, axes = plt.subplots(1, 2, figsize=(10, 4.6), sharex=True, sharey=True)
for ax, (name, p) in zip(axes, pred.items()):
    ax.scatter(p, y_new, s=16, color="#0f766e", alpha=0.7)
    line = np.array([2, 6.5])
    ax.plot(line, line, color="#334155", linewidth=1.6, label="prediction = observation")
    slope, intercept = np.polyfit(p, y_new, 1)
    ax.plot(line, intercept + slope * line, color="#b45309", linestyle="--", linewidth=2, label="calibration line")
    ax.set_title(f"Rule {name}")
    ax.set_xlabel("predicted gallons per 100 miles")
axes[0].set_ylabel("observed gallons per 100 miles")
axes[0].legend(loc="upper left")
plt.tight_layout()
plt.show()
