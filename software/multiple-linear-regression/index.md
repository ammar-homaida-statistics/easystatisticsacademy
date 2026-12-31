---
layout: default
title: "Guide 6: Multiple Linear Regression in R and Python"
description: "Fit a regression with several predictors in R and Python: adjusted slopes, a category, comparison with the simple model, checks, prediction and a report."
permalink: /software/multiple-linear-regression/
sidebar: false
learning_resource: true
translation_pair: software-multiple-linear-regression
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">Software</span>
      <span class="badge">Guide 6</span>
      <span class="badge">R and Python</span>
    </div>
    <h1>Multiple Linear Regression in R and Python</h1>
    <p><a href="/ar/software/multiple-linear-regression/" lang="ar" dir="rtl">اقرأ بالعربية: الانحدار الخطي المتعدد في R وPython</a></p>
    <p class="lead">Use several predictors at once, one of them a category, and finish with a paragraph for a report. Both languages follow the same six steps and give the same numbers.</p>
    <p class="muted-mini">The data are invented: 80 delivery tours of one courier, with the distance in kilometres, the number of parcels, the traffic and the time in minutes.</p>
    <noscript><p class="muted-mini">Without JavaScript the R and Python versions appear one below the other.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/software/">Software overview</a>
      <a class="btn btn-outline" href="/software/simple-linear-regression/">Guide 4: simple linear regression</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="On this page"><details><summary>On this page</summary><ol>
  <li><a href="#start">Before you start</a></li>
  <li><a href="#load">Step 1: Load and look</a></li>
  <li><a href="#fit">Step 2: Fit the model</a></li>
  <li><a href="#compare">Step 3: Compare with the simple regression</a></li>
  <li><a href="#check">Step 4: Check the model</a></li>
  <li><a href="#predict">Step 5: Predict</a></li>
  <li><a href="#report">Step 6: Report</a></li>
  <li><a href="#differences">Where the software can surprise you</a></li>
  <li><a href="#practice">Check yourself</a></li>
  <li><a href="#references">References</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="start">Before you start</h2>
<p>The question: how much longer does a tour take for each additional kilometre, for each additional parcel, and in rush-hour traffic? Longer tours also carry more parcels, so a line on distance alone mixes the two. Multiple regression separates them, as far as the data allow.</p>
<p>The method assumes that the mean time is a sum of the terms in the model, that the errors are independent, and that their spread is constant. The exact intervals also assume normal errors. The guide on <a href="/software/simple-linear-regression/">simple linear regression</a> comes first.</p>
<p>You need R 4.0 or later, or Python 3 with pandas, Matplotlib and statsmodels 0.14 or later. The output below comes from R 4.3.3, pandas 3.0.5 and statsmodels 0.15.0.</p>
<ul>
  <li><a href="/software/multiple-linear-regression/tours.csv" download>Data: tours.csv</a></li>
  <li><a href="/software/multiple-linear-regression/multiple-linear-regression.R" download>R script: multiple-linear-regression.R</a></li>
  <li><a href="/software/multiple-linear-regression/multiple-linear-regression.py" download>Python script: multiple-linear-regression.py</a></li>
</ul>

<h2 id="load">Step 1: Load and look</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>url &lt;- "https://easystatisticsacademy.com/software/multiple-linear-regression/tours.csv"
d &lt;- read.csv(url, stringsAsFactors = TRUE)
summary(d[, -1])
d &lt;- d[complete.cases(d), ]
nrow(d)
round(cor(d$distance_km, d$parcels), 2)
pairs(d[, c("minutes", "distance_km", "parcels")])</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>  distance_km        parcels       traffic      minutes
 Min.   : 1.500   Min.   : 1.000   calm:46   Min.   :13.00
 1st Qu.: 6.500   1st Qu.: 4.000   rush:34   1st Qu.:32.00
 Median : 9.700   Median : 7.000             Median :45.00
 Mean   : 9.536   Mean   : 6.888             Mean   :44.85
 3rd Qu.:12.825   3rd Qu.:10.000             3rd Qu.:57.00
 Max.   :21.400   Max.   :12.000             Max.   :88.00
                                             NA's   :2
[1] 78
[1] 0.7</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import matplotlib.pyplot as plt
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
plt.show()</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>       distance_km  parcels  minutes
count        80.00    80.00    78.00
mean          9.54     6.89    44.85
std           4.62     3.19    16.45
min           1.50     1.00    13.00
25%           6.50     4.00    32.00
50%           9.70     7.00    45.00
75%          12.82    10.00    57.00
max          21.40    12.00    88.00
{'calm': 46, 'rush': 34}
78
0.7</code></pre>
  </div>
</div>
<p>Two tours have no time, so 78 remain. The correlation between distance and parcels is 0.70: tours with many parcels are usually long. This is why the two predictors need one common model.</p>
<svg viewBox="0 0 340 230" role="img" aria-labelledby="mlr-fit-t mlr-fit-d" direction="ltr" style="display:block;width:100%;max-width:520px;height:auto;margin:1rem auto" font-size="13" fill="#102a43"><title id="mlr-fit-t">Tour time against distance and number of parcels</title><desc id="mlr-fit-d">Scatterplot of 78 tours. Tours with many parcels (filled points) lie mostly to the right of and above tours with few parcels (open circles). The simple regression line rises from about 19 minutes at 1.5 km to about 83 minutes at 21.4 km.</desc><text x="40" y="207" text-anchor="middle">0</text><text x="112" y="207" text-anchor="middle">6</text><text x="184" y="207" text-anchor="middle">12</text><text x="256" y="207" text-anchor="middle">18</text><text x="328" y="207" text-anchor="middle">24</text><line x1="40" x2="328" y1="190.0" y2="190.0" stroke="#dce7ec"/><text x="34" y="194" text-anchor="end">0</text><line x1="40" x2="328" y1="130.7" y2="130.7" stroke="#dce7ec"/><text x="34" y="135" text-anchor="end">30</text><line x1="40" x2="328" y1="71.3" y2="71.3" stroke="#dce7ec"/><text x="34" y="75" text-anchor="end">60</text><line x1="40" x2="328" y1="12.0" y2="12.0" stroke="#dce7ec"/><text x="34" y="16" text-anchor="end">90</text><text x="184" y="225" text-anchor="middle">distance (km); vertical: time (min)</text><circle cx="268.0" cy="53.5" r="3.4" fill="#0f766e"/><circle cx="203.2" cy="47.6" r="3.4" fill="#0f766e"/><circle cx="58.0" cy="164.3" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="257.2" cy="59.5" r="3.4" fill="#0f766e"/><circle cx="161.2" cy="101.0" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="260.8" cy="49.6" r="3.4" fill="#0f766e"/><circle cx="186.4" cy="95.1" r="3.4" fill="#0f766e"/><circle cx="152.8" cy="106.9" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="166.0" cy="108.9" r="3.4" fill="#0f766e"/><circle cx="125.2" cy="118.8" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="137.2" cy="89.1" r="3.4" fill="#0f766e"/><circle cx="137.2" cy="124.7" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="116.8" cy="124.7" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="118.0" cy="118.8" r="3.4" fill="#0f766e"/><circle cx="166.0" cy="73.3" r="3.4" fill="#0f766e"/><circle cx="296.8" cy="16.0" r="3.4" fill="#0f766e"/><circle cx="140.8" cy="101.0" r="3.4" fill="#0f766e"/><circle cx="88.0" cy="138.6" r="3.4" fill="#0f766e"/><circle cx="204.4" cy="57.5" r="3.4" fill="#0f766e"/><circle cx="101.2" cy="134.6" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="115.6" cy="95.1" r="3.4" fill="#0f766e"/><circle cx="152.8" cy="106.9" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="160.0" cy="71.3" r="3.4" fill="#0f766e"/><circle cx="257.2" cy="67.4" r="3.4" fill="#0f766e"/><circle cx="131.2" cy="130.7" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="208.0" cy="81.2" r="3.4" fill="#0f766e"/><circle cx="88.0" cy="148.5" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="180.4" cy="101.0" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="206.8" cy="91.1" r="3.4" fill="#0f766e"/><circle cx="71.2" cy="154.4" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="119.2" cy="114.8" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="88.0" cy="130.7" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="194.8" cy="59.5" r="3.4" fill="#0f766e"/><circle cx="161.2" cy="91.1" r="3.4" fill="#0f766e"/><circle cx="72.4" cy="148.5" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="155.2" cy="101.0" r="3.4" fill="#0f766e"/><circle cx="73.6" cy="160.3" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="193.6" cy="81.2" r="3.4" fill="#0f766e"/><circle cx="118.0" cy="130.7" r="3.4" fill="#0f766e"/><circle cx="158.8" cy="81.2" r="3.4" fill="#0f766e"/><circle cx="151.6" cy="61.4" r="3.4" fill="#0f766e"/><circle cx="228.4" cy="63.4" r="3.4" fill="#0f766e"/><circle cx="149.2" cy="106.9" r="3.4" fill="#0f766e"/><circle cx="92.8" cy="136.6" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="146.8" cy="103.0" r="3.4" fill="#0f766e"/><circle cx="160.0" cy="105.0" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="170.8" cy="83.2" r="3.4" fill="#0f766e"/><circle cx="120.4" cy="101.0" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="178.0" cy="103.0" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="209.2" cy="97.0" r="3.4" fill="#0f766e"/><circle cx="124.0" cy="91.1" r="3.4" fill="#0f766e"/><circle cx="58.0" cy="158.4" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="138.4" cy="126.7" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="187.6" cy="57.5" r="3.4" fill="#0f766e"/><circle cx="215.2" cy="75.3" r="3.4" fill="#0f766e"/><circle cx="58.0" cy="148.5" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="157.6" cy="116.8" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="82.0" cy="150.4" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="132.4" cy="126.7" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="61.6" cy="152.4" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="114.4" cy="140.6" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="192.4" cy="73.3" r="3.4" fill="#0f766e"/><circle cx="170.8" cy="91.1" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="174.4" cy="77.3" r="3.4" fill="#0f766e"/><circle cx="198.4" cy="89.1" r="3.4" fill="#0f766e"/><circle cx="162.4" cy="106.9" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="72.4" cy="162.3" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="133.6" cy="101.0" r="3.4" fill="#0f766e"/><circle cx="222.4" cy="77.3" r="3.4" fill="#0f766e"/><circle cx="232.0" cy="59.5" r="3.4" fill="#0f766e"/><circle cx="221.2" cy="59.5" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="180.4" cy="93.1" r="3.4" fill="#0f766e"/><circle cx="131.2" cy="126.7" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="196.0" cy="93.1" r="3.4" fill="#0f766e"/><circle cx="204.4" cy="69.4" r="3.4" fill="#0f766e"/><circle cx="130.0" cy="128.7" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="226.0" cy="59.5" r="3.4" fill="#0f766e"/><circle cx="88.0" cy="99.0" r="3.4" fill="#0f766e"/><line x1="58.0" y1="152.9" x2="296.8" y2="26.4" stroke="#9a3412" stroke-width="2.5"/></svg>
<p>Filled points are tours with 7 or more parcels, open circles are tours with fewer. The line is the simple regression on distance. At the same distance the filled points lie mostly higher, so distance alone does not tell the whole story.</p>

<h2 id="fit">Step 2: Fit the model</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>fit &lt;- lm(minutes ~ distance_km + parcels + traffic, data = d)
signif(coef(summary(fit)), 3)
round(confint(fit), 2)
round(c(residual_sd = sigma(fit), adj_r2 = summary(fit)$adj.r.squared), 3)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>            Estimate Std. Error t value Pr(&gt;|t|)
(Intercept)     8.27      1.460    5.65 2.81e-07
distance_km     2.15      0.177   12.10 2.70e-19
parcels         1.87      0.255    7.35 2.17e-10
trafficrush     6.74      1.170    5.75 1.87e-07
            2.5 % 97.5 %
(Intercept)  5.35  11.19
distance_km  1.80   2.51
parcels      1.36   2.38
trafficrush  4.40   9.07
residual_sd      adj_r2
      5.019       0.907</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>fit = smf.ols("minutes ~ distance_km + parcels + traffic", data=d).fit()
table = pd.DataFrame({"estimate": fit.params, "SE": fit.bse, "t": fit.tvalues})
print(table.round(3))
print(fit.pvalues.map("{:.2e}".format).to_string())
print(fit.conf_int().round(2).to_string(header=["low", "high"]))
print(f"residual SD {fit.mse_resid ** 0.5:.3f}, adjusted R2 {fit.rsquared_adj:.3f}")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>                 estimate     SE       t
Intercept           8.269  1.463   5.651
traffic[T.rush]     6.739  1.172   5.751
distance_km         2.152  0.177  12.147
parcels             1.872  0.255   7.351
Intercept          2.81e-07
traffic[T.rush]    1.87e-07
distance_km        2.70e-19
parcels            2.17e-10
                  low   high
Intercept        5.35  11.19
traffic[T.rush]  4.40   9.07
distance_km      1.80   2.51
parcels          1.36   2.38
residual SD 5.019, adjusted R2 0.907</code></pre>
  </div>
</div>
<p>Read each coefficient with the other predictors held fixed:</p>
<ul>
  <li><strong>Distance:</strong> 2.15 more minutes on average per kilometre (95% CI 1.80 to 2.51), for tours with the same number of parcels and the same traffic.</li>
  <li><strong>Parcels:</strong> 1.87 more minutes per parcel (1.36 to 2.38), at the same distance and traffic.</li>
  <li><strong>Traffic:</strong> 6.74 more minutes in the rush hour than in calm traffic (4.40 to 9.07). <code>calm</code> is the reference category, because it comes first in the alphabet.</li>
</ul>
<p>The intercept, 8.27 minutes, belongs to a tour of 0 km with 0 parcels in calm traffic. No such tour exists, so do not interpret it. The residual standard deviation is 5.019 minutes, and the adjusted R² is 0.907.</p>

<h2 id="compare">Step 3: Compare with the simple regression</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>simple &lt;- lm(minutes ~ distance_km, data = d)
round(c(simple = coef(simple)[["distance_km"]],
        multiple = coef(fit)[["distance_km"]]), 2)
anova(simple, fit)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>  simple multiple
    3.21     2.15
Analysis of Variance Table

Model 1: minutes ~ distance_km
Model 2: minutes ~ distance_km + parcels + traffic
  Res.Df    RSS Df Sum of Sq     F    Pr(&gt;F)
1     76 4149.6
2     74 1863.7  2    2285.8 45.38 1.375e-13 ***
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>simple = smf.ols("minutes ~ distance_km", data=d).fit()
print(f"simple {simple.params['distance_km']:.2f}, "
      f"multiple {fit.params['distance_km']:.2f}")
f = anova_lm(simple, fit).iloc[1]
print(f"F({f['df_diff']:.0f}, {f['df_resid']:.0f}) = {f['F']:.2f}, p = {f['Pr(&gt;F)']:.1e}")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>simple 3.21, multiple 2.15
F(2, 74) = 45.38, p = 1.4e-13</code></pre>
  </div>
</div>
<p>With distance alone, the slope is 3.21 minutes per kilometre. With parcels and traffic in the model it is 2.15. The simple slope also contains the time for the additional parcels of longer tours:</p>
<ul>
  <li>from parcels: 1.87 × 0.487 = 0.91, because each additional kilometre goes with 0.487 more parcels on average;</li>
  <li>from traffic: 6.74 × 0.0223 = 0.15, because longer tours were slightly more often in the rush hour;</li>
  <li>together: 2.15 + 0.91 + 0.15 = 3.21.</li>
</ul>
<p>Neither slope is wrong. They answer different questions. Use 3.21 to predict the time when only the distance is known. Use 2.15 for the question “what does one more kilometre add, with the same parcels and traffic?”.</p>
<p>The F test compares the two models. F = 45.38 with 2 and 74 degrees of freedom (p = 1.4 × 10⁻¹³) is strong evidence that at least one of the two added predictors is related to the time when distance is held fixed. Both models must use the same rows, which is why the incomplete rows were removed in Step 1.</p>

<h2 id="check">Step 4: Check the model</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>plot(fitted(fit), resid(fit)); abline(h = 0)
round(tapply(resid(fit), d$traffic, sd), 1)
round(range(rstandard(fit)), 2)
others &lt;- lm(distance_km ~ parcels + traffic, data = d)
round(1 / (1 - summary(others)$r.squared), 2)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>calm rush
 4.9  5.1
[1] -2.28  2.47
[1] 2.01</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>plt.scatter(fit.fittedvalues, fit.resid)
plt.axhline(0)
plt.show()
print(fit.resid.groupby(d["traffic"]).std().round(1).to_dict())
standardized = fit.get_influence().resid_studentized_internal
print(round(standardized.min(), 2), round(standardized.max(), 2))
others = smf.ols("distance_km ~ parcels + traffic", data=d).fit()
print(round(1 / (1 - others.rsquared), 2))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>{'calm': 4.9, 'rush': 5.1}
-2.28 2.47
2.01</code></pre>
  </div>
</div>
<ul>
  <li><strong>Form and spread:</strong> the plot should show a band around zero without a pattern. The residual standard deviations in calm and rush-hour traffic, 4.9 and 5.1 minutes, are similar. A squared distance term adds little (p = 0.73).</li>
  <li><strong>Unusual tours:</strong> the standardized residuals run from −2.28 to 2.47. For 78 tours this is not remarkable.</li>
  <li><strong>Collinearity:</strong> the variance inflation factor of distance is 2.01. The variance of its coefficient is twice as large as it would be if distance were unrelated to the other predictors, so the standard error is √2.01 = 1.42 times as large.</li>
</ul>
<p>Independence cannot be read from these numbers. Tours of the same day may share the same weather and traffic. The lesson on <a href="/modeling/diagnostics/residual-plots/">residual plots</a> shows typical patterns.</p>

<h2 id="predict">Step 5: Predict</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>new &lt;- data.frame(distance_km = 10, parcels = 6, traffic = "rush")
round(predict(fit, new, interval = "confidence"), 1)
round(predict(fit, new, interval = "prediction"), 1)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>   fit  lwr  upr
1 47.8 45.9 49.6
   fit  lwr  upr
1 47.8 37.6 57.9</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>new = pd.DataFrame({"distance_km": [10], "parcels": [6], "traffic": ["rush"]})
p = fit.get_prediction(new).summary_frame(alpha=0.05).iloc[0]
print(f"mean {p['mean']:.1f}, 95% CI {p['mean_ci_lower']:.1f} to {p['mean_ci_upper']:.1f}")
print(f"one tour: {p['obs_ci_lower']:.1f} to {p['obs_ci_upper']:.1f}")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>mean 47.8, 95% CI 45.9 to 49.6
one tour: 37.6 to 57.9</code></pre>
  </div>
</div>
<p>For tours of 10 km with 6 parcels in the rush hour, the estimated mean time is 47.8 minutes (95% CI 45.9 to 49.6). For one such tour the 95% prediction interval is 37.6 to 57.9 minutes. Use the second interval to plan a single tour.</p>

<h2 id="report">Step 6: Report</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>b &lt;- coef(fit)
ci &lt;- confint(fit)
sprintf("%s: %.2f (95%% CI %.2f to %.2f)", names(b)[-1], b[-1], ci[-1, 1], ci[-1, 2])</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>[1] "distance_km: 2.15 (95% CI 1.80 to 2.51)"
[2] "parcels: 1.87 (95% CI 1.36 to 2.38)"
[3] "trafficrush: 6.74 (95% CI 4.40 to 9.07)"</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>ci = fit.conf_int()
for name in fit.params.index[1:]:
    print(f"{name}: {fit.params[name]:.2f} "
          f"(95% CI {ci.loc[name, 0]:.2f} to {ci.loc[name, 1]:.2f})")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>traffic[T.rush]: 6.74 (95% CI 4.40 to 9.07)
distance_km: 2.15 (95% CI 1.80 to 2.51)
parcels: 1.87 (95% CI 1.36 to 2.38)</code></pre>
  </div>
</div>
<div class="concept-box"><strong>A paragraph for a report:</strong><p>The time was recorded for 78 of 80 tours. In a multiple linear regression with distance, number of parcels and traffic, each additional kilometre was associated with 2.15 more minutes (95% CI 1.80 to 2.51) and each additional parcel with 1.87 more minutes (1.36 to 2.38), with the other predictors held fixed. Tours in the rush hour took 6.74 minutes longer on average (4.40 to 9.07). The residual standard deviation was 5.0 minutes (adjusted R² = 0.91).</p></div>
<p>“Associated with” is deliberate. The tours were observed, not assigned at random, and other causes such as the weather are not in the model.</p>

<h2 id="differences">Where the software can surprise you</h2>
<div style="max-width:100%;overflow-x:auto">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:anywhere">
<caption>Differences and traps in the two languages</caption>
<thead><tr><th scope="col">Topic</th><th scope="col">R</th><th scope="col">Python</th></tr></thead>
<tbody>
<tr><th scope="row">Name of the category term</th><td><code>trafficrush</code></td><td><code>traffic[T.rush]</code></td></tr>
<tr><th scope="row">Order of the coefficients</th><td>as in the formula</td><td>categories first</td></tr>
<tr><th scope="row">Missing values</th><td>rows dropped without a message</td><td>rows dropped without a message</td></tr>
<tr><th scope="row">Categories coded 1 and 2</th><td>treated as a number without <code>factor()</code></td><td>treated as a number without <code>C()</code></td></tr>
<tr><th scope="row">Array interface</th><td>intercept included</td><td><code>sm.OLS</code> has no intercept unless you add it</td></tr>
</tbody>
</table>
</div>
<p>The names and the order differ, but the numbers are the same. Always read a coefficient by its name, never by its position.</p>

<h2 id="practice">Check yourself</h2>
<details class="clab-answer">
  <summary>1. You make <code>rush</code> the reference category. Which numbers change?</summary>
  <p>The traffic coefficient changes its sign: −6.74 for calm traffic. The intercept becomes 8.27 + 6.74 = 15.01. The other coefficients, the predictions, the residuals and R² stay the same. It is the same model, described from the other side.</p>
</details>
<details class="clab-answer">
  <summary>2. The coefficient of distance (2.15) is larger than that of parcels (1.87). Is distance more important?</summary>
  <p>This comparison has no meaning, because the units differ: minutes per kilometre and minutes per parcel. In metres the coefficient of distance would be 0.00215. Compare effects over realistic changes, for example 5 km more (10.8 minutes) and 5 parcels more (9.4 minutes).</p>
</details>
<details class="clab-answer">
  <summary>3. The model gives 53.2 minutes for 20 km with 1 parcel in calm traffic. Distances up to 21.4 km are in the data. Would you use this number?</summary>
  <p>Only with great caution. Each value lies within its own range, but the combination does not occur: the longest tour with 1 parcel is 4.4 km. This is hidden extrapolation, and neither language warns you. See the lesson on <a href="/modeling/diagnostics/leverage/">leverage</a>.</p>
</details>

<h2 id="references">References</h2>
<ul>
  <li>R documentation: <code>?lm</code>, <code>?anova.lm</code>, <code>?predict.lm</code>.</li>
  <li>statsmodels documentation: <code>statsmodels.formula.api.ols</code>, <code>anova_lm</code>, <code>get_prediction</code>.</li>
  <li>Lessons behind this guide: <a href="/modeling/multiple-regression/adjusted-effects/">adjusted effects</a>, <a href="/modeling/multiple-regression/dummy-variables/">dummy variables</a>, <a href="/modeling/multiple-regression/multicollinearity/">multicollinearity</a>.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/software/compare-several-groups/">← Guide 5: comparing several groups</a>
    <a class="btn btn-outline" href="/modeling/multiple-regression/">Lessons on multiple regression</a>
    <a class="btn" href="/software/logistic-regression/">Guide 7: logistic regression →</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
