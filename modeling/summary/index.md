---
layout: default
title: "Regression: Printable Summary"
description: "Regression on a short sheet to print: six formulas with one checked example, the assumptions and how to check them, limits for diagnostics, and common mistakes."
permalink: /modeling/summary/
sidebar: false
learning_resource: true
translation_pair: regression-summary
math: true
---
<style>
#esa-print-summary[hidden]{display:none}
.esa-rg-cards .card{min-width:0}
.esa-rg-table :is(th,td){text-align:center!important}
@media print{@page{size:A4;margin:8mm 12mm}.esa-lesson-toc,noscript{display:none!important}.hero-card{padding:6px 12px!important}main{font-size:9.5pt!important;line-height:1.35!important}.lead{font-size:10pt!important}.esa-rg-table :is(th,td){padding:2px 6px!important}main li{margin:0!important}.esa-rg-cards{display:grid!important;grid-template-columns:1fr 1fr!important;gap:8px!important}.esa-rg-cards .card{break-inside:avoid;padding:8px!important}.esa-rg-cards .esa-math-ltr{overflow:visible!important}mjx-container[display]{margin:.1em 0!important}.hero-card a[lang]{display:none!important}main h1{font-size:18pt!important;margin:0!important}main h2{font-size:13pt!important}main pre,main pre code{line-height:1.25!important}main section.section{margin:0 0 .25em!important}.lesson-nav,.badge-row{display:none!important}main p,main ul,main h2,main h3{margin-top:.35em!important;margin-bottom:.35em!important}main section{padding:0!important;margin:0 0 .6em!important}main .table-wrap,main pre{break-inside:avoid}main h2{break-after:avoid}main pre,main pre code{background:#fff!important;color:#111!important}main pre{border:1px solid #999!important;padding:6px!important;margin:.3em 0!important}}
</style>
<section class="hero hero-lesson">
  <div class="hero-card">
    <div class="badge-row"><span class="badge">Modeling</span><span class="badge">Regression</span><span class="badge">Summary</span></div>
    <h1>Regression: Summary</h1>
    <p><a href="/ar/modeling/summary/" lang="ar" dir="rtl">اقرأ بالعربية: ملخص الانحدار</a></p>
    <p class="lead">Six formulas with one checked example, the assumptions, the diagnostics and the usual mistakes. For review after the lessons, or to print.</p>
    <div class="hero-actions">
      <button type="button" class="btn" id="esa-print-summary" hidden>Print this summary</button>
      <a class="btn btn-outline" href="/modeling/">All blocks of Modeling</a>
    </div>
    <noscript><p class="muted-mini">To print, use the print command of your browser.</p></noscript>
  </div>
</section>

<section class="section">
  <h2>Before you fit</h2>
<ol class="bullets">
  <li>Decide the purpose: <a href="/modeling/foundations/prediction-vs-explanation/">prediction or explanation</a>.</li>
  <li>For an effect, choose the variables to adjust for from the subject, not from p-values. See <a href="/modeling/multiple-regression/confounding/">Confounding</a>.</li>
  <li>Plot the outcome against each predictor.</li>
  <li>Note the unit of every variable and the range of the data.</li>
</ol>
</section>

<section class="section">
  <h2>Six formulas for one predictor</h2>
<p>The example is <a href="/software/simple-linear-regression/">software guide 4</a>: the time of 58 deliveries (minutes) and the distance (km). S<sub>xx</sub> = Σ(x − x̄)² = 1647.17, and t* = 2.003 is the 97.5% point of the t distribution with n − 2 = 56 degrees of freedom.</p>
<div class="grid grid-2 esa-rg-cards">
  <div class="card">
    <h3><a href="/modeling/simple-linear-regression/least-squares/">The fitted line</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ b_1=\frac{S_{xy}}{S_{xx}},\quad b_0=\bar y-b_1\bar x \]</div>
    <p><strong>Use:</strong> S<sub>xy</sub> = Σ(x − x̄)(y − ȳ). b₁ is the change in the mean of y for one more unit of x.</p>
    <p><strong>Example:</strong> S<sub>xy</sub> = 4077.90, so b₁ = 2.476 minutes per km and b₀ = 13.15.</p>
  </div>
  <div class="card">
    <h3><a href="/modeling/simple-linear-regression/residuals/">Scatter around the line</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ s=\sqrt{\frac{\mathrm{SSE}}{n-2}} \]</div>
    <p><strong>Use:</strong> SSE is the sum of the squared residuals. With p coefficients divide by n − p.</p>
    <p><strong>Example:</strong> SSE = 1513.1, so s = 5.198 minutes.</p>
  </div>
  <div class="card">
    <h3><a href="/modeling/simple-linear-regression/slope/">Interval for the slope</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ b_1\pm t^*\frac{s}{\sqrt{S_{xx}}} \]</div>
    <p><strong>Use:</strong> a wide range of x makes S<sub>xx</sub> large and the interval short.</p>
    <p><strong>Example:</strong> SE = 0.128, 95% interval 2.22 to 2.73.</p>
  </div>
  <div class="card">
    <h3><a href="/modeling/model-fit-comparison/r-squared/">Share of variation</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ R^2=1-\frac{\mathrm{SSE}}{\mathrm{SST}} \]</div>
    <p><strong>Use:</strong> SST = Σ(y − ȳ)². It describes these data and does not show that the model is right.</p>
    <p><strong>Example:</strong> SST = 11608.8, so R² = 0.870.</p>
  </div>
  <div class="card">
    <h3><a href="/modeling/simple-linear-regression/prediction/">Mean of y at x₀</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \hat y_0\pm t^*s\sqrt{h_0} \]</div>
    <p><strong>Use:</strong> h₀ = 1/n + (x₀ − x̄)²/S<sub>xx</sub>. The interval is shortest at x̄.</p>
    <p><strong>Example:</strong> 10 km: 37.9 minutes, 36.5 to 39.3.</p>
  </div>
  <div class="card">
    <h3><a href="/modeling/simple-linear-regression/prediction/">One new case at x₀</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \hat y_0\pm t^*s\sqrt{1+h_0} \]</div>
    <p><strong>Use:</strong> for a single case. More data do not remove the 1 under the root.</p>
    <p><strong>Example:</strong> 10 km: 27.4 to 48.4 minutes.</p>
  </div>
</div>
</section>

<section class="section">
  <h2>With several predictors</h2>
<ul class="bullets">
  <li><strong>Coefficient:</strong> the difference in the mean of y for one more unit of this predictor, with the other predictors in the model held fixed.</li>
  <li><strong>Categories:</strong> k categories need k − 1 dummy variables, next to an intercept. Each one compares a category with the reference category.</li>
  <li><strong>Interaction:</strong> with a term β₃x₁x₂ the slope of x₁ is β₁ + β₃x₂, so β₁ alone is the slope at x₂ = 0.</li>
  <li><strong>Collinearity:</strong> VIF = 1/(1 − R²<sub>j</sub>), where R²<sub>j</sub> comes from regressing predictor j on the others. VIF = 4 doubles the standard error.</li>
  <li><strong>Adjusted R²:</strong> 1 − (1 − R²)(n − 1)/(n − p). For the deliveries it is 0.867.</li>
  <li><strong>Nested models:</strong> F = [(SSE<sub>small</sub> − SSE<sub>large</sub>)/q]/s²<sub>large</sub>, for q extra coefficients. A squared distance gives F = 2.23 with 1 and 55 degrees of freedom, p = 0.14.</li>
</ul>
</section>

<section class="section">
  <h2>Assumptions and checks</h2>
<p>They concern the errors of the model, not the raw outcome:</p>
<div class="table-wrap"><table class="esa-rg-table" style="display:table;min-width:0;white-space:normal"><caption>Assumptions, how to check them and what to do</caption><thead><tr><th scope="col">Assumption</th><th scope="col">Check</th><th scope="col">If it fails</th></tr></thead><tbody><tr><th scope="row"><a href="/modeling/assumptions/linearity/">Linear mean</a></th><td>residuals against fitted values: a curve</td><td>add a term or transform a predictor</td></tr><tr><th scope="row"><a href="/modeling/assumptions/independence/">Independent errors</a></th><td>the design; residuals in time order</td><td>mixed or time-series model, clustered errors</td></tr><tr><th scope="row"><a href="/modeling/assumptions/homoscedasticity/">Constant variance</a></th><td>residual plot: a funnel</td><td>robust standard errors, weights</td></tr><tr><th scope="row"><a href="/modeling/assumptions/normality/">Normal errors</a></th><td>Q–Q plot of the residuals</td><td>less serious for coefficients in large samples; always matters for prediction intervals</td></tr></tbody></table></div>
</section>

<section class="section">
  <h2>Diagnostics for single cases</h2>
<p>These limits say where to look. They are not rules for deleting data. n is the number of cases and p the number of coefficients.</p>
<div class="table-wrap"><table class="esa-rg-table" style="display:table;min-width:0;white-space:normal"><caption>Measures for single cases and when to look closer</caption><thead><tr><th scope="col">Measure</th><th scope="col">Look closer if</th><th scope="col">In the example</th></tr></thead><tbody><tr><th scope="row"><a href="/modeling/diagnostics/leverage/">Leverage h</a></th><td>h &gt; 2p/n</td><td>largest 0.078; limit 0.069</td></tr><tr><th scope="row"><a href="/modeling/diagnostics/residuals/">Studentized residual t</a></th><td>|t| &gt; 3</td><td>largest 2.45</td></tr><tr><th scope="row"><a href="/modeling/diagnostics/cooks-distance/">Cook’s distance D</a></th><td>D stands out from the rest</td><td>largest 0.16</td></tr></tbody></table></div>
<p>Here t leaves the case out when it estimates the scatter (<code>rstudent()</code> in R). Fit the model with and without a suspicious case, and report both.</p>
</section>

<section class="section">
  <h2>Yes-or-no outcomes: logistic regression</h2>
<div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \log\frac{p}{1-p}=\beta_0+\beta_1x \]</div>
<p>The odds are multiplied by e<sup>β₁</sup> for each additional unit of x. In the <a href="/modeling/extensions/logistic-regression/">lesson with ten students</a> the fit is −3.722 + 0.677x. One more hour of study multiplies the odds of passing by 1.97. After 6 hours the log-odds are 0.34, and the probability is 1/(1 + e<sup>−0.34</sup>) = 0.58. An odds ratio of 1.97 does not mean “1.97 times as likely”.</p>
</section>

<section class="section">
  <h2>Common mistakes</h2>
<ul class="bullets">
  <li><strong>Extrapolation:</strong> a prediction outside the range of the data. The software gives no warning.</li>
  <li><strong>Causal wording:</strong> “x increases y” needs a design or arguments that support it.</li>
  <li><strong>Selection with the same data:</strong> after a search for the best predictors, the usual p-values and intervals are too optimistic.</li>
  <li><strong>R² as a goal:</strong> it never falls when you add a predictor, even a useless one.</li>
  <li><strong>“Not significant” read as “no effect”:</strong> look at the interval.</li>
</ul>
</section>

<section class="section">
  <h2>In R</h2>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="R code">
<pre><code>fit &lt;- lm(y ~ x1 + x2, data = d)
summary(fit); confint(fit)
plot(fitted(fit), resid(fit)); qqnorm(resid(fit))
hatvalues(fit); rstudent(fit); cooks.distance(fit)
predict(fit, new, interval = "prediction")
glm(z ~ x1, family = binomial, data = d)</code></pre>
</div>
<p><code>y</code> is a numerical outcome, <code>z</code> a 0/1 outcome, and <code>new</code> a data frame with the new cases.</p>
</section>

<section class="section">
  <h2>How to report</h2>
<ul class="bullets">
  <li>Give n, the model, each important coefficient with its unit and interval, the residual standard deviation or R², and the checks you made.</li>
  <li>Example: “Each additional kilometre was associated with 2.48 more minutes (95% CI 2.22 to 2.73; n = 58; R² = 0.87).”</li>
</ul>
</section>

<section class="section section-slim">
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/modeling/">← All blocks of Modeling</a>
    <a class="btn" href="/modeling/case-study/">Next: the case study →</a>
  </div>
</section>

<script>
(function(){"use strict";const b=document.getElementById("esa-print-summary");if(!b)return;b.hidden=false;b.addEventListener("click",()=>window.print());})();
</script>
