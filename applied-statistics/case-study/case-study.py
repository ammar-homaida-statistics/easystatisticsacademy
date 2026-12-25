# Case study: are male Adelie penguins heavier than their partners? (pandas and SciPy)
# https://easystatisticsacademy.com/applied-statistics/case-study/
import pandas as pd
from scipy import stats

## Step 2: import and check
url = "https://easystatisticsacademy.com/applied-statistics/case-study/adelie-pairs.csv"
d = pd.read_csv(url)
print(d.shape)
print(d.isna().sum())
print(d.groupby(["year", "nest"]).size().value_counts())

## Step 3: one row per pair
ok = d.dropna(subset=["sex", "mass_g"])
p = ok[ok["sex"] == "male"].merge(ok[ok["sex"] == "female"],
                                  on=["year", "island", "nest"], suffixes=("_m", "_f"))
p["diff"] = p["mass_g_m"] - p["mass_g_f"]
print(len(p))

## Step 5: look at the differences
print(p["diff"].describe())
print((p["diff"] > 0).sum())
print(p["mass_g_m"].corr(p["mass_g_f"]))
# p["diff"].plot.hist(bins=range(-190, 1611, 200))

## Step 6: estimate
result = stats.ttest_rel(p["mass_g_m"], p["mass_g_f"])
print(p["diff"].mean(), result.statistic, result.df, result.pvalue)
print(result.confidence_interval())
print(100 * p["diff"].mean() / p["mass_g_f"].mean())

## Step 7: sensitivity analyses
def ci(x):
    low, high = stats.ttest_1samp(x, 0).confidence_interval()
    return len(x), round(x.mean()), round(low), round(high)

for island, g in p.groupby("island"):
    print(island, ci(g["diff"]))
both = d.groupby(["year", "nest"])["mass_g"].agg(lambda m: abs(m.iloc[1] - m.iloc[0]))
used = pd.MultiIndex.from_frame(p[["year", "nest"]])
left_out = both[~both.index.isin(used)].dropna()
print(ci(pd.concat([p["diff"], -left_out])))
welch = stats.ttest_ind(p["mass_g_m"], p["mass_g_f"], equal_var=False).confidence_interval()
print(round(welch.low), round(welch.high))
