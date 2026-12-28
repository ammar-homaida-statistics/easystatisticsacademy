# Simple linear regression in Python (pandas, SciPy, Matplotlib)
# https://easystatisticsacademy.com/software/simple-linear-regression/

## Step 1: load and look
import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats

url = "https://easystatisticsacademy.com/software/simple-linear-regression/deliveries.csv"
d = pd.read_csv(url)
print(d[["distance_km", "minutes"]].describe().round(2))
d = d.dropna(subset=["minutes"])
print(len(d))
plt.scatter(d["distance_km"], d["minutes"])
plt.show()

## Step 2: fit the line
x, y = d["distance_km"], d["minutes"]
n = len(d)
fit = stats.linregress(x, y)
t = stats.t.ppf(0.975, n - 2)
print(f"intercept {fit.intercept:.3f}, SE {fit.intercept_stderr:.3f}")
print(f"slope {fit.slope:.3f}, SE {fit.stderr:.3f}, p = {fit.pvalue:.1e}")
low, high = fit.slope - t * fit.stderr, fit.slope + t * fit.stderr
print(f"95% CI for the slope: {low:.2f} to {high:.2f}")
fitted = fit.intercept + fit.slope * x
resid = y - fitted
s = (sum(resid**2) / (n - 2)) ** 0.5
print(f"residual SD {s:.3f}, R-squared {fit.rvalue**2:.3f}")

## Step 3: check the residuals
plt.scatter(fitted, resid)
plt.axhline(0)
plt.show()
third = pd.cut(fitted.rank(), 3, labels=["low", "middle", "high"]).rename("fitted")
print(resid.groupby(third, observed=True).agg(["mean", "std"]).round(1))
sxx = sum((x - x.mean()) ** 2)
standardized = resid / (s * (1 - 1 / n - (x - x.mean()) ** 2 / sxx) ** 0.5)
print(round(standardized.min(), 2), round(standardized.max(), 2))

## Step 4: predict
x0 = 10
mean = fit.intercept + fit.slope * x0
h = 1 / n + (x0 - x.mean()) ** 2 / sxx
half_mean = t * s * h**0.5
half_new = t * s * (1 + h) ** 0.5
print(f"mean time {mean:.1f}, 95% CI {mean - half_mean:.1f} to {mean + half_mean:.1f}")
print(f"one delivery: {mean - half_new:.1f} to {mean + half_new:.1f}")

## Step 5: numbers for the report
print(f"slope {fit.slope:.2f} min per km, 95% CI {low:.2f} to {high:.2f}, "
      f"n = {n}, R-squared = {fit.rvalue**2:.2f}")
