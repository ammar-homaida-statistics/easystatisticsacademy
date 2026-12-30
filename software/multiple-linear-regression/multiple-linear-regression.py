# Multiple linear regression in Python (pandas, Matplotlib, statsmodels)
# https://easystatisticsacademy.com/software/multiple-linear-regression/

## Step 1: load and look
import matplotlib.pyplot as plt
import pandas as pd
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm

url = "https://easystatisticsacademy.com/software/multiple-linear-regression/tours.csv"
d = pd.read_csv(url)
print(d[["distance_km", "parcels", "minutes"]].describe().round(2))
print(d["traffic"].value_counts().to_dict())
d = d.dropna()
print(len(d))
print(round(d["distance_km"].corr(d["parcels"]), 2))
pd.plotting.scatter_matrix(d[["minutes", "distance_km", "parcels"]])
plt.show()

## Step 2: fit the model
fit = smf.ols("minutes ~ distance_km + parcels + traffic", data=d).fit()
table = pd.DataFrame({"estimate": fit.params, "SE": fit.bse, "t": fit.tvalues})
print(table.round(3))
print(fit.pvalues.map("{:.2e}".format).to_string())
print(fit.conf_int().round(2).to_string(header=["low", "high"]))
print(f"residual SD {fit.mse_resid ** 0.5:.3f}, adjusted R2 {fit.rsquared_adj:.3f}")

## Step 3: compare with the simple regression
simple = smf.ols("minutes ~ distance_km", data=d).fit()
print(f"simple {simple.params['distance_km']:.2f}, "
      f"multiple {fit.params['distance_km']:.2f}")
f = anova_lm(simple, fit).iloc[1]
print(f"F({f['df_diff']:.0f}, {f['df_resid']:.0f}) = {f['F']:.2f}, p = {f['Pr(>F)']:.1e}")

## Step 4: check the model
plt.scatter(fit.fittedvalues, fit.resid)
plt.axhline(0)
plt.show()
print(fit.resid.groupby(d["traffic"]).std().round(1).to_dict())
standardized = fit.get_influence().resid_studentized_internal
print(round(standardized.min(), 2), round(standardized.max(), 2))
others = smf.ols("distance_km ~ parcels + traffic", data=d).fit()
print(round(1 / (1 - others.rsquared), 2))

## Step 5: predict
new = pd.DataFrame({"distance_km": [10], "parcels": [6], "traffic": ["rush"]})
p = fit.get_prediction(new).summary_frame(alpha=0.05).iloc[0]
print(f"mean {p['mean']:.1f}, 95% CI {p['mean_ci_lower']:.1f} to {p['mean_ci_upper']:.1f}")
print(f"one tour: {p['obs_ci_lower']:.1f} to {p['obs_ci_upper']:.1f}")

## Step 6: numbers for the report
ci = fit.conf_int()
for name in fit.params.index[1:]:
    print(f"{name}: {fit.params[name]:.2f} "
          f"(95% CI {ci.loc[name, 0]:.2f} to {ci.loc[name, 1]:.2f})")
