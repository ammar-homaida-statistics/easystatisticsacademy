---
layout: default
title: "Guide 8: Before and After with a Control Group in R and Python"
description: "Analyze a before/after study with a control group in R and Python: paired changes, change scores, analysis of covariance, model checks and a report."
permalink: /software/before-after-control/
sidebar: false
learning_resource: true
translation_pair: software-before-after-control
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">Software</span>
      <span class="badge">Guide 8</span>
      <span class="badge">R and Python</span>
    </div>
    <h1>Before and After with a Control Group in R and Python</h1>
    <p><a href="/ar/software/before-after-control/" lang="ar" dir="rtl">اقرأ بالعربية: قبل وبعد مع مجموعة ضابطة في R وPython</a></p>
    <p class="lead">Everyone is measured twice, but only one group gets the course. Estimate its effect correctly and finish with a paragraph for a report. Both languages follow the same five steps and give the same numbers.</p>
    <p class="muted-mini">The data are invented: 84 volunteers, their group, and their reading speed in words per minute before and after six weeks.</p>
    <noscript><p class="muted-mini">Without JavaScript the R and Python versions appear one below the other.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/software/">Software overview</a>
      <a class="btn btn-outline" href="/software/logistic-regression/">Guide 7: logistic regression</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="On this page"><details><summary>On this page</summary><ol>
  <li><a href="#start">Before you start</a></li>
  <li><a href="#load">Step 1: Load and look</a></li>
  <li><a href="#within">Step 2: The change within each group</a></li>
  <li><a href="#compare">Step 3: Compare the groups</a></li>
  <li><a href="#check">Step 4: Check the model</a></li>
  <li><a href="#report">Step 5: Report</a></li>
  <li><a href="#not-random">Without random assignment</a></li>
  <li><a href="#differences">Where the software can surprise you</a></li>
  <li><a href="#practice">Check yourself</a></li>
  <li><a href="#references">References</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="start">Before you start</h2>
<p>The question: does a six-week course raise reading speed? Each person was measured before and after. Half of the volunteers were assigned at random to the course. The others formed the control group and got the course later.</p>
<p>Why a control group? People also change without a course. They know the test the second time, and people who start with an extreme value tend to move back toward the average (<a href="/applied-statistics/common-mistakes/overinterpretation-of-results/">regression to the mean</a>). The change in one group mixes all of this with the effect of the course. The control group shows how much of it happens anyway.</p>
<p>The main analysis is an <strong>analysis of covariance</strong>: a regression of the value after on the value before and the group. It is a special case of <a href="/software/multiple-linear-regression/">multiple linear regression</a> (guide 6). It assumes independent people, a straight line for the value before with the same slope in both groups, and errors with constant variance.</p>
<p>You need R 4.0 or later, or Python 3 with pandas, SciPy 1.11 or later and statsmodels. The output below comes from R 4.3.3, pandas 3.0.5, SciPy 1.18.1 and statsmodels 0.15.0.</p>
<ul>
  <li><a href="/software/before-after-control/reading.csv" download>Data: reading.csv</a></li>
  <li><a href="/software/before-after-control/before-after-control.R" download>R script: before-after-control.R</a></li>
  <li><a href="/software/before-after-control/before-after-control.py" download>Python script: before-after-control.py</a></li>
</ul>

<h2 id="load">Step 1: Load and look</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>url &lt;- "https://easystatisticsacademy.com/software/before-after-control/reading.csv"
d &lt;- read.csv(url)
table(d$group, missing_after = is.na(d$after))
d &lt;- d[complete.cases(d), ]
d$group &lt;- factor(d$group, levels = c("control", "course"))
d$change &lt;- d$after - d$before
by_group &lt;- split(d, d$group)
columns &lt;- c("before", "after", "change")
round(t(sapply(by_group, function(g) colMeans(g[columns]))), 1)
round(t(sapply(by_group, function(g) sapply(g[columns], sd))), 1)
round(sapply(by_group, function(g) cor(g$before, g$after)), 2)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>         missing_after
          FALSE TRUE
  control    41    1
  course     40    2
        before after change
control  177.8 187.3    9.5
course   174.4 196.6   22.1
        before after change
control   19.4  21.7   19.2
course    26.8  24.2   20.8
control  course
   0.57    0.67</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import pandas as pd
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
    print(name, round(g["before"].corr(g["after"]), 2))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>         size  count
group
control    42     41
course     42     40
         before  after  change
group
control   177.8  187.3     9.5
course    174.4  196.6    22.1
         before  after  change
group
control    19.4   21.7    19.2
course     26.8   24.2    20.8
control 0.57
course 0.67</code></pre>
  </div>
</div>
<p>Of 84 people, 81 came to the second test: 41 of 42 in the control group and 40 of 42 in the course group. We analyze these 81 and report the three missing ones. If many more people had left one group than the other, the comparison could be biased.</p>
<p>Two things stand out. The control group also read faster the second time, by 9.5 words per minute. And the course group started 3.4 words lower, by chance. The values before and after are correlated (0.57 and 0.67), so the value before carries information about the value after.</p>

<h2 id="within">Step 2: The change within each group</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>within &lt;- sapply(by_group, function(g) {
  t &lt;- t.test(g$after, g$before, paired = TRUE)
  c(change = mean(g$change), low = t$conf.int[1], high = t$conf.int[2], p = t$p.value)
})
round(t(within)[, 1:3], 2)
signif(within["p", ], 2)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>        change   low  high
control   9.51  3.45 15.58
course   22.12 15.47 28.78
control  course
2.9e-03 5.1e-08</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>for name, g in d.groupby("group"):
    t = stats.ttest_rel(g["after"], g["before"])
    ci = t.confidence_interval()
    print(f"{name}: {g['change'].mean():.2f} ({ci.low:.2f} to {ci.high:.2f}), p = {t.pvalue:.1e}")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>control: 9.51 (3.45 to 15.58), p = 2.9e-03
course: 22.12 (15.47 to 28.78), p = 5.1e-08</code></pre>
  </div>
</div>
<p>In the course group the speed rose by 22.1 words per minute (95% CI 15.5 to 28.8). Without a control group this would look like the effect of the course. But the control group rose by 9.5 words (3.4 to 15.6), also clearly above zero.</p>
<div class="concept-box"><p><strong>Do not compare two p-values.</strong> “Significant in the course group, not significant in the control group” would not show that the course works, and here both changes are significant. The question is about the difference between the groups, so test that difference.</p></div>

<h2 id="compare">Step 3: Compare the groups</h2>
<p>There are three ways to compare the groups, and each is one line of code:</p>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>after_only &lt;- lm(after ~ group, data = d)
change &lt;- lm(change ~ group, data = d)
ancova &lt;- lm(after ~ before + group, data = d)
effect &lt;- function(fit) c(coef(summary(fit))["groupcourse", 1:2],
                          confint(fit)["groupcourse", ], p = coef(summary(fit))["groupcourse", 4])
round(rbind(after_only = effect(after_only), change = effect(change), ancova = effect(ancova)), 3)
round(coef(ancova), 3)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>           Estimate Std. Error  2.5 % 97.5 %     p
after_only    9.258      5.105 -0.903 19.419 0.074
change       12.613      4.448  3.759 21.467 0.006
ancova       11.327      4.015  3.333 19.320 0.006
(Intercept)      before groupcourse
     77.676       0.617      11.327</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>fits = {"after only": smf.ols("after ~ group", data=d).fit(),
        "change": smf.ols("change ~ group", data=d).fit(),
        "ancova": smf.ols("after ~ before + group", data=d).fit()}
term = "group[T.course]"
rows = {k: [f.params[term], f.bse[term], *f.conf_int().loc[term], f.pvalues[term]] for k, f in fits.items()}
print(pd.DataFrame(rows, index=["effect", "SE", "low", "high", "p"]).T.round(3))
ancova = fits["ancova"]
print(ancova.params.round(3).to_dict())</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>            effect     SE    low    high      p
after only   9.258  5.105 -0.903  19.419  0.074
change      12.613  4.448  3.759  21.467  0.006
ancova      11.327  4.015  3.333  19.320  0.006
{'Intercept': 77.676, 'group[T.course]': 11.327, 'before': 0.617}</code></pre>
  </div>
</div>
<ul>
  <li><strong>After only:</strong> 9.3 words (−0.9 to 19.4). It ignores the lower start of the course group and the information in the first test.</li>
  <li><strong>Change:</strong> 12.6 words (3.8 to 21.5). It subtracts the whole start value.</li>
  <li><strong>Analysis of covariance:</strong> 11.3 words (3.3 to 19.3). It compares people with the same start value. The data decide how much of the start value counts: 0.617 per word.</li>
</ul>
<svg viewBox="0 0 340 236" role="img" aria-labelledby="bac-fig-t bac-fig-d" direction="ltr" style="display:block;width:100%;max-width:520px;height:auto;margin:1rem auto" font-size="13" fill="#102a43"><title id="bac-fig-t">Reading speed after the six weeks against the speed before</title><desc id="bac-fig-d">Scatterplot of 81 people. The points rise with the value before. The line of the course group, dashed, lies 11.3 words above the line of the control group, and the two lines are parallel.</desc><text x="82" y="208" text-anchor="middle">100</text><text x="177" y="208" text-anchor="middle">150</text><text x="271" y="208" text-anchor="middle">200</text><line x1="44" x2="328" y1="150.8" y2="150.8" stroke="#dce7ec"/><text x="38" y="154.8" text-anchor="end">150</text><line x1="44" x2="328" y1="85.4" y2="85.4" stroke="#dce7ec"/><text x="38" y="89.4" text-anchor="end">200</text><line x1="44" x2="328" y1="20.0" y2="20.0" stroke="#dce7ec"/><text x="38" y="24.0" text-anchor="end">250</text><circle cx="240.9" cy="97.2" r="3" fill="none" stroke="#0f766e"/><circle cx="203.0" cy="170.4" r="3" fill="none" stroke="#0f766e"/><circle cx="227.7" cy="99.8" r="3" fill="none" stroke="#0f766e"/><path d="M217.1 74.9h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="199.3" cy="105.0" r="3" fill="none" stroke="#0f766e"/><circle cx="220.1" cy="81.5" r="3" fill="none" stroke="#0f766e"/><circle cx="193.6" cy="90.6" r="3" fill="none" stroke="#0f766e"/><path d="M253.1 101.1h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M186.8 98.5h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M268.2 30.5h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="239.0" cy="110.2" r="3" fill="none" stroke="#0f766e"/><circle cx="184.1" cy="115.5" r="3" fill="none" stroke="#0f766e"/><path d="M262.5 114.2h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="201.1" cy="89.3" r="3" fill="none" stroke="#0f766e"/><circle cx="182.2" cy="115.5" r="3" fill="none" stroke="#0f766e"/><path d="M226.5 84.1h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="189.8" cy="129.8" r="3" fill="none" stroke="#0f766e"/><path d="M253.1 52.7h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="239.0" cy="105.0" r="3" fill="none" stroke="#0f766e"/><circle cx="271.2" cy="107.6" r="3" fill="none" stroke="#0f766e"/><circle cx="250.4" cy="99.8" r="3" fill="none" stroke="#0f766e"/><path d="M201.9 84.1h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="225.8" cy="152.1" r="3" fill="none" stroke="#0f766e"/><circle cx="225.8" cy="57.9" r="3" fill="none" stroke="#0f766e"/><circle cx="167.1" cy="112.8" r="3" fill="none" stroke="#0f766e"/><path d="M207.6 55.3h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="138.7" cy="144.2" r="3" fill="none" stroke="#0f766e"/><path d="M230.3 67.1h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M220.9 56.6h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="203.0" cy="127.2" r="3" fill="none" stroke="#0f766e"/><circle cx="237.1" cy="84.1" r="3" fill="none" stroke="#0f766e"/><circle cx="248.5" cy="85.4" r="3" fill="none" stroke="#0f766e"/><path d="M175.4 129.8h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="229.5" cy="111.5" r="3" fill="none" stroke="#0f766e"/><path d="M207.6 99.8h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M184.9 103.7h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M198.1 116.8h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="223.9" cy="64.5" r="3" fill="none" stroke="#0f766e"/><circle cx="237.1" cy="60.5" r="3" fill="none" stroke="#0f766e"/><circle cx="231.4" cy="108.9" r="3" fill="none" stroke="#0f766e"/><path d="M92.1 131.2h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M139.5 103.7h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M319.3 42.2h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="271.2" cy="110.2" r="3" fill="none" stroke="#0f766e"/><path d="M239.8 51.4h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M166.0 123.3h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="212.5" cy="110.2" r="3" fill="none" stroke="#0f766e"/><circle cx="276.9" cy="77.5" r="3" fill="none" stroke="#0f766e"/><path d="M251.2 71.0h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M283.3 44.8h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="263.6" cy="114.2" r="3" fill="none" stroke="#0f766e"/><circle cx="312.9" cy="67.1" r="3" fill="none" stroke="#0f766e"/><path d="M243.6 122.0h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M258.7 77.5h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M245.5 91.9h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="276.9" cy="72.3" r="3" fill="none" stroke="#0f766e"/><path d="M270.1 78.8h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="231.4" cy="63.2" r="3" fill="none" stroke="#0f766e"/><path d="M48.6 174.3h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="193.6" cy="118.1" r="3" fill="none" stroke="#0f766e"/><path d="M205.7 80.2h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M253.1 95.8h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="193.6" cy="137.7" r="3" fill="none" stroke="#0f766e"/><path d="M226.5 86.7h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="299.6" cy="43.5" r="3" fill="none" stroke="#0f766e"/><path d="M253.1 115.5h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M215.2 142.9h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M186.8 136.4h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="261.7" cy="101.1" r="3" fill="none" stroke="#0f766e"/><circle cx="265.5" cy="59.2" r="3" fill="none" stroke="#0f766e"/><path d="M215.2 55.3h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="216.3" cy="139.0" r="3" fill="none" stroke="#0f766e"/><path d="M194.4 89.3h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="197.4" cy="145.5" r="3" fill="none" stroke="#0f766e"/><circle cx="282.6" cy="91.9" r="3" fill="none" stroke="#0f766e"/><path d="M220.9 76.2h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M304.2 61.8h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M196.3 122.0h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M222.8 94.5h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><path d="M247.4 56.6h6m-3 -3v6" stroke="#1d4ed8" fill="none"/><circle cx="231.4" cy="103.7" r="3" fill="none" stroke="#0f766e"/><line x1="51.6" y1="177.6" x2="324.2" y2="61.4" stroke="#0f766e" stroke-width="2.2"/><line x1="51.6" y1="162.8" x2="324.2" y2="46.6" stroke="#1d4ed8" stroke-width="2.2" stroke-dasharray="6 4"/><text x="52" y="100" fill="#1d4ed8">+ course</text><ellipse cx="243" cy="166" rx="3.5" ry="3.5" fill="none" stroke="#0f766e" stroke-width="1.5"/><text x="252" y="170" fill="#0f766e">control</text><text x="186" y="228" text-anchor="middle">before (words per minute); vertical: after</text></svg>
<p>After random assignment all three are fair: on average over many studies they give the true effect (the third one approximately). They differ in precision. Let ρ be the correlation between before and after, with the same spread at both times. In large samples the variances of the three estimates are then in this proportion:</p>
<div style="max-width:100%;overflow-x:auto">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:anywhere">
<caption>Variance of the estimated effect relative to “after only”</caption>
<thead><tr><th scope="col">Correlation ρ</th><th scope="col">After only</th><th scope="col">Change: 2(1 − ρ)</th><th scope="col">Covariance: 1 − ρ²</th></tr></thead>
<tbody>
<tr><th scope="row">0.3</th><td>1</td><td>1.40</td><td>0.91</td></tr>
<tr><th scope="row">0.5</th><td>1</td><td>1.00</td><td>0.75</td></tr>
<tr><th scope="row">0.8</th><td>1</td><td>0.40</td><td>0.36</td></tr>
</tbody>
</table>
</div>
<p>The change is less precise than the value after alone if the correlation is below 0.5. The analysis of covariance is never worse than the other two in this table, and it does not depend on which group started higher by chance (Vickers &amp; Altman, 2001). So it is a good choice to fix in the plan. Do not calculate all three and report the best-looking one.</p>

<h2 id="check">Step 4: Check the model</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>slopes &lt;- lm(after ~ before * group, data = d)
round(coef(summary(slopes))["before:groupcourse", c(1, 2, 4)], 3)
round(tapply(residuals(ancova), d$group, sd), 1)
round(range(rstudent(ancova)), 2)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>  Estimate Std. Error   Pr(&gt;|t|)
    -0.027      0.183      0.882
control  course
   17.9    18.0
[1] -2.55  1.99</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>slopes = smf.ols("after ~ before * group", data=d).fit()
term2 = "before:group[T.course]"
print(round(slopes.params[term2], 3), round(slopes.bse[term2], 3), round(slopes.pvalues[term2], 3))
print(ancova.resid.groupby(d["group"]).std().round(1).to_dict())
t = ancova.get_influence().resid_studentized_external
print(round(t.min(), 2), round(t.max(), 2))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>-0.027 0.183 0.882
{'control': 17.9, 'course': 18.0}
-2.55 1.99</code></pre>
  </div>
</div>
<ul>
  <li><strong>Same slope in both groups?</strong> The slopes differ by −0.027 (SE 0.183, p = 0.88). The data show no sign of different slopes, but they cannot exclude a moderate difference.</li>
  <li><strong>Same spread?</strong> The residuals have standard deviations of 17.9 and 18.0.</li>
  <li><strong>Unusual people?</strong> The studentized residuals lie between −2.55 and 1.99. With 81 people this is ordinary.</li>
</ul>
<p>Look at the scatterplot as well. A curve or a group of points far from the line would be visible there first.</p>

<h2 id="report">Step 5: Report</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>at &lt;- data.frame(before = mean(d$before), group = c("control", "course"))
round(cbind(before = at$before, predict(ancova, at, interval = "confidence")), 1)
e &lt;- effect(ancova)
sprintf("difference %.1f words per minute (95%% CI %.1f to %.1f), p = %.3f", e[1], e[3], e[4], e[5])</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>  before   fit   lwr   upr
1  176.1 186.3 180.7 191.9
2  176.1 197.6 191.9 203.3
[1] "difference 11.3 words per minute (95% CI 3.3 to 19.3), p = 0.006"</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>at = pd.DataFrame({"before": d["before"].mean(), "group": ["control", "course"]})
pred = ancova.get_prediction(at).summary_frame()
print(at["before"].round(1).tolist(), pred[["mean", "mean_ci_lower", "mean_ci_upper"]].round(1).to_string(), sep="\n")
e = rows["ancova"]
print(f"difference {e[0]:.1f} words per minute (95% CI {e[2]:.1f} to {e[3]:.1f}), p = {e[4]:.3f}")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>[176.1, 176.1]
    mean  mean_ci_lower  mean_ci_upper
0  186.3          180.7          191.9
1  197.6          191.9          203.3
difference 11.3 words per minute (95% CI 3.3 to 19.3), p = 0.006</code></pre>
  </div>
</div>
<p>The two predicted values are for a person who starts at the average of 176.1 words per minute. They are called adjusted means. Their difference is the estimated effect.</p>
<div class="concept-box"><strong>A paragraph for a report:</strong><p>Eighty-four volunteers were assigned at random to a six-week reading course or to a waiting control group. Reading speed was measured before and after in 81 of them (course 40, control 41). In an analysis of covariance with the speed before the course, the speed after six weeks was 11.3 words per minute higher in the course group (95% CI 3.3 to 19.3, p = 0.006). The adjusted means were 197.6 and 186.3. Within the control group the speed rose by 9.5 words per minute.</p></div>
<p>The interval reaches from a small gain to a large one. Whether 11 words per minute are worth a six-week course is a question of use and cost, not of the p-value.</p>

<h2 id="not-random">Without random assignment</h2>
<p>If people choose their group themselves, the groups can differ from the start in ways that matter. Then the two methods can give different answers, and no test tells you which one is right. The change asks whether the groups gained differently. The analysis of covariance asks whether people with the same start value end differently. Lord (1967) showed with one example that the first answer can be “no” and the second “yes”.</p>
<p>In such a study decide from knowledge about the causes what must be adjusted for, as the lesson on <a href="/modeling/multiple-regression/confounding/">confounding</a> explains, and describe the result as an association.</p>

<h2 id="differences">Where the software can surprise you</h2>
<div style="max-width:100%;overflow-x:auto">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:anywhere">
<caption>Differences and traps in the two languages</caption>
<thead><tr><th scope="col">Topic</th><th scope="col">R</th><th scope="col">Python</th></tr></thead>
<tbody>
<tr><th scope="row">Sign of the change</th><td><code>t.test(after, before, paired = TRUE)</code>: after minus before</td><td><code>ttest_rel(after, before)</code>: after minus before</td></tr>
<tr><th scope="row">Missing values</th><td><code>lm</code> drops the row silently</td><td>the formula functions do the same; <code>ttest_rel</code> returns <code>nan</code></td></tr>
<tr><th scope="row">Reference group</th><td>first level in alphabetical order, here control; set it with <code>factor(levels = )</code></td><td>also alphabetical; set it with <code>C(group, Treatment("control"))</code></td></tr>
<tr><th scope="row">Paired test with a formula</th><td>since R 4.4.0 <code>t.test(y ~ g, paired = TRUE)</code> stops with an error; give two vectors</td><td>two columns are always needed</td></tr>
</tbody>
</table>
</div>

<h2 id="practice">Check yourself</h2>
<details class="clab-answer">
  <summary>1. Why is the analysis of covariance estimate (11.3) between the other two (9.3 and 12.6)?</summary>
  <p>The course group started 3.4 words lower. “After only” gives back nothing of this, the change gives back all of it, and the analysis of covariance gives back 0.617 × 3.35 = 2.07 words: 9.26 + 2.07 = 11.33.</p>
</details>
<details class="clab-answer">
  <summary>2. You add the value before to the model for the change. What happens to the estimated effect?</summary>
  <p>Nothing: it is again 11.3 with the same standard error. Only the coefficient of the value before changes, from 0.617 to −0.383. After adjustment for the value before, both outcomes ask the same question.</p>
</details>
<details class="clab-answer">
  <summary>3. A study without a control group reports “+22.1 words, p &lt; 0.001” as the effect of the course. What is wrong?</summary>
  <p>In our data 9.5 of these words also appear without the course. The estimate of the effect would be about twice as large as 11.3, and the small p-value says nothing about this error.</p>
</details>

<h2 id="references">References</h2>
<ul>
  <li>Lord, F. M. (1967). A paradox in the interpretation of group comparisons. <em>Psychological Bulletin</em>, 68(5), 304–305.</li>
  <li>Vickers, A. J., &amp; Altman, D. G. (2001). Analysing controlled trials with baseline and follow up measurements. <em>BMJ</em>, 323(7321), 1123–1124.</li>
  <li>R documentation: <code>?t.test</code>, <code>?lm</code>, <code>?predict.lm</code>. SciPy documentation: <code>scipy.stats.ttest_rel</code>. statsmodels documentation: <code>statsmodels.formula.api.ols</code>.</li>
  <li>Lessons behind this guide: <a href="/inference/classical-tests/paired-t-test/">paired t-test</a>, <a href="/modeling/multiple-regression/adjusted-effects/">adjusted effects</a>, <a href="/modeling/multiple-regression/interactions/">interactions</a>, and <a href="/applied-statistics/effect-sizes/common-interpretation-mistakes/">common interpretation mistakes</a>.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/software/logistic-regression/">← Guide 7: logistic regression</a>
    <a class="btn" href="/software/">All software guides →</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
