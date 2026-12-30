# Lesson 4.3: The Bias-Variance Tradeoff. Run from the folder that contains data/auto-mpg.data.

# --- Section 5.1: bias and variance of nine models ---
import numpy as np
import pandas as pd

cols = ["mpg", "cylinders", "displacement", "horsepower", "weight",
        "acceleration", "model_year", "origin", "car_name"]
auto = pd.read_csv("data/auto-mpg.data", sep=r"\s+", header=None,
                   names=cols, na_values="?", quotechar='"').dropna()
hp = np.sort(auto["horsepower"].to_numpy())

# The curve and sigma come from a fit to the cars. From here on we treat them as the truth.
Z = np.column_stack([np.ones(len(auto)), 1 / auto["horsepower"]])
b, sse = np.linalg.lstsq(Z, auto["mpg"], rcond=None)[:2]
sigma = np.sqrt(sse[0] / (len(auto) - 2))
print(f"true mean = {b[0]:.3f} + {b[1]:.1f} / horsepower, sigma = {sigma:.3f}")

def truth(x):
    return b[0] + b[1] / x

def basis(x, degree):                                     # powers of the scaled horsepower
    return np.vander((x - 100) / 50, degree + 1, increasing=True)

def parts(x, degree):                                     # average squared bias and variance at the cars in x
    Q = np.linalg.qr(basis(x, degree))[0]
    m = truth(x)
    return np.mean((m - Q @ (Q.T @ m))**2), sigma**2 * (degree + 1) / len(x)

sizes = {14: hp[14::28], 56: hp[3::7], 392: hp}           # evenly spread through the sorted cars
table = pd.DataFrame(index=pd.RangeIndex(9, name="degree"))
for n, x in sizes.items():
    p = np.array([parts(x, d) for d in range(9)])
    table[f"bias2_{n}"], table[f"var_{n}"], table[f"sum_{n}"] = p[:, 0], p[:, 1], p.sum(axis=1)
print(table.round(3).to_string())
print("smallest sum at degree", [int(table[f"sum_{n}"].idxmin()) for n in sizes])

# --- Section 5.2: one car at a time ---
x = sizes[56]

def at(point, degree):                                    # bias and standard deviation of the fitted value
    X, x0 = basis(x, degree), basis(np.array([point]), degree)
    a = (x0 @ np.linalg.pinv(X)).ravel()                  # fitted value = a'y
    return a @ truth(x) - truth(point), sigma * np.sqrt(a @ a)

for point in (100.0, 220.0):
    for degree in (1, 3, 6):
        bias, sd = at(point, degree)
        print(f"{point:.0f} hp, degree {degree}: bias {bias:6.2f}, sd {sd:5.2f}, bias^2 + variance {bias**2 + sd**2:6.2f}")

# --- Section 5.3: choosing the degree from one sample ---
rng = np.random.default_rng(154)
Q = [np.linalg.qr(basis(x, d))[0] for d in range(9)]
h = np.array([np.sum(q**2, axis=1) for q in Q])
chosen, error, fixed = [], [], []
for _ in range(20000):
    y = truth(x) + rng.normal(0, sigma, len(x))
    fits = np.array([q @ (q.T @ y) for q in Q])
    loo = np.mean(((y - fits) / (1 - h))**2, axis=1)      # leave-one-out error (Lesson 4.2)
    miss = np.mean((fits - truth(x))**2, axis=1)          # distance from the true curve
    chosen.append(np.argmin(loo))
    error.append(miss[chosen[-1]])
    fixed.append(miss[3])
print("share of samples for degrees 0 to 8:", np.round(np.bincount(chosen, minlength=9) / 20000, 3))
print(f"average squared distance from the true curve: chosen {np.mean(error):.2f}, always degree 3 {np.mean(fixed):.2f}")

import matplotlib.pyplot as plt
fig, axes = plt.subplots(1, 3, figsize=(10, 3.8), sharey=True)
for ax, n in zip(axes, sizes):
    s = table.loc[1:7]
    ax.bar(s.index, s[f"bias2_{n}"], color="#1d4ed8", label="squared bias")
    ax.bar(s.index, s[f"var_{n}"], bottom=s[f"bias2_{n}"], color="#f59e0b", label="variance")
    ax.set_title(f"n = {n}, best degree {table[f'sum_{n}'].idxmin()}")
    ax.set_xlabel("degree of the polynomial")
axes[0].set_ylabel("average over the cars")
axes[0].legend()
plt.tight_layout()
plt.show()
