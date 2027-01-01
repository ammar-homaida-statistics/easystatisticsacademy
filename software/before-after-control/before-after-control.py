# Before and after with a control group in Python (pandas, SciPy, statsmodels)
# https://easystatisticsacademy.com/software/before-after-control/

## Step 1: load and look
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

url = "https://easystatisticsacademy.com/software/before-after-control/reading.csv"
d = pd.read_csv(url)
print(d.groupby("group")["after"].agg(["size", "count"]))
d = d.dropna()
d["change"] = d["after"] - d["before"]
columns = ["before", "after", "change"]
print(d.groupby("group")[columns].mean().round(1))
print(d.groupby("group")[columns].std().round(1))
for name, g in d.groupby("group"):
    print(name, round(g["before"].corr(g["after"]), 2))

## Step 2: the change within each group
for name, g in d.groupby("group"):
    t = stats.ttest_rel(g["after"], g["before"])
    ci = t.confidence_interval()
    print(f"{name}: {g['change'].mean():.2f} ({ci.low:.2f} to {ci.high:.2f}), p = {t.pvalue:.1e}")

## Step 3: compare the groups
fits = {"after only": smf.ols("after ~ group", data=d).fit(),
        "change": smf.ols("change ~ group", data=d).fit(),
        "ancova": smf.ols("after ~ before + group", data=d).fit()}
term = "group[T.course]"
rows = {k: [f.params[term], f.bse[term], *f.conf_int().loc[term], f.pvalues[term]] for k, f in fits.items()}
print(pd.DataFrame(rows, index=["effect", "SE", "low", "high", "p"]).T.round(3))
ancova = fits["ancova"]
print(ancova.params.round(3).to_dict())

## Step 4: check the model
slopes = smf.ols("after ~ before * group", data=d).fit()
term2 = "before:group[T.course]"
print(round(slopes.params[term2], 3), round(slopes.bse[term2], 3), round(slopes.pvalues[term2], 3))
print(ancova.resid.groupby(d["group"]).std().round(1).to_dict())
t = ancova.get_influence().resid_studentized_external
print(round(t.min(), 2), round(t.max(), 2))

## Step 5: numbers for the report
at = pd.DataFrame({"before": d["before"].mean(), "group": ["control", "course"]})
pred = ancova.get_prediction(at).summary_frame()
print(at["before"].round(1).tolist(), pred[["mean", "mean_ci_lower", "mean_ci_upper"]].round(1).to_string(), sep="\n")
e = rows["ancova"]
print(f"difference {e[0]:.1f} words per minute (95% CI {e[2]:.1f} to {e[3]:.1f}), p = {e[4]:.3f}")
