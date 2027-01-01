---
layout: default
title: "Guide 7: Logistic Regression in R and Python"
description: "Fit a logistic regression in R and Python: odds ratios with confidence intervals, a likelihood-ratio test, a calibration check, predicted probabilities and a report."
permalink: /software/logistic-regression/
sidebar: false
learning_resource: true
translation_pair: software-logistic-regression
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">Software</span>
      <span class="badge">Guide 7</span>
      <span class="badge">R and Python</span>
    </div>
    <h1>Logistic Regression in R and Python</h1>
    <p><a href="/ar/software/logistic-regression/" lang="ar" dir="rtl">اقرأ بالعربية: الانحدار اللوجستي في R وPython</a></p>
    <p class="lead">Model an outcome with two values, such as passed or not passed, and finish with a paragraph for a report. Both languages follow the same six steps and give the same numbers.</p>
    <p class="muted-mini">The data are invented: 152 learners before an exam, with their hours of practice, whether they took a preparation course, and whether they passed.</p>
    <noscript><p class="muted-mini">Without JavaScript the R and Python versions appear one below the other.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/software/">Software overview</a>
      <a class="btn btn-outline" href="/software/multiple-linear-regression/">Guide 6: multiple linear regression</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="On this page"><details><summary>On this page</summary><ol>
  <li><a href="#start">Before you start</a></li>
  <li><a href="#load">Step 1: Load and look</a></li>
  <li><a href="#fit">Step 2: Fit the model</a></li>
  <li><a href="#odds">Step 3: Odds ratios</a></li>
  <li><a href="#check">Step 4: Check the model</a></li>
  <li><a href="#predict">Step 5: Predict probabilities</a></li>
  <li><a href="#report">Step 6: Report</a></li>
  <li><a href="#differences">Where the software can surprise you</a></li>
  <li><a href="#practice">Check yourself</a></li>
  <li><a href="#references">References</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="start">Before you start</h2>
<p>The question: how does the chance of passing an exam change with the hours of practice, and is it higher for learners who took a preparation course? The outcome has only two values, yes and no. A straight line for the mean can give probabilities below 0 or above 1. Logistic regression models the logarithm of the <a href="/modeling/extensions/odds/">odds</a> instead.</p>
<p>The method assumes that the learners are independent and that the log-odds are a sum of the terms in the model. The intervals and tests are large-sample approximations. They need enough learners of both kinds, those who passed and those who did not. The guide on <a href="/software/multiple-linear-regression/">multiple linear regression</a> comes first.</p>
<p>You need R 4.0 or later, or Python 3 with pandas, SciPy and statsmodels 0.14 or later. The output below comes from R 4.3.3, pandas 3.0.5 and statsmodels 0.15.0.</p>
<ul>
  <li><a href="/software/logistic-regression/exam.csv" download>Data: exam.csv</a></li>
  <li><a href="/software/logistic-regression/logistic-regression.R" download>R script: logistic-regression.R</a></li>
  <li><a href="/software/logistic-regression/logistic-regression.py" download>Python script: logistic-regression.py</a></li>
</ul>

<h2 id="load">Step 1: Load and look</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>url &lt;- "https://easystatisticsacademy.com/software/logistic-regression/exam.csv"
d &lt;- read.csv(url, stringsAsFactors = TRUE)
summary(d[, -1])
d &lt;- d[complete.cases(d), ]
nrow(d)
levels(d$passed)
groups &lt;- cut(d$hours, c(0, 5, 10, 15, 30))
round(tapply(d$passed == "yes", groups, mean), 2)
table(groups)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>     hours        course   passed
 Min.   : 1.000   no :81   no :68
 1st Qu.: 5.500   yes:71   yes:84
 Median : 8.500
 Mean   : 9.157
 3rd Qu.:12.375
 Max.   :24.500
 NA's   :2
[1] 150
[1] "no"  "yes"
  (0,5]  (5,10] (10,15] (15,30]
   0.19    0.52    0.82    0.94
groups
  (0,5]  (5,10] (10,15] (15,30]
     36      60      38      16</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import numpy as np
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
print(d.groupby(groups, observed=True)["y"].agg(["size", "mean"]).round(2))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>count    150.00
mean       9.16
std        4.74
min        1.00
25%        5.50
50%        8.50
75%       12.38
max       24.50
{'no': 81, 'yes': 71} {'yes': 84, 'no': 68}
150
          size  mean
hours
(0, 5]      36  0.19
(5, 10]     60  0.52
(10, 15]    38  0.82
(15, 30]    16  0.94</code></pre>
  </div>
</div>
<p>Two learners have no hours, so 150 remain: 84 passed and 66 did not. The share who passed rises from 0.19 (up to 5 hours) to 0.94 (more than 15 hours). It does not rise by the same amount in each group, which is typical for probabilities.</p>
<p>Check which outcome is modelled. R takes the first level of the factor as “failure”, here <code>no</code>, so the model describes the chance of <code>yes</code>. In Python we create a column <code>y</code> with 1 for passed and 0 for not passed.</p>

<h2 id="fit">Step 2: Fit the model</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>fit &lt;- glm(passed ~ hours + course, data = d, family = binomial)
signif(coef(summary(fit)), 3)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>            Estimate Std. Error z value Pr(&gt;|z|)
(Intercept)    -3.21     0.6070   -5.29 1.25e-07
hours           0.33     0.0598    5.52 3.42e-08
courseyes       1.33     0.4190    3.17 1.54e-03</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>fit = smf.logit("y ~ hours + course", data=d).fit(disp=0)
table = pd.DataFrame({"estimate": fit.params, "SE": fit.bse, "z": fit.tvalues})
print(table.round(3))
print(fit.pvalues.map("{:.2e}".format).to_string())</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>               estimate     SE      z
Intercept        -3.208  0.607 -5.286
course[T.yes]     1.327  0.419  3.167
hours             0.330  0.060  5.518
Intercept        1.25e-07
course[T.yes]    1.54e-03
hours            3.42e-08</code></pre>
  </div>
</div>
<p>The coefficients are on the log-odds scale. With course = 1 for learners who took the course and 0 for the others, the estimated model is:</p>
<p dir="ltr" style="text-align:center"><strong>log-odds = −3.21 + 0.330 × hours + 1.33 × course</strong></p>
<p>Positive coefficients mean a higher chance. Their size is hard to picture on this scale, so Step 3 changes to odds ratios and Step 5 to probabilities.</p>
<svg viewBox="0 0 340 230" role="img" aria-labelledby="log-fit-t log-fit-d" direction="ltr" style="display:block;width:100%;max-width:520px;height:auto;margin:1rem auto" font-size="13" fill="#102a43"><title id="log-fit-t">Estimated probability of passing against practice hours</title><desc id="log-fit-d">Two rising curves. Without the course the probability is about 0.05 at 1 hour, 0.52 at 10 hours and 0.97 at 20 hours. With the course (dashed) the curve lies higher: about 0.17, 0.81 and 0.99. Short marks at the top are learners who passed, marks at the bottom learners who did not.</desc><text x="40" y="207" text-anchor="middle">0</text><text x="98" y="207" text-anchor="middle">5</text><text x="155" y="207" text-anchor="middle">10</text><text x="213" y="207" text-anchor="middle">15</text><text x="270" y="207" text-anchor="middle">20</text><text x="328" y="207" text-anchor="middle">25</text><line x1="40" x2="328" y1="180.0" y2="180.0" stroke="#dce7ec"/><text x="34" y="184" text-anchor="end">0</text><line x1="40" x2="328" y1="105.0" y2="105.0" stroke="#dce7ec"/><text x="34" y="109" text-anchor="end">0.5</text><line x1="40" x2="328" y1="30.0" y2="30.0" stroke="#dce7ec"/><text x="34" y="34" text-anchor="end">1</text><text x="184" y="225" text-anchor="middle">practice hours; vertical: probability of passing</text><polyline points="51.5,153.8 57.3,150.0 63.0,145.8 68.8,141.3 74.6,136.3 80.3,131.1 86.1,125.5 91.8,119.6 97.6,113.6 103.4,107.4 109.1,101.2 114.9,95.1 120.6,89.1 126.4,83.3 132.2,77.8 137.9,72.6 143.7,67.7 149.4,63.2 155.2,59.2 161.0,55.5 166.7,52.2 172.5,49.2 178.2,46.6 184.0,44.3 189.8,42.3 195.5,40.6 201.3,39.1 207.0,37.8 212.8,36.6 218.6,35.7 224.3,34.8 230.1,34.1 235.8,33.5 241.6,33.0 247.4,32.5 253.1,32.2 258.9,31.8 264.6,31.6 270.4,31.3 276.2,31.1 281.9,31.0 287.7,30.8 293.4,30.7 299.2,30.6 305.0,30.5 310.7,30.4 316.5,30.4 322.2,30.3" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-dasharray="6 4"/><polyline points="51.5,172.0 57.3,170.7 63.0,169.1 68.8,167.3 74.6,165.3 80.3,162.9 86.1,160.3 91.8,157.3 97.6,153.9 103.4,150.1 109.1,146.0 114.9,141.5 120.6,136.5 126.4,131.3 132.2,125.7 137.9,119.8 143.7,113.8 149.4,107.7 155.2,101.5 161.0,95.3 166.7,89.3 172.5,83.5 178.2,78.0 184.0,72.7 189.8,67.9 195.5,63.4 201.3,59.3 207.0,55.6 212.8,52.3 218.6,49.3 224.3,46.7 230.1,44.4 235.8,42.4 241.6,40.7 247.4,39.1 253.1,37.8 258.9,36.7 264.6,35.7 270.4,34.9 276.2,34.1 281.9,33.5 287.7,33.0 293.4,32.6 299.2,32.2 305.0,31.8 310.7,31.6 316.5,31.3 322.2,31.1" fill="none" stroke="#0f766e" stroke-width="2.4"/><path d="M103.4 185v7M68.8 185v7M230.1 18v7M172.5 18v7M120.6 185v7M63.0 185v7M137.9 18v7M201.3 18v7M109.1 185v7M114.9 185v7M120.6 18v7M137.9 185v7M201.3 18v7M195.5 18v7M178.2 18v7M68.8 185v7M74.6 185v7M143.7 185v7M149.4 18v7M143.7 18v7M132.2 185v7M91.8 18v7M86.1 185v7M126.4 18v7M126.4 185v7M103.4 185v7M212.8 185v7M137.9 18v7M161.0 18v7M74.6 185v7M155.2 18v7M97.6 185v7M143.7 18v7M143.7 18v7M74.6 185v7M91.8 185v7M172.5 18v7M132.2 185v7M207.0 18v7M178.2 18v7M120.6 185v7M86.1 185v7M172.5 18v7M132.2 18v7M258.9 18v7M212.8 185v7M86.1 18v7M91.8 185v7M132.2 18v7M132.2 185v7M114.9 18v7M178.2 18v7M109.1 185v7M143.7 185v7M212.8 18v7M264.6 18v7M264.6 18v7M143.7 18v7M143.7 185v7M235.8 18v7M74.6 185v7M97.6 185v7M201.3 18v7M161.0 18v7M155.2 18v7M207.0 18v7M207.0 18v7M103.4 185v7M195.5 18v7M149.4 18v7M114.9 18v7M161.0 18v7M212.8 185v7M80.3 185v7M80.3 185v7M103.4 18v7M235.8 18v7M189.8 18v7M120.6 185v7M91.8 185v7M184.0 18v7M126.4 18v7M247.4 18v7M68.8 185v7M161.0 185v7M143.7 18v7M114.9 185v7M149.4 185v7M51.5 185v7M322.2 18v7M126.4 185v7M120.6 18v7M97.6 18v7M63.0 185v7M189.8 18v7M161.0 18v7M201.3 18v7M97.6 18v7M97.6 185v7M126.4 18v7M126.4 18v7M114.9 185v7M224.3 18v7M178.2 185v7M91.8 185v7M91.8 185v7M132.2 185v7M189.8 18v7M97.6 185v7M230.1 18v7M218.6 18v7M149.4 18v7M63.0 18v7M143.7 18v7M97.6 185v7M184.0 18v7M91.8 185v7M114.9 185v7M109.1 185v7M189.8 18v7M149.4 18v7M114.9 185v7M207.0 185v7M91.8 185v7M86.1 18v7M91.8 18v7M253.1 185v7M109.1 185v7M172.5 18v7M195.5 18v7M172.5 18v7M258.9 18v7M143.7 185v7M120.6 185v7M126.4 18v7M305.0 18v7M155.2 185v7M103.4 18v7M91.8 185v7M103.4 18v7M224.3 18v7M57.3 185v7M218.6 18v7M126.4 18v7M57.3 185v7M195.5 18v7M137.9 18v7M178.2 18v7M178.2 185v7M143.7 18v7" stroke="#52667a" stroke-width="1" stroke-opacity=".7"/><text x="104" y="76" text-anchor="middle" fill="#1d4ed8">with course</text><text x="196" y="132" text-anchor="middle" fill="#0f766e">no course</text></svg>
<p>The curves show the estimated probability with and without the course. Marks at the top are learners who passed, marks at the bottom learners who did not.</p>

<h2 id="odds">Step 3: Odds ratios</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>round(exp(cbind(OR = coef(fit), confint.default(fit)))[-1, ], 2)
round(exp(5 * coef(fit)[["hours"]]), 2)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>            OR 2.5 % 97.5 %
hours     1.39  1.24   1.56
courseyes 3.77  1.66   8.57
[1] 5.21</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>ratios = np.exp(pd.concat([fit.params, fit.conf_int()], axis=1))
ratios.columns = ["OR", "low", "high"]
print(ratios.iloc[1:].round(2))
print(round(np.exp(5 * fit.params["hours"]), 2))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>                 OR   low  high
course[T.yes]  3.77  1.66  8.57
hours          1.39  1.24  1.56
5.21</code></pre>
  </div>
</div>
<ul>
  <li><strong>Hours:</strong> each additional hour multiplies the odds of passing by 1.39 (95% CI 1.24 to 1.56), for learners with the same course status. For 5 hours the factor is 5.21, because the factors multiply: it is not 5 × 1.39.</li>
  <li><strong>Course:</strong> at the same number of hours the odds of passing are 3.77 times as high with the course (1.66 to 8.57).</li>
</ul>
<p>An odds ratio is not a ratio of probabilities. At 10 hours the estimated probabilities are 0.52 without and 0.81 with the course. Their ratio is 1.54, not 3.77.</p>

<h2 id="check">Step 4: Check the model</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>without &lt;- glm(passed ~ hours, data = d, family = binomial)
anova(without, fit, test = "Chisq")
curved &lt;- update(fit, . ~ . + I(hours^2))
round(anova(fit, curved, test = "Chisq")$"Pr(&gt;Chi)"[2], 2)
p &lt;- fitted(fit)
band &lt;- cut(p, c(0, 0.25, 0.5, 0.75, 1))
round(cbind(n = table(band), predicted = tapply(p, band, mean),
            observed = tapply(d$passed == "yes", band, mean)), 2)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>Analysis of Deviance Table

Model 1: passed ~ hours
Model 2: passed ~ hours + course
  Resid. Df Resid. Dev Df Deviance  Pr(&gt;Chi)
1       148     161.09
2       147     150.18  1   10.915 0.0009539 ***
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
[1] 0.08
            n predicted observed
(0,0.25]   24      0.14     0.08
(0.25,0.5] 48      0.38     0.44
(0.5,0.75] 30      0.65     0.63
(0.75,1]   48      0.89     0.88</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>without = smf.logit("y ~ hours", data=d).fit(disp=0)
lr = 2 * (fit.llf - without.llf)
print(f"LR = {lr:.3f}, p = {stats.chi2.sf(lr, 1):.5f}")
curved = smf.logit("y ~ hours + course + I(hours**2)", data=d).fit(disp=0)
print(round(stats.chi2.sf(2 * (curved.llf - fit.llf), 1), 2))
d["p"] = fit.predict(d)
band = pd.cut(d["p"], [0, 0.25, 0.5, 0.75, 1])
print(d.groupby(band, observed=True).agg(
    n=("y", "size"), predicted=("p", "mean"), observed=("y", "mean")).round(2))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>LR = 10.915, p = 0.00095
0.08
              n  predicted  observed
p
(0.0, 0.25]  24       0.14      0.08
(0.25, 0.5]  48       0.38      0.44
(0.5, 0.75]  30       0.65      0.63
(0.75, 1.0]  48       0.89      0.88</code></pre>
  </div>
</div>
<ul>
  <li><strong>Does the course add anything?</strong> The likelihood-ratio test compares the models with and without it: 10.915 with 1 degree of freedom, p = 0.00095. Both models must use the same rows.</li>
  <li><strong>Is the effect of hours linear on the log-odds scale?</strong> A squared term gives p = 0.08. This is weak evidence of a curve, and it is not proof that the line is right. With more data the question should be asked again.</li>
  <li><strong>Do the probabilities fit?</strong> In each band of predicted probability the observed share should be similar. The largest difference is 0.06, in the two lower bands. The same learners were used to fit the model, so new learners would usually show larger differences.</li>
</ul>
<p>The usual plot of residuals against fitted values is of little use here, because each outcome is 0 or 1 and the points always lie on two curves. Group the learners, as in the table.</p>

<h2 id="predict">Step 5: Predict probabilities</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>new &lt;- data.frame(hours = c(5, 10, 10, 15), course = c("no", "no", "yes", "no"))
eta &lt;- predict(fit, new, se.fit = TRUE)
z &lt;- qnorm(0.975)
round(cbind(p = plogis(eta$fit), low = plogis(eta$fit - z * eta$se.fit),
            high = plogis(eta$fit + z * eta$se.fit)), 2)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>     p  low high
1 0.17 0.09 0.30
2 0.52 0.39 0.66
3 0.81 0.68 0.89
4 0.85 0.70 0.93</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>new = pd.DataFrame({"hours": [5, 10, 10, 15], "course": ["no", "no", "yes", "no"]})
pred = fit.get_prediction(new).summary_frame(alpha=0.05)
print(pred[["predicted", "ci_lower", "ci_upper"]].round(2))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>   predicted  ci_lower  ci_upper
0       0.17      0.09      0.30
1       0.52      0.39      0.66
2       0.81      0.68      0.89
3       0.85      0.70      0.93</code></pre>
  </div>
</div>
<p>The rows are 5, 10, 10 and 15 hours; only the third is with the course. After 10 hours without the course the estimated probability is 0.52 (95% CI 0.39 to 0.66). The interval is calculated on the log-odds scale and then converted, so it cannot leave the range from 0 to 1. It describes the uncertainty of the probability. A single learner either passes or does not.</p>
<p>The same additional hour changes the probability by different amounts. Without the course it adds 0.026 from 2 to 3 hours, 0.081 from 10 to 11 hours and 0.009 from 20 to 21 hours. The odds ratio is 1.39 in all three cases.</p>

<h2 id="report">Step 6: Report</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>or &lt;- exp(coef(fit))
ci &lt;- exp(confint.default(fit))
sprintf("%s: OR %.2f (95%% CI %.2f to %.2f)", names(or)[-1], or[-1], ci[-1, 1], ci[-1, 2])</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>[1] "hours: OR 1.39 (95% CI 1.24 to 1.56)"
[2] "courseyes: OR 3.77 (95% CI 1.66 to 8.57)"</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>for name in ratios.index[1:]:
    r = ratios.loc[name]
    print(f"{name}: OR {r['OR']:.2f} (95% CI {r['low']:.2f} to {r['high']:.2f})")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>course[T.yes]: OR 3.77 (95% CI 1.66 to 8.57)
hours: OR 1.39 (95% CI 1.24 to 1.56)</code></pre>
  </div>
</div>
<div class="concept-box"><strong>A paragraph for a report:</strong><p>Practice hours were recorded for 150 of 152 learners, of whom 84 passed. In a logistic regression with practice hours and course, each additional hour was associated with 1.39 times the odds of passing (95% CI 1.24 to 1.56), and the course with 3.77 times the odds (1.66 to 8.57). At 10 hours the estimated probability of passing was 0.52 (0.39 to 0.66) without and 0.81 (0.68 to 0.89) with the course.</p></div>
<p>Give probabilities as well as odds ratios, because many readers take an odds ratio for a ratio of probabilities. “Associated with” is deliberate: the learners chose the course themselves, and more motivated learners may choose it more often.</p>

<h2 id="differences">Where the software can surprise you</h2>
<div style="max-width:100%;overflow-x:auto">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:anywhere">
<caption>Differences and traps in the two languages</caption>
<thead><tr><th scope="col">Topic</th><th scope="col">R</th><th scope="col">Python</th></tr></thead>
<tbody>
<tr><th scope="row">Outcome stored as text</th><td>the first factor level counts as 0</td><td><code>smf.logit</code> stops with an error; create a 0/1 column</td></tr>
<tr><th scope="row">Default of <code>predict</code></th><td>log-odds; use <code>type = "response"</code> for probabilities</td><td>probabilities</td></tr>
<tr><th scope="row">Confidence intervals</th><td><code>confint.default</code>: Wald intervals; <code>confint</code>: profile likelihood</td><td><code>conf_int</code>: Wald intervals</td></tr>
<tr><th scope="row">Hours separate the groups perfectly</th><td>huge estimates and standard errors, with warnings</td><td>the same, with warnings</td></tr>
<tr><th scope="row">Other functions</th><td>–</td><td><code>LogisticRegression</code> in scikit-learn shrinks the coefficients by default</td></tr>
</tbody>
</table>
</div>
<p>The profile intervals of <code>confint</code> for these data are 1.25 to 1.58 for an hour and 1.70 to 8.85 for the course. Name the type of interval in a report. With its default settings, scikit-learn 1.9.1 gives an odds ratio of 3.10 for the course instead of 3.77, because the penalty pulls the coefficients towards zero. This can help prediction, but it is not the maximum likelihood estimate of this guide.</p>

<h2 id="practice">Check yourself</h2>
<details class="clab-answer">
  <summary>1. What is the odds ratio for 2 more hours of practice?</summary>
  <p>1.94, because exp(2 × 0.3303) = 1.94. Adding the ratios (2 × 1.39 = 2.78) is wrong: odds ratios multiply.</p>
</details>
<details class="clab-answer">
  <summary>2. You model the chance of not passing instead. What happens to the odds ratios?</summary>
  <p>They become their reciprocals: 1/1.39 = 0.72 for an hour and 1/3.77 = 0.27 for the course. The p-values and the fit stay the same. If all signs look reversed, check which outcome the software counted as 1.</p>
</details>
<details class="clab-answer">
  <summary>3. How many hours without the course give an estimated chance of 50%?</summary>
  <p>The log-odds are then 0, so hours = 3.208/0.3303 = 9.7. With the course it is (3.208 − 1.327)/0.3303 = 5.7 hours. This is a description of these learners, not a promise that the course saves 4 hours.</p>
</details>

<h2 id="references">References</h2>
<ul>
  <li>R documentation: <code>?glm</code>, <code>?predict.glm</code>, <code>?anova.glm</code>, <code>?confint</code>.</li>
  <li>statsmodels documentation: <code>statsmodels.formula.api.logit</code>, <code>get_prediction</code>. scikit-learn documentation: <code>LogisticRegression</code>.</li>
  <li>Lessons behind this guide: <a href="/modeling/extensions/logistic-regression/">logistic regression</a>, <a href="/modeling/extensions/odds/">odds</a>, <a href="/modeling/extensions/interpreting-logistic-coefficients/">interpreting logistic coefficients</a>; and a complete analysis in the <a href="/modeling/case-study/">case study with penguins</a>.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/software/multiple-linear-regression/">← Guide 6: multiple linear regression</a>
    <a class="btn" href="/software/before-after-control/">Guide 8: before and after with a control group →</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
