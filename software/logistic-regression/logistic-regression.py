# Logistic regression in Python (pandas, SciPy, statsmodels)
# https://easystatisticsacademy.com/software/logistic-regression/

## Step 1: load and look
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

url = "https://easystatisticsacademy.com/software/logistic-regression/exam.csv"
d = pd.read_csv(url)
print(d["hours"].describe().round(2).to_string())
print(d["course"].value_counts().to_dict(), d["passed"].value_counts().to_dict())
d = d.dropna()
print(len(d))
d["y"] = (d["passed"] == "yes").astype(int)
groups = pd.cut(d["hours"], [0, 5, 10, 15, 30])
print(d.groupby(groups, observed=True)["y"].agg(["size", "mean"]).round(2))

## Step 2: fit the model
fit = smf.logit("y ~ hours + course", data=d).fit(disp=0)
table = pd.DataFrame({"estimate": fit.params, "SE": fit.bse, "z": fit.tvalues})
print(table.round(3))
print(fit.pvalues.map("{:.2e}".format).to_string())

## Step 3: odds ratios
ratios = np.exp(pd.concat([fit.params, fit.conf_int()], axis=1))
ratios.columns = ["OR", "low", "high"]
print(ratios.iloc[1:].round(2))
print(round(np.exp(5 * fit.params["hours"]), 2))

## Step 4: check the model
without = smf.logit("y ~ hours", data=d).fit(disp=0)
lr = 2 * (fit.llf - without.llf)
print(f"LR = {lr:.3f}, p = {stats.chi2.sf(lr, 1):.5f}")
curved = smf.logit("y ~ hours + course + I(hours**2)", data=d).fit(disp=0)
print(round(stats.chi2.sf(2 * (curved.llf - fit.llf), 1), 2))
d["p"] = fit.predict(d)
band = pd.cut(d["p"], [0, 0.25, 0.5, 0.75, 1])
print(d.groupby(band, observed=True).agg(
    n=("y", "size"), predicted=("p", "mean"), observed=("y", "mean")).round(2))

## Step 5: predicted probabilities
new = pd.DataFrame({"hours": [5, 10, 10, 15], "course": ["no", "no", "yes", "no"]})
pred = fit.get_prediction(new).summary_frame(alpha=0.05)
print(pred[["predicted", "ci_lower", "ci_upper"]].round(2))

## Step 6: numbers for the report
for name in ratios.index[1:]:
    r = ratios.loc[name]
    print(f"{name}: OR {r['OR']:.2f} (95% CI {r['low']:.2f} to {r['high']:.2f})")
