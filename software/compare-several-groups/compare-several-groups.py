# Comparing several groups in Python (pandas, Matplotlib, SciPy)
# https://easystatisticsacademy.com/software/compare-several-groups/

## Step 1: load and look
import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats

url = "https://easystatisticsacademy.com/software/compare-several-groups/study-methods.csv"
d = pd.read_csv(url).dropna(subset=["score"])
order = ["reread", "notes", "quiz"]
groups = [d.loc[d["method"] == m, "score"] for m in order]
table = d.groupby("method")["score"].agg(["count", "mean", "std"])
print(table.loc[order].round(2))
plt.boxplot(groups)
plt.xticks([1, 2, 3], order)
plt.show()

## Step 2: one-way ANOVA
n, k = len(d), len(groups)
ss_between = sum(len(g) * (g.mean() - d["score"].mean()) ** 2 for g in groups)
ss_within = sum(((g - g.mean()) ** 2).sum() for g in groups)
ms_within = ss_within / (n - k)
print(f"between: SS {ss_between:.1f}, df {k - 1}, MS {ss_between / (k - 1):.1f}")
print(f"within:  SS {ss_within:.1f}, df {n - k}, MS {ms_within:.1f}")
res = stats.f_oneway(*groups)
print(f"F = {res.statistic:.3f}, p = {res.pvalue:.4f}")

## Step 3: check the assumptions, then Welch's version
fitted = d.groupby("method")["score"].transform("mean")
resid = d["score"] - fitted
size = d.groupby("method")["score"].transform("count")
plt.scatter(fitted, resid)
plt.axhline(0)
plt.show()
stats.probplot(resid, plot=plt)
plt.show()
standardized = resid / (ms_within * (1 - 1 / size)) ** 0.5
print(round(standardized.min(), 2), round(standardized.max(), 2))
w = stats.f_oneway(*groups, equal_var=False)
print(f"Welch: F = {w.statistic:.2f}, p = {w.pvalue:.4f}")

## Step 4: which groups differ?
tukey = stats.tukey_hsd(*groups)
ci = tukey.confidence_interval()
for i, j in [(1, 0), (2, 0), (2, 1)]:
    print(f"{order[i]}-{order[j]}: {tukey.statistic[i, j]:.3f} "
          f"({ci.low[i, j]:.3f} to {ci.high[i, j]:.3f}), p = {tukey.pvalue[i, j]:.3f}")

## Step 5: numbers for the report
ss_total = ss_between + ss_within
eta2 = ss_between / ss_total
omega2 = (ss_between - (k - 1) * ms_within) / (ss_total + ms_within)
print(f"F({k - 1}, {n - k}) = {res.statistic:.2f}, p = {res.pvalue:.4f}, "
      f"eta squared {eta2:.2f}, omega squared {omega2:.2f}")
