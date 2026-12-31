# Case study: horse-kick deaths and the Poisson model (Python)

## Step 2
import numpy as np
import pandas as pd
from scipy import stats

url = "https://easystatisticsacademy.com/probability/case-study/horse-kicks.csv"
d = pd.read_csv(url)
print(d.shape)
print(d["deaths"].sum())
print(d["deaths"].value_counts().sort_index())

## Step 3
m = d["deaths"].mean()
v = d["deaths"].var()
print(f"mean {m:.3f}, variance {v:.3f}, ratio {v / m:.3f}")

## Step 5
n = len(d)
expected = n * np.append(stats.poisson.pmf(range(4), m), stats.poisson.sf(3, m))
print(pd.DataFrame({"deaths": ["0", "1", "2", "3", "4+"],
                    "observed": np.bincount(d["deaths"]),
                    "expected": expected.round(1)}).to_string(index=False))

## Step 6
D = ((d["deaths"] - m)**2).sum() / m
print(f"D = {D:.1f}, df = {n - 1}, p = {stats.chi2.sf(D, n - 1):.3f}")
rng = np.random.default_rng(157)
for ratio in (1.1, 1.2, 1.3):
    y = rng.negative_binomial(m / (ratio - 1), 1 / ratio, (10000, n))
    D_new = y.var(axis=1, ddof=1) * (n - 1) / y.mean(axis=1)
    print(ratio, round(np.mean(D_new > stats.chi2.ppf(0.95, n - 1)), 2))

## Step 7
print(d.groupby("corps", sort=False)["deaths"].sum().to_string())

def part(data, group):
    total = data.groupby(group)["deaths"].sum()
    x = ((total - total.mean())**2).sum() / total.mean()
    df = len(total) - 1
    print(f"{group}: chi-square {x:.2f}, df {df}, p {stats.chi2.sf(x, df):.3f}")

part(d, "corps")
part(d, "year")

## Step 8
ten = d[d["standard"] == "yes"]
m10 = ten["deaths"].mean()
print(np.bincount(ten["deaths"]))
print(f"mean {m10:.3f}, variance {ten['deaths'].var():.3f}")
print((200 * np.append(stats.poisson.pmf(range(4), m10), stats.poisson.sf(3, m10))).round(1))
part(ten, "corps")
part(ten, "year")

## Step 9
p4 = stats.poisson.sf(3, m)
print(f"one {p4:.4f}, any {1 - (1 - p4)**n:.4f}")
total = d["deaths"].sum()
low, high = stats.chi2.ppf(0.025, 2 * total) / 2 / n, stats.chi2.ppf(0.975, 2 * total + 2) / 2 / n
print(f"{low:.2f} to {high:.2f}")
