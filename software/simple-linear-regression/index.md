---
layout: default
title: "Guide 4: Simple Linear Regression in R and Python"
description: "Fit a straight line in R and Python: plot, slope with interval, residual checks, a prediction for one new case, and a report sentence."
permalink: /software/simple-linear-regression/
sidebar: false
learning_resource: true
translation_pair: software-simple-linear-regression
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">Software</span>
      <span class="badge">Guide 4</span>
      <span class="badge">R and Python</span>
    </div>
    <h1>Simple Linear Regression in R and Python</h1>
    <p><a href="/ar/software/simple-linear-regression/" lang="ar" dir="rtl">اقرأ بالعربية: الانحدار الخطي البسيط في R وPython</a></p>
    <p class="lead">Start from two numerical columns and finish with one sentence for a report. Both languages follow the same five steps and give the same numbers.</p>
    <p class="muted-mini">The data are invented: 60 deliveries by one courier, with the distance in kilometres and the time in minutes.</p>
    <noscript><p class="muted-mini">Without JavaScript the R and Python versions appear one below the other.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/software/">Software overview</a>
      <a class="btn btn-outline" href="/software/two-categorical-variables/">Guide 3: two categorical variables</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="On this page"><details><summary>On this page</summary><ol>
  <li><a href="#start">Before you start</a></li>
  <li><a href="#load">Step 1: Load and look</a></li>
  <li><a href="#fit">Step 2: Fit the line</a></li>
  <li><a href="#residuals">Step 3: Check the residuals</a></li>
  <li><a href="#predict">Step 4: Predict</a></li>
  <li><a href="#report">Step 5: Report</a></li>
  <li><a href="#differences">Where the software can surprise you</a></li>
  <li><a href="#practice">Check yourself</a></li>
  <li><a href="#references">References</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="start">Before you start</h2>
<p>The question: how much longer does a delivery take for each additional kilometre? Time is the response and distance is the predictor. The order matters, because the line for time on distance is not the line for distance on time.</p>
<p>The method assumes that the mean time changes along a straight line, that the deliveries are independent, and that the spread around the line is constant. The exact intervals also assume normal errors. See <a href="/modeling/assumptions/why-assumptions/">why assumptions matter</a>.</p>
<p>You need R 4.0 or later, or Python 3 with pandas, Matplotlib and SciPy 1.7 or later. The output below comes from R 4.3.3, pandas 3.0.5 and SciPy 1.18.1.</p>
<ul>
  <li><a href="/software/simple-linear-regression/deliveries.csv" download>Data: deliveries.csv</a></li>
  <li><a href="/software/simple-linear-regression/simple-linear-regression.R" download>R script: simple-linear-regression.R</a></li>
  <li><a href="/software/simple-linear-regression/simple-linear-regression.py" download>Python script: simple-linear-regression.py</a></li>
</ul>

<h2 id="load">Step 1: Load and look</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>url &lt;- "https://easystatisticsacademy.com/software/simple-linear-regression/deliveries.csv"
d &lt;- read.csv(url)
summary(d[, c("distance_km", "minutes")])
d &lt;- d[!is.na(d$minutes), ]
nrow(d)
plot(minutes ~ distance_km, data = d)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>  distance_km       minutes
 Min.   : 1.60   Min.   :14.00
 1st Qu.: 5.55   1st Qu.:26.00
 Median : 9.95   Median :37.00
 Mean   :10.04   Mean   :37.67
 3rd Qu.:15.05   3rd Qu.:48.75
 Max.   :19.90   Max.   :71.00
                 NA's   :2
[1] 58</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats

url = "https://easystatisticsacademy.com/software/simple-linear-regression/deliveries.csv"
d = pd.read_csv(url)
print(d[["distance_km", "minutes"]].describe().round(2))
d = d.dropna(subset=["minutes"])
print(len(d))
plt.scatter(d["distance_km"], d["minutes"])
plt.show()</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>       distance_km  minutes
count        60.00    58.00
mean         10.04    37.67
std           5.38    14.27
min           1.60    14.00
25%           5.55    26.00
50%           9.95    37.00
75%          15.05    48.75
max          19.90    71.00
58</code></pre>
  </div>
</div>
<p>Two deliveries have no time, so 58 remain. The distances run from 1.6 to 19.9 km. Remember this range, because the data support the line only inside it.</p>
<svg viewBox="0 0 340 230" role="img" aria-labelledby="slr-fit-t slr-fit-d" direction="ltr" style="display:block;width:100%;max-width:520px;height:auto;margin:1rem auto" font-size="13" fill="#102a43"><title id="slr-fit-t">Delivery time against distance</title><desc id="slr-fit-d">Scatterplot of 58 deliveries with the fitted line, which rises from 17 minutes at 1.6 km to 62 minutes at 19.9 km. The points lie on both sides of the line.</desc><text x="40" y="207" text-anchor="middle">0</text><text x="112" y="207" text-anchor="middle">5</text><text x="184" y="207" text-anchor="middle">10</text><text x="256" y="207" text-anchor="middle">15</text><text x="328" y="207" text-anchor="middle">20</text><line x1="40" x2="328" y1="190.0" y2="190.0" stroke="#dce7ec"/><text x="34" y="194" text-anchor="end">0</text><line x1="40" x2="328" y1="145.5" y2="145.5" stroke="#dce7ec"/><text x="34" y="150" text-anchor="end">20</text><line x1="40" x2="328" y1="101.0" y2="101.0" stroke="#dce7ec"/><text x="34" y="105" text-anchor="end">40</text><line x1="40" x2="328" y1="56.5" y2="56.5" stroke="#dce7ec"/><text x="34" y="60" text-anchor="end">60</text><line x1="40" x2="328" y1="12.0" y2="12.0" stroke="#dce7ec"/><text x="34" y="16" text-anchor="end">80</text><text x="184" y="225" text-anchor="middle">distance (km); vertical: time (min)</text><circle cx="83.2" cy="141.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="130.7" cy="141.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="120.6" cy="132.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="258.9" cy="81.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184.0" cy="85.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="114.9" cy="158.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="192.6" cy="98.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="326.6" cy="65.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="245.9" cy="107.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184.0" cy="92.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="289.1" cy="47.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="99.0" cy="152.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="315.0" cy="67.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="258.9" cy="81.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90.4" cy="141.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="117.8" cy="132.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="276.2" cy="76.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="220.0" cy="72.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="63.0" cy="156.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="256.0" cy="85.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="155.2" cy="129.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="117.8" cy="121.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="127.8" cy="116.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="106.2" cy="145.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="306.4" cy="63.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="202.7" cy="92.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="135.0" cy="107.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="233.0" cy="87.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="215.7" cy="85.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="83.2" cy="138.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="99.0" cy="143.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="142.2" cy="118.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="303.5" cy="58.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="114.9" cy="123.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="266.1" cy="83.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="148.0" cy="116.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="267.5" cy="94.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="86.1" cy="156.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="127.8" cy="134.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="156.6" cy="112.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="270.4" cy="74.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="78.9" cy="156.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="126.4" cy="125.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="284.8" cy="56.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="93.3" cy="136.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="244.5" cy="83.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="132.2" cy="107.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="182.6" cy="107.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="68.8" cy="145.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="207.0" cy="112.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="207.0" cy="98.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="130.7" cy="129.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="130.7" cy="123.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="215.7" cy="74.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="222.9" cy="78.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="310.7" cy="63.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="148.0" cy="107.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="316.5" cy="32.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><line x1="63.0" y1="151.9" x2="326.6" y2="51.1" stroke="#9a3412" stroke-width="2.5"/></svg>
<p>Look at the plot before you fit anything. A straight line is a sensible summary here: the points show no clear bend, and none lies far from the rest. The figure already contains the line of Step 2.</p>

<h2 id="fit">Step 2: Fit the line</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>fit &lt;- lm(minutes ~ distance_km, data = d)
signif(coef(summary(fit)), 4)
round(confint(fit), 2)
round(c(residual_sd = sigma(fit), r_squared = summary(fit)$r.squared), 3)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>            Estimate Std. Error t value  Pr(&gt;|t|)
(Intercept)   13.150     1.4410   9.128 1.119e-12
distance_km    2.476     0.1281  19.330 1.895e-26
            2.5 % 97.5 %
(Intercept) 10.26  16.04
distance_km  2.22   2.73
residual_sd   r_squared
      5.198       0.870</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>x, y = d["distance_km"], d["minutes"]
n = len(d)
fit = stats.linregress(x, y)
t = stats.t.ppf(0.975, n - 2)
print(f"intercept {fit.intercept:.3f}, SE {fit.intercept_stderr:.3f}")
print(f"slope {fit.slope:.3f}, SE {fit.stderr:.3f}, p = {fit.pvalue:.1e}")
low, high = fit.slope - t * fit.stderr, fit.slope + t * fit.stderr
print(f"95% CI for the slope: {low:.2f} to {high:.2f}")
fitted = fit.intercept + fit.slope * x
resid = y - fitted
s = (sum(resid**2) / (n - 2)) ** 0.5
print(f"residual SD {s:.3f}, R-squared {fit.rvalue**2:.3f}")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>intercept 13.150, SE 1.441
slope 2.476, SE 0.128, p = 1.9e-26
95% CI for the slope: 2.22 to 2.73
residual SD 5.198, R-squared 0.870</code></pre>
  </div>
</div>
<p>The fitted line is: time = 13.15 + 2.476 × distance. Each additional kilometre goes with 2.48 more minutes on average (95% CI 2.22 to 2.73).</p>
<p>The intercept, 13.15 minutes, is the fitted mean at distance 0. No delivery has this distance, but the shortest one, 1.6 km, is close. You can read it as the time for loading and handing over, if the line also holds below 1.6 km.</p>
<p>The residual standard deviation, 5.198 minutes, describes the scatter around the line. R² = 0.870 says that the line accounts for 87% of the variation in time in these data. It does not say that a straight line is the right form.</p>

<h2 id="residuals">Step 3: Check the residuals</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>plot(fitted(fit), resid(fit)); abline(h = 0)
third &lt;- cut(rank(fitted(fit)), 3, labels = c("low", "middle", "high"))
round(tapply(resid(fit), third, mean), 1)
round(tapply(resid(fit), third, sd), 1)
round(range(rstandard(fit)), 2)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>   low middle   high
  -1.1    2.2   -1.2
   low middle   high
   4.3    5.1    5.5
[1] -2.35  2.06</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>plt.scatter(fitted, resid)
plt.axhline(0)
plt.show()
third = pd.cut(fitted.rank(), 3, labels=["low", "middle", "high"]).rename("fitted")
print(resid.groupby(third, observed=True).agg(["mean", "std"]).round(1))
sxx = sum((x - x.mean()) ** 2)
standardized = resid / (s * (1 - 1 / n - (x - x.mean()) ** 2 / sxx) ** 0.5)
print(round(standardized.min(), 2), round(standardized.max(), 2))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>        mean  std
fitted
low     -1.1  4.3
middle   2.2  5.1
high    -1.2  5.5
-2.35 2.06</code></pre>
  </div>
</div>
<svg viewBox="0 0 340 230" role="img" aria-labelledby="slr-res-t slr-res-d" direction="ltr" style="display:block;width:100%;max-width:520px;height:auto;margin:1rem auto" font-size="13" fill="#102a43"><title id="slr-res-t">Residuals against fitted times</title><desc id="slr-res-d">Scatterplot of the 58 residuals against the fitted times, with a horizontal line at zero. The points form a band of roughly constant width. In the middle they lie somewhat more often above zero.</desc><text x="40" y="207" text-anchor="middle">10</text><text x="112" y="207" text-anchor="middle">25</text><text x="184" y="207" text-anchor="middle">40</text><text x="256" y="207" text-anchor="middle">55</text><text x="328" y="207" text-anchor="middle">70</text><line x1="40" x2="328" y1="190.0" y2="190.0" stroke="#dce7ec"/><text x="34" y="194" text-anchor="end">−15</text><line x1="40" x2="328" y1="101.0" y2="101.0" stroke="#dce7ec"/><text x="34" y="105" text-anchor="end">0</text><line x1="40" x2="328" y1="12.0" y2="12.0" stroke="#dce7ec"/><text x="34" y="16" text-anchor="end">15</text><text x="184" y="225" text-anchor="middle">fitted time; vertical: residual (min)</text><circle cx="90.8" cy="92.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="130.0" cy="141.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="121.7" cy="107.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="235.7" cy="111.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="174.0" cy="47.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="116.9" cy="172.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="181.1" cy="91.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="291.6" cy="139.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="225.1" cy="169.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="174.0" cy="64.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="260.7" cy="53.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="103.8" cy="138.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="282.1" cy="133.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="235.7" cy="111.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="96.7" cy="99.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="119.3" cy="104.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="250.0" cy="117.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="203.7" cy="48.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="74.1" cy="113.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="233.4" cy="120.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="150.2" cy="136.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="119.3" cy="74.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="127.6" cy="72.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="109.8" cy="127.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="275.0" cy="112.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="189.4" cy="83.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="133.6" cy="56.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="214.4" cy="102.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="200.1" cy="79.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90.8" cy="86.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="103.8" cy="114.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="139.5" cy="93.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="272.6" cy="97.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="116.9" cy="77.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="241.7" cy="124.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="144.2" cy="93.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="242.9" cy="156.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="93.1" cy="137.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="127.6" cy="120.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="151.4" cy="90.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="245.3" cy="105.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="87.2" cy="129.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="126.4" cy="95.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="257.1" cy="72.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="99.1" cy="91.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="223.9" cy="102.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="131.2" cy="53.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="172.8" cy="104.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="78.9" cy="89.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="193.0" cy="141.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="193.0" cy="106.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="130.0" cy="111.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="130.0" cy="93.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="200.1" cy="49.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="206.0" cy="68.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278.5" cy="117.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="144.2" cy="69.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="283.3" cy="39.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><line x1="40.0" y1="101.0" x2="328.0" y2="101.0" stroke="#9a3412" stroke-width="2.5"/></svg>
<p>The code also splits the deliveries into three groups by fitted time. Two questions matter:</p>
<ul>
  <li><strong>Is the form right?</strong> The mean residuals are −1.1, 2.2 and −1.2 minutes, which hints at a slight bend. Adding a squared term tests this and gives p = 0.14, so the evidence for a curve is weak.</li>
  <li><strong>Is the spread constant?</strong> The standard deviations are 4.3, 5.1 and 5.5 minutes. They are similar enough for the usual intervals.</li>
</ul>
<p>The standardized residuals run from −2.35 to 2.06, so no delivery is an extreme outlier. Independence cannot be read from this plot. It depends on how the data were collected: deliveries on the same day may share the same traffic. The lesson on <a href="/modeling/diagnostics/residual-plots/">residual plots</a> shows more patterns.</p>

<h2 id="predict">Step 4: Predict</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>new &lt;- data.frame(distance_km = 10)
round(predict(fit, new, interval = "confidence"), 1)
round(predict(fit, new, interval = "prediction"), 1)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>   fit  lwr  upr
1 37.9 36.5 39.3
   fit  lwr  upr
1 37.9 27.4 48.4</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>x0 = 10
mean = fit.intercept + fit.slope * x0
h = 1 / n + (x0 - x.mean()) ** 2 / sxx
half_mean = t * s * h**0.5
half_new = t * s * (1 + h) ** 0.5
print(f"mean time {mean:.1f}, 95% CI {mean - half_mean:.1f} to {mean + half_mean:.1f}")
print(f"one delivery: {mean - half_new:.1f} to {mean + half_new:.1f}")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>mean time 37.9, 95% CI 36.5 to 39.3
one delivery: 27.4 to 48.4</code></pre>
  </div>
</div>
<p>The fitted time for 10 km is 37.9 minutes, with two different intervals:</p>
<ul>
  <li><strong>36.5 to 39.3 minutes</strong> is the 95% confidence interval for the <em>mean</em> time of all 10-km deliveries.</li>
  <li><strong>27.4 to 48.4 minutes</strong> is the 95% prediction interval for <em>one</em> new delivery. It adds the scatter of single deliveries around the mean.</li>
</ul>
<p>If you tell a customer when the courier will arrive, use the second one. With more data the first interval becomes very narrow. The second does not, because single deliveries still vary. The lesson on <a href="/modeling/simple-linear-regression/prediction/">prediction</a> compares the two intervals.</p>

<h2 id="report">Step 5: Report</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>b &lt;- coef(fit)[["distance_km"]]
ci &lt;- confint(fit)["distance_km", ]
sprintf("slope %.2f min per km, 95%% CI %.2f to %.2f, n = %d, R-squared = %.2f",
        b, ci[1], ci[2], nobs(fit), summary(fit)$r.squared)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>[1] "slope 2.48 min per km, 95% CI 2.22 to 2.73, n = 58, R-squared = 0.87"</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>print(f"slope {fit.slope:.2f} min per km, 95% CI {low:.2f} to {high:.2f}, "
      f"n = {n}, R-squared = {fit.rvalue**2:.2f}")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>slope 2.48 min per km, 95% CI 2.22 to 2.73, n = 58, R-squared = 0.87</code></pre>
  </div>
</div>
<div class="concept-box"><strong>A paragraph for a report:</strong><p>The time was recorded for 58 of 60 deliveries (distances 1.6 to 19.9 km). In a simple linear regression, each additional kilometre was associated with 2.48 more minutes (95% CI 2.22 to 2.73; R² = 0.87). The residuals showed no clear departure from a straight line or from constant spread. For a single delivery of 10 km, the 95% prediction interval was 27.4 to 48.4 minutes.</p></div>

<h2 id="differences">Where the software can surprise you</h2>
<div style="max-width:100%;overflow-x:auto">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>Differences and traps in the two languages</caption>
<thead><tr><th scope="col">Topic</th><th scope="col">R</th><th scope="col">Python</th></tr></thead>
<tbody>
<tr><th scope="row">Order of the variables</th><td><code>lm(y ~ x)</code></td><td><code>linregress(x, y)</code></td></tr>
<tr><th scope="row">Missing values</th><td><code>lm()</code> drops the rows without a message</td><td><code>linregress()</code> returns <code>nan</code></td></tr>
<tr><th scope="row">Prediction interval</th><td><code>predict()</code></td><td>not in <code>linregress()</code>; see Step 4</td></tr>
<tr><th scope="row">Residual SD</th><td><code>sigma()</code></td><td>calculate it; <code>stderr</code> belongs to the slope</td></tr>
<tr><th scope="row">Prediction at 60 km</th><td>161.7 minutes, no warning</td><td>161.7 minutes, no warning</td></tr>
</tbody>
</table>
</div>
<p>Check the first row in every script. The variables come in opposite orders, and a wrong order gives no error message, only another line. The last row shows that neither language knows where your data end.</p>

<h2 id="practice">Check yourself</h2>
<details class="clab-answer">
  <summary>1. You exchange the variables and fit distance on time. The slope is 0.351 km per minute. Why is it not 1/2.476 = 0.404?</summary>
  <p>The two fits minimize different errors: the first the errors in time, the second the errors in distance. The product of the two slopes is R²: 2.476 × 0.351 = 0.87. They are reciprocals only if all points lie exactly on a line.</p>
</details>
<details class="clab-answer">
  <summary>2. A colleague records the distance in metres. Which numbers change?</summary>
  <p>The slope, its standard error and its interval are divided by 1,000: the slope is 0.002476 minutes per metre. The intercept, R², the residuals, the p-value and the predictions stay the same. So a small slope does not mean a weak relation. Look at the unit.</p>
</details>
<details class="clab-answer">
  <summary>3. The model predicts 161.7 minutes for 60 km. Would you use this number?</summary>
  <p>No. The longest delivery in the data is 19.9 km. A trip of 60 km may use faster roads, so the time per kilometre can be different. The printed interval does not include this risk, because it assumes that the line continues.</p>
</details>

<h2 id="references">References</h2>
<ul>
  <li>R documentation: <code>?lm</code>, <code>?predict.lm</code>, <code>?rstandard</code>.</li>
  <li>SciPy documentation: <code>scipy.stats.linregress</code>.</li>
  <li>Lessons behind this guide: <a href="/modeling/simple-linear-regression/slope/">slope</a>, <a href="/modeling/simple-linear-regression/r-squared/">R-squared</a>, <a href="/modeling/simple-linear-regression/residuals/">residuals</a>.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/software/two-categorical-variables/">← Guide 3: two categorical variables</a>
    <a class="btn btn-outline" href="/modeling/simple-linear-regression/">Lessons on simple linear regression</a>
    <a class="btn" href="/software/compare-several-groups/">Guide 5: comparing several groups →</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
