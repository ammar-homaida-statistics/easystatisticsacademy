# Two categorical variables in Python (pandas, SciPy)
# https://easystatisticsacademy.com/software/two-categorical-variables/

## Step 1: load and count
import pandas as pd
from scipy import stats

url = "https://easystatisticsacademy.com/software/two-categorical-variables/mentoring.csv"
d = pd.read_csv(url)
print(pd.crosstab(d["program"], d["passed"].fillna("missing")))
d = d.dropna(subset=["passed"])

## Step 2: table and percentages
tab = pd.crosstab(d["program"], d["passed"])[["yes", "no"]]
print(tab)
print((100 * tab.div(tab.sum(axis=1), axis=0)).round(1))

## Step 3: difference and ratio with intervals
x1, x2 = (int(v) for v in tab["yes"])
n1, n2 = (int(v) for v in tab.sum(axis=1))
p1, p2 = x1 / n1, x2 / n2
w1 = stats.binomtest(x1, n1).proportion_ci(method="wilson")
w2 = stats.binomtest(x2, n2).proportion_ci(method="wilson")
rd = p1 - p2
low = rd - ((p1 - w1.low) ** 2 + (w2.high - p2) ** 2) ** 0.5
high = rd + ((w1.high - p1) ** 2 + (p2 - w2.low) ** 2) ** 0.5
print(f"difference {100 * rd:.1f}, 95% CI {100 * low:.1f} to {100 * high:.1f}")

rr = stats.contingency.relative_risk(x1, n1, x2, n2)
ci = rr.confidence_interval()
print(f"ratio {rr.relative_risk:.2f}, 95% CI {ci.low:.2f} to {ci.high:.2f}")

## Step 4: test
test = stats.chi2_contingency(tab, correction=False)
print(test.expected_freq.round(2))
print(f"chi-square = {test.statistic:.4f}, df = {test.dof}, p = {test.pvalue:.5f}")
print(f"Fisher p = {stats.fisher_exact(tab).pvalue:.5f}")

## Step 5: numbers for the report
print(f"difference {100 * rd:.1f} points, 95% CI {100 * low:.1f} to {100 * high:.1f}, "
      f"chi-square({test.dof}) = {test.statistic:.2f}, p = {test.pvalue:.3f}")
