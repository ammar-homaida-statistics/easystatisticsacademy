# Comparing two groups in Python (pandas, SciPy, Matplotlib)
# https://easystatisticsacademy.com/software/compare-two-groups/

## Step 1: load and count
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

url = "https://easystatisticsacademy.com/software/compare-two-groups/study-habits-clean.csv"
d = pd.read_csv(url)
print(pd.crosstab(d["mode"], d["score"].isna()))
d = d.dropna(subset=["score"])

## Step 2: plot the values
plt.scatter(d["mode"], d["score"])
plt.ylabel("Exam score")
plt.show()
print(d.groupby("mode")["score"].agg(["min", "max"]))

## Step 3: Welch test and confidence interval
campus = d.loc[d["mode"] == "campus", "score"]
online = d.loc[d["mode"] == "online", "score"]
result = stats.ttest_ind(campus, online, equal_var=False)
ci = result.confidence_interval()
print(f"t = {result.statistic:.4f}, df = {result.df:.3f}, p = {result.pvalue:.5f}")
print(f"95% CI: {ci.low:.4f} to {ci.high:.4f}")

## Step 4: effect size
n1, n2 = len(campus), len(online)
diff = campus.mean() - online.mean()
sp = (((n1 - 1) * campus.var() + (n2 - 1) * online.var()) / (n1 + n2 - 2)) ** 0.5
hedges = diff / sp * (1 - 3 / (4 * (n1 + n2) - 9))
print(f"difference {diff:.2f}, pooled SD {sp:.2f}, d {diff / sp:.2f}, g {hedges:.2f}")

## Step 5: numbers for the report
print(f"difference {diff:.1f}, 95% CI {ci.low:.1f} to {ci.high:.1f}, "
      f"t({result.df:.2f}) = {result.statistic:.2f}, p = {result.pvalue:.3f}")
print(pd.__version__)
