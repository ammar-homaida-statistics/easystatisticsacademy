# Case study: the sex of Adelie penguins from three body measurements (pandas and statsmodels)
# https://easystatisticsacademy.com/modeling/case-study/
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

## Step 2: import and check
url = "https://easystatisticsacademy.com/modeling/case-study/adelie-sex.csv"
d = pd.read_csv(url)
print(d.isna().sum())
d = d.dropna(subset=["sex"]).copy()
d["male"] = (d["sex"] == "male").astype(int)
d["mass_100g"] = d["mass_g"] / 100
d["id"] = d["year"].astype(str) + " " + d["nest"]
print(d["sex"].value_counts())
print(d["id"].nunique())

## Step 3: look at the measurements
x = ["length_mm", "depth_mm", "mass_g"]
print(d.groupby("sex")[x].mean().T.round(1))
print(d.groupby("sex")[x].std().T.round(1))

## Step 5: fit the model
formula = "male ~ length_mm + depth_mm + mass_100g"
fit = smf.logit(formula, d).fit(disp=0)
print(pd.DataFrame({"b": fit.params, "se": fit.bse, "z": fit.tvalues}).round(3))
odds = np.exp(fit.conf_int().set_axis(["low", "high"], axis=1))
odds.insert(0, "OR", np.exp(fit.params))
print(odds.iloc[1:].round(2))

## Step 6: check the model
curved = smf.logit(formula + " + I(length_mm**2) + I(depth_mm**2) + I(mass_100g**2)", d).fit(disp=0, maxiter=200)
chisq = 2 * (curved.llf - fit.llf)
print(round(chisq, 3), round(stats.chi2.sf(chisq, 3), 3))
fitted = fit.predict(d)
group = pd.cut(fitted, [0, 0.2, 0.8, 1])
print(pd.DataFrame({"birds": fitted.groupby(group, observed=True).size(),
                    "expected": fitted.groupby(group, observed=True).sum().round(1),
                    "males": d["male"].groupby(group, observed=True).sum()}))
pearson = (d["male"] - fitted) / np.sqrt(fitted * (1 - fitted))
odd = pearson.abs().idxmax()
print(d.loc[[odd], ["year", "nest", "sex"] + x])
print(round(fitted[d["male"] == 0].max(), 3))

## Step 7: how well does it work for new nests?
new = pd.Series(index=d.index, dtype=float)
for k in d["id"].unique():
    part = smf.logit(formula, d[d["id"] != k]).fit(disp=0)
    new[d["id"] == k] = part.predict(d[d["id"] == k])

def result(p, y):
    auc = stats.mannwhitneyu(p[y == 1], p[y == 0]).statistic / ((y == 1).sum() * (y == 0).sum())
    return [round(float(v), 3) for v in (((p > 0.5) == y).mean(), auc, ((p - y) ** 2).mean())]

print("same birds", result(fitted, d["male"]))
print("new nests ", result(new, d["male"]))
print(pd.crosstab(d["sex"], np.where(new > 0.5, "male", "female"), colnames=["called"]))
sure = (new < 0.1) | (new > 0.9)
print(sure.sum(), ((new[sure] > 0.5) != d["male"][sure]).sum())
pair = d.assign(new=new).pivot(index="id", columns="sex", values="new").dropna()
print(len(pair), (pair["male"] > pair["female"]).sum())

## Step 8: other reasonable choices
without = smf.logit(formula, d.drop(index=odd)).fit(disp=0)
print(np.exp(without.params.iloc[1:]).round(2))
early = smf.logit(formula, d[d["year"] < 2009]).fit(disp=0)
late = d[d["year"] == 2009]
print(result(early.predict(late), late["male"]))
more = smf.logit(formula + " + flipper_mm", d).fit(disp=0)
print(round(more.params["flipper_mm"], 3), round(more.bse["flipper_mm"], 3), round(more.pvalues["flipper_mm"], 3))
