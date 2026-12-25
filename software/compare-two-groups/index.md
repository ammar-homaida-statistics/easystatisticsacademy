---
layout: default
title: "Guide 2: Comparing Two Groups in R and Python"
description: "Compare two independent groups in R and Python: counts, plot, Welch t-test, confidence interval, effect size and a report sentence, with exact output."
permalink: /software/compare-two-groups/
sidebar: false
learning_resource: true
translation_pair: software-compare-two-groups
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">Software</span>
      <span class="badge">Guide 2</span>
      <span class="badge">R and Python</span>
    </div>
    <h1>Comparing Two Groups in R and Python</h1>
    <p><a href="/ar/software/compare-two-groups/" lang="ar" dir="rtl">اقرأ بالعربية: مقارنة مجموعتين في R وPython</a></p>
    <p class="lead">Start from clean data and finish with one sentence for a report. Both languages follow the same five steps and give the same numbers.</p>
    <p class="muted-mini">The data are the cleaned file from Guide 1. They are invented: 20 students, their course mode and exam score.</p>
    <noscript><p class="muted-mini">Without JavaScript the R and Python versions appear one below the other.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/software/">Software overview</a>
      <a class="btn btn-outline" href="/software/import-to-description/">Guide 1: import and description</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="On this page"><details><summary>On this page</summary><ol>
  <li><a href="#start">Before you start</a></li>
  <li><a href="#load">Step 1: Load and count</a></li>
  <li><a href="#plot">Step 2: Plot the values</a></li>
  <li><a href="#test">Step 3: Welch test and confidence interval</a></li>
  <li><a href="#effect">Step 4: Effect size</a></li>
  <li><a href="#report">Step 5: Report</a></li>
  <li><a href="#differences">Where R and Python differ</a></li>
  <li><a href="#practice">Check yourself</a></li>
  <li><a href="#references">References</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="start">Before you start</h2>
<p>The question: does the mean exam score differ between campus and online students? Each student belongs to one group only, so the groups are independent. For two values from the same person, use a <a href="/inference/classical-tests/paired-t-test/">paired t-test</a>.</p>
<p>You need R 4.0 or later, or Python 3 with pandas, Matplotlib and SciPy 1.11 or later. The output below comes from R 4.3.3, pandas 3.0.5 and SciPy 1.18.1.</p>
<ul>
  <li><a href="/software/compare-two-groups/study-habits-clean.csv" download>Data: study-habits-clean.csv</a></li>
  <li><a href="/software/compare-two-groups/compare-two-groups.R" download>R script: compare-two-groups.R</a></li>
  <li><a href="/software/compare-two-groups/compare-two-groups.py" download>Python script: compare-two-groups.py</a></li>
</ul>

<h2 id="load">Step 1: Load and count</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>url &lt;- "https://easystatisticsacademy.com/software/compare-two-groups/study-habits-clean.csv"
d &lt;- read.csv(url)
table(d$mode, is.na(d$score))
d &lt;- d[!is.na(d$score), ]</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>
         FALSE TRUE
  campus     9    1
  online    10    0</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

url = "https://easystatisticsacademy.com/software/compare-two-groups/study-habits-clean.csv"
d = pd.read_csv(url)
print(pd.crosstab(d["mode"], d["score"].isna()))
d = d.dropna(subset=["score"])</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>score   False  True
mode
campus      9      1
online     10      0</code></pre>
  </div>
</div>
<p>One campus student has no exam score. That leaves 9 campus and 10 online students. Report such a loss: if students who miss an exam differ from the others, the comparison can be biased.</p>

<h2 id="plot">Step 2: Plot the values</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>stripchart(score ~ mode, data = d, vertical = TRUE,
           method = "stack", pch = 19, ylab = "Exam score")
tapply(d$score, d$mode, range)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>$campus
[1] 65 90

$online
[1] 55 83</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>plt.scatter(d["mode"], d["score"])
plt.ylabel("Exam score")
plt.show()
print(d.groupby("mode")["score"].agg(["min", "max"]))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>         min   max
mode
campus  65.0  90.0
online  55.0  83.0</code></pre>
  </div>
</div>
<svg viewBox="0 0 340 260" role="img" aria-labelledby="cg-t cg-d" direction="ltr" style="display:block;width:100%;max-width:480px;height:auto;margin:1rem auto" font-size="13" fill="#102a43"><title id="cg-t">Exam scores by course mode</title><desc id="cg-d">Dot plot. Campus: 9 scores from 65 to 90 with mean 77.0. Online: 10 scores from 55 to 83 with mean 68.2. The two groups overlap.</desc><line x1="44" x2="330" y1="220" y2="220" stroke="#dce7ec"/><text x="38" y="224" text-anchor="end">50</text><line x1="44" x2="330" y1="175" y2="175" stroke="#dce7ec"/><text x="38" y="179" text-anchor="end">60</text><line x1="44" x2="330" y1="130" y2="130" stroke="#dce7ec"/><text x="38" y="134" text-anchor="end">70</text><line x1="44" x2="330" y1="85" y2="85" stroke="#dce7ec"/><text x="38" y="89" text-anchor="end">80</text><line x1="44" x2="330" y1="40" y2="40" stroke="#dce7ec"/><text x="38" y="44" text-anchor="end">90</text><circle cx="120" cy="152.5" r="5" fill="#0f766e" fill-opacity=".75"/><circle cx="120" cy="134.5" r="5" fill="#0f766e" fill-opacity=".75"/><circle cx="120" cy="121" r="5" fill="#0f766e" fill-opacity=".75"/><circle cx="120" cy="112" r="5" fill="#0f766e" fill-opacity=".75"/><circle cx="120" cy="94" r="5" fill="#0f766e" fill-opacity=".75"/><circle cx="120" cy="89.5" r="5" fill="#0f766e" fill-opacity=".75"/><circle cx="120" cy="80.5" r="5" fill="#0f766e" fill-opacity=".75"/><circle cx="120" cy="62.5" r="5" fill="#0f766e" fill-opacity=".75"/><circle cx="120" cy="40" r="5" fill="#0f766e" fill-opacity=".75"/><line x1="94" x2="146" y1="98.5" y2="98.5" stroke="#0f766e" stroke-width="3"/><text x="151" y="102.5">77.0</text><text x="120" y="246" text-anchor="middle">campus</text><circle cx="250" cy="197.5" r="5" fill="#9a3412" fill-opacity=".75"/><circle cx="250" cy="184" r="5" fill="#9a3412" fill-opacity=".75"/><circle cx="250" cy="166" r="5" fill="#9a3412" fill-opacity=".75"/><circle cx="250" cy="157" r="5" fill="#9a3412" fill-opacity=".75"/><circle cx="250" cy="148" r="5" fill="#9a3412" fill-opacity=".75"/><circle cx="250" cy="130" r="5" fill="#9a3412" fill-opacity=".75"/><circle cx="250" cy="125.5" r="5" fill="#9a3412" fill-opacity=".75"/><circle cx="250" cy="116.5" r="5" fill="#9a3412" fill-opacity=".75"/><circle cx="250" cy="85" r="5" fill="#9a3412" fill-opacity=".75"/><circle cx="250" cy="71.5" r="5" fill="#9a3412" fill-opacity=".75"/><line x1="224" x2="276" y1="138.1" y2="138.1" stroke="#9a3412" stroke-width="3"/><text x="281" y="142.1">68.2</text><text x="250" y="246" text-anchor="middle">online</text></svg>
<p>The figure is redrawn here with the two means as lines. Look at three things before the test: single extreme values, strong skewness, and very different spreads. None of them is visible here. The groups overlap, and most of the scores lie in the range that both groups share.</p>

<h2 id="test">Step 3: Welch test and confidence interval</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>result &lt;- t.test(score ~ mode, data = d)
result</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>	Welch Two Sample t-test

data:  score by mode
t = 2.2708, df = 16.99, p-value = 0.03645
alternative hypothesis: true difference in means between group campus and group online is not equal to 0
95 percent confidence interval:
  0.6235262 16.9764738
sample estimates:
mean in group campus mean in group online
                77.0                 68.2</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>campus = d.loc[d["mode"] == "campus", "score"]
online = d.loc[d["mode"] == "online", "score"]
result = stats.ttest_ind(campus, online, equal_var=False)
ci = result.confidence_interval()
print(f"t = {result.statistic:.4f}, df = {result.df:.3f}, p = {result.pvalue:.5f}")
print(f"95% CI: {ci.low:.4f} to {ci.high:.4f}")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>t = 2.2708, df = 16.990, p = 0.03645
95% CI: 0.6235 to 16.9765</code></pre>
  </div>
</div>
<p>The <a href="/inference/classical-tests/two-sample-t-test-independent/">Welch t-test</a> does not assume equal variances, so no test of the variances is needed first. The estimated difference is 8.8 points, and the 95% confidence interval goes from 0.6 to 17.0.</p>
<p>Read the interval before the p-value. The data are compatible with a difference of less than one point and with one of 17 points. The p-value of 0.036 says that a difference of exactly zero fits the data poorly. It does not say how large the difference is.</p>

<h2 id="effect">Step 4: Effect size</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>g &lt;- split(d$score, d$mode)
n &lt;- lengths(g)
s &lt;- sapply(g, sd)
diff &lt;- mean(g$campus) - mean(g$online)
sp &lt;- sqrt(sum((n - 1) * s^2) / (sum(n) - 2))
hedges &lt;- diff / sp * (1 - 3 / (4 * sum(n) - 9))
round(c(difference = diff, pooled_sd = sp, d = diff / sp, g = hedges), 2)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>difference  pooled_sd          d          g
      8.80       8.50       1.04       0.99</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>n1, n2 = len(campus), len(online)
diff = campus.mean() - online.mean()
sp = (((n1 - 1) * campus.var() + (n2 - 1) * online.var()) / (n1 + n2 - 2)) ** 0.5
hedges = diff / sp * (1 - 3 / (4 * (n1 + n2) - 9))
print(f"difference {diff:.2f}, pooled SD {sp:.2f}, d {diff / sp:.2f}, g {hedges:.2f}")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>difference 8.80, pooled SD 8.50, d 1.04, g 0.99</code></pre>
  </div>
</div>
<p>Cohen’s d divides the difference by the pooled standard deviation: 8.80 / 8.50 = 1.04. In small samples d is too large on average, and Hedges’ g corrects this: 0.99. The unit of the score is familiar here, so the difference in points is the more useful number. A standardized effect helps when studies used different scales.</p>

<h2 id="report">Step 5: Report</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>sprintf("difference %.1f, 95%% CI %.1f to %.1f, t(%.2f) = %.2f, p = %.3f",
        diff, result$conf.int[1], result$conf.int[2],
        result$parameter, result$statistic, result$p.value)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>[1] "difference 8.8, 95% CI 0.6 to 17.0, t(16.99) = 2.27, p = 0.036"</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>print(f"difference {diff:.1f}, 95% CI {ci.low:.1f} to {ci.high:.1f}, "
      f"t({result.df:.2f}) = {result.statistic:.2f}, p = {result.pvalue:.3f}")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>difference 8.8, 95% CI 0.6 to 17.0, t(16.99) = 2.27, p = 0.036</code></pre>
  </div>
</div>
<div class="concept-box"><strong>A paragraph for a report:</strong><p>Exam scores were available for 9 campus and 10 online students (one campus score was missing). The mean was 77.0 (SD 7.9) on campus and 68.2 (SD 9.0) online, a difference of 8.8 points (95% CI 0.6 to 17.0; Welch t-test, t(16.99) = 2.27, p = 0.036). Students were not assigned to a course mode at random, so the difference may have other causes.</p></div>

<h2 id="differences">Where R and Python differ</h2>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Differences between R and SciPy in this guide">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Topic</th><th scope="col">R</th><th scope="col">Python</th></tr></thead>
<tbody>
<tr><th scope="row">Default t-test</th><td><code>t.test()</code>: Welch</td><td><code>ttest_ind()</code>: equal variances; write <code>equal_var=False</code></td></tr>
<tr><th scope="row">Missing values</th><td>left out by <code>t.test()</code></td><td><code>ttest_ind()</code> returns <code>nan</code>; remove them first</td></tr>
<tr><th scope="row">Order of the groups</th><td>alphabetical: campus − online</td><td>the order in which you pass them</td></tr>
<tr><th scope="row">Confidence interval</th><td>part of the result</td><td><code>result.confidence_interval()</code></td></tr>
<tr><th scope="row">Effect size</th><td>not in base R</td><td>not returned by <code>ttest_ind()</code></td></tr>
</tbody>
</table>
</div>
<p>The first row is the most important one. The same data give two different default results in the two languages.</p>

<h2 id="practice">Check yourself</h2>
<details class="clab-answer">
  <summary>1. You forget <code>equal_var=False</code> in Python. What changes?</summary>
  <p>You get the test with equal variances: t = 2.25 with 17 degrees of freedom, p = 0.038, and the interval 0.6 to 17.0. The change is small here because the two standard deviations are similar. With unequal spreads and unequal group sizes the result can be badly wrong.</p>
</details>
<details class="clab-answer">
  <summary>2. You exchange the two groups. What happens to the results?</summary>
  <p>The difference becomes −8.8 and the interval −17.0 to −0.6. The p-value stays 0.036. Always say which group was subtracted from which.</p>
</details>
<details class="clab-answer">
  <summary>3. A reader concludes that campus teaching raises scores by 8.8 points. What is wrong?</summary>
  <p>There are two problems. The students were not assigned at random, so other differences between the groups may explain the scores. And 8.8 is only the estimate: the interval goes from 0.6 to 17.0.</p>
</details>

<h2 id="references">References</h2>
<ul>
  <li>Welch, B. L. (1947). The generalization of “Student’s” problem when several different population variances are involved. <em>Biometrika</em>, 34(1–2), 28–35.</li>
  <li>Hedges, L. V. (1981). Distribution theory for Glass’s estimator of effect size and related estimators. <em>Journal of Educational Statistics</em>, 6(2), 107–128.</li>
  <li>R documentation: <code>?t.test</code>, <code>?stripchart</code>.</li>
  <li>SciPy documentation: <code>scipy.stats.ttest_ind</code>.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/software/import-to-description/">← Guide 1: import and description</a>
    <a class="btn" href="/software/two-categorical-variables/">Next: Guide 3, two categorical variables →</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
