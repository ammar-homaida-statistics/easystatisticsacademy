---
layout: default
title: "Guide 3: Two Categorical Variables in R and Python"
description: "Analyze a 2 × 2 table in R and Python: percentages, risk difference and risk ratio with intervals, chi-square and Fisher tests, and a report sentence."
permalink: /software/two-categorical-variables/
sidebar: false
learning_resource: true
translation_pair: software-two-categorical-variables
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">Software</span>
      <span class="badge">Guide 3</span>
      <span class="badge">R and Python</span>
    </div>
    <h1>Two Categorical Variables in R and Python</h1>
    <p><a href="/ar/software/two-categorical-variables/" lang="ar" dir="rtl">اقرأ بالعربية: متغيران فئويان في R وPython</a></p>
    <p class="lead">Start from one row per student and finish with one sentence for a report. Both languages follow the same five steps and give the same numbers.</p>
    <p class="muted-mini">The data are invented: 124 students, their program (mentoring or regular) and whether they passed the course.</p>
    <noscript><p class="muted-mini">Without JavaScript the R and Python versions appear one below the other.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/software/">Software overview</a>
      <a class="btn btn-outline" href="/software/compare-two-groups/">Guide 2: comparing two groups</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="On this page"><details><summary>On this page</summary><ol>
  <li><a href="#start">Before you start</a></li>
  <li><a href="#load">Step 1: Load and count</a></li>
  <li><a href="#table">Step 2: Table and percentages</a></li>
  <li><a href="#difference">Step 3: Difference and ratio with intervals</a></li>
  <li><a href="#test">Step 4: Test</a></li>
  <li><a href="#report">Step 5: Report</a></li>
  <li><a href="#differences">Where the software can surprise you</a></li>
  <li><a href="#practice">Check yourself</a></li>
  <li><a href="#references">References</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="start">Before you start</h2>
<p>The question: does the pass rate differ between students with mentoring and students in the regular program? Both variables are categories, so means and t-tests do not apply. We compare two percentages.</p>
<p>Each student appears once and belongs to one group. If the same people were measured before and after, use <a href="/inference/classical-tests/mcnemar-test/">McNemar’s test</a> instead.</p>
<p>You need R 4.0 or later, or Python 3 with pandas and SciPy 1.11 or later. The output below comes from R 4.3.3, pandas 3.0.5 and SciPy 1.18.1.</p>
<ul>
  <li><a href="/software/two-categorical-variables/mentoring.csv" download>Data: mentoring.csv</a></li>
  <li><a href="/software/two-categorical-variables/two-categorical-variables.R" download>R script: two-categorical-variables.R</a></li>
  <li><a href="/software/two-categorical-variables/two-categorical-variables.py" download>Python script: two-categorical-variables.py</a></li>
</ul>

<h2 id="load">Step 1: Load and count</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>url &lt;- "https://easystatisticsacademy.com/software/two-categorical-variables/mentoring.csv"
d &lt;- read.csv(url, na.strings = "")
table(d$program, d$passed, useNA = "ifany")
d &lt;- d[!is.na(d$passed), ]</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>
            no yes &lt;NA&gt;
  mentoring  9  41    1
  regular   26  44    3</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import pandas as pd
from scipy import stats

url = "https://easystatisticsacademy.com/software/two-categorical-variables/mentoring.csv"
d = pd.read_csv(url)
print(pd.crosstab(d["program"], d["passed"].fillna("missing")))
d = d.dropna(subset=["passed"])</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>passed     missing  no  yes
program
mentoring        1   9   41
regular          3  26   44</code></pre>
  </div>
</div>
<p>Four students have no result: one with mentoring and three in the regular program. That leaves 50 and 70 students. Count missing values first, because both languages leave them out of a table without a message. In R you see them with <code>useNA</code>, in pandas with <code>fillna</code>.</p>

<h2 id="table">Step 2: Table and percentages</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>d$passed &lt;- factor(d$passed, levels = c("yes", "no"))
tab &lt;- table(d$program, d$passed)
tab
round(100 * prop.table(tab, margin = 1), 1)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>
            yes no
  mentoring  41  9
  regular    44 26

             yes   no
  mentoring 82.0 18.0
  regular   62.9 37.1</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>tab = pd.crosstab(d["program"], d["passed"])[["yes", "no"]]
print(tab)
print((100 * tab.div(tab.sum(axis=1), axis=0)).round(1))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>passed     yes  no
program
mentoring   41   9
regular     44  26
passed      yes    no
program
mentoring  82.0  18.0
regular    62.9  37.1</code></pre>
  </div>
</div>
<svg viewBox="0 0 340 170" role="img" aria-labelledby="tc-t tc-d" direction="ltr" style="display:block;width:100%;max-width:480px;height:auto;margin:1rem auto" font-size="13" fill="#102a43"><title id="tc-t">Percentage who passed, by program</title><desc id="tc-d">Horizontal bar chart starting at zero. Mentoring: 41 of 50 passed, 82.0%. Regular: 44 of 70 passed, 62.9%.</desc><line x1="20" x2="20" y1="10" y2="140" stroke="#dce7ec"/><text x="20" y="158" text-anchor="middle">0%</text><line x1="95" x2="95" y1="10" y2="140" stroke="#dce7ec"/><text x="95" y="158" text-anchor="middle">25%</text><line x1="170" x2="170" y1="10" y2="140" stroke="#dce7ec"/><text x="170" y="158" text-anchor="middle">50%</text><line x1="245" x2="245" y1="10" y2="140" stroke="#dce7ec"/><text x="245" y="158" text-anchor="middle">75%</text><line x1="320" x2="320" y1="10" y2="140" stroke="#dce7ec"/><text x="320" y="158" text-anchor="middle">100%</text><text x="20" y="26">mentoring: 41 / 50</text><rect x="20" y="32" width="246.0" height="26" fill="#0f766e"/><text x="260.0" y="50" fill="#fff" text-anchor="end">82.0%</text><text x="20" y="88">regular: 44 / 70</text><rect x="20" y="94" width="188.6" height="26" fill="#9a3412"/><text x="202.6" y="112" fill="#fff" text-anchor="end">62.9%</text></svg>
<p>The groups differ in size, so compare percentages and not counts. The percentages must add up to 100 <strong>within each program</strong>, because the program is the group we compare. Here 82.0% passed with mentoring and 62.9% in the regular program.</p>
<p>Percentages within the columns answer another question: which share of the students who passed had mentoring? That is 41 of 85, or 48.2%, and it depends on how many students joined each program.</p>

<h2 id="difference">Step 3: Difference and ratio with intervals</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>x &lt;- unname(tab[, "yes"])
n &lt;- unname(rowSums(tab))
p &lt;- x / n
w1 &lt;- prop.test(x[1], n[1], correct = FALSE)$conf.int   # Wilson interval, mentoring
w2 &lt;- prop.test(x[2], n[2], correct = FALSE)$conf.int   # Wilson interval, regular
rd &lt;- p[1] - p[2]
rd_ci &lt;- rd + c(-sqrt((p[1] - w1[1])^2 + (w2[2] - p[2])^2),
                sqrt((w1[2] - p[1])^2 + (p[2] - w2[1])^2))
round(100 * c(difference = rd, low = rd_ci[1], high = rd_ci[2]), 1)

rr &lt;- p[1] / p[2]
se &lt;- sqrt(sum(1 / x - 1 / n))
rr_ci &lt;- exp(log(rr) + c(-1, 1) * qnorm(0.975) * se)
round(c(ratio = rr, low = rr_ci[1], high = rr_ci[2]), 2)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>difference        low       high
      19.1        2.7       33.5
ratio   low  high
 1.30  1.04  1.63</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>x1, x2 = (int(v) for v in tab["yes"])
n1, n2 = (int(v) for v in tab.sum(axis=1))
p1, p2 = x1 / n1, x2 / n2
w1 = stats.binomtest(x1, n1).proportion_ci(method="wilson")
w2 = stats.binomtest(x2, n2).proportion_ci(method="wilson")
rd = p1 - p2
low = rd - ((p1 - w1.low) ** 2 + (w2.high - p2) ** 2) ** 0.5
high = rd + ((w1.high - p1) ** 2 + (p2 - w2.low) ** 2) ** 0.5
print(f"difference {100 * rd:.1f}, 95% CI {100 * low:.1f} to {100 * high:.1f}")

rr = stats.contingency.relative_risk(x1, n1, x2, n2)
ci = rr.confidence_interval()
print(f"ratio {rr.relative_risk:.2f}, 95% CI {ci.low:.2f} to {ci.high:.2f}")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>difference 19.1, 95% CI 2.7 to 33.5
ratio 1.30, 95% CI 1.04 to 1.63</code></pre>
  </div>
</div>
<p>The difference is 19.1 percentage points, with a 95% interval from 2.7 to 33.5. It is built from the two Wilson intervals (Newcombe, 1998). The simple interval in <code>prop.test()</code> without correction is 3.6 to 34.7. The <a href="/inference/confidence-intervals/ci-for-difference-of-proportions/">lesson on two proportions</a> compares the two methods.</p>
<p>The ratio is 1.30: the pass rate with mentoring is 1.30 times the rate without it. Its interval, 1.04 to 1.63, is calculated on the logarithmic scale (Katz et al., 1978). Report the two percentages with either number. A ratio alone hides whether we compare 82% with 63% or 8.2% with 6.3%.</p>

<h2 id="test">Step 4: Test</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>test &lt;- chisq.test(tab, correct = FALSE)
test$expected
test
fisher.test(tab)$p.value</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>
                 yes       no
  mentoring 35.41667 14.58333
  regular   49.58333 20.41667

	Pearson's Chi-squared test

data:  tab
X-squared = 5.1734, df = 1, p-value = 0.02294

[1] 0.02612561</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>test = stats.chi2_contingency(tab, correction=False)
print(test.expected_freq.round(2))
print(f"chi-square = {test.statistic:.4f}, df = {test.dof}, p = {test.pvalue:.5f}")
print(f"Fisher p = {stats.fisher_exact(tab).pvalue:.5f}")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>[[35.42 14.58]
 [49.58 20.42]]
chi-square = 5.1734, df = 1, p = 0.02294
Fisher p = 0.02613</code></pre>
  </div>
</div>
<p>The expected counts are the counts we would expect, given the row and column totals, if the program and the result were independent. The smallest is 14.58. A common rule asks for at least 5 in every cell, so the <a href="/inference/classical-tests/chi-square-independence-test/">chi-square test</a> is suitable. With small expected counts use <a href="/inference/classical-tests/fisher-exact-vs-chi-square/">Fisher’s exact test</a>. Here both lead to the same conclusion: p = 0.023 and p = 0.026.</p>
<p>The p-value says that equal pass rates fit the data poorly. It does not measure how strong the association is. For that, read the interval from Step 3.</p>

<h2 id="report">Step 5: Report</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>sprintf("difference %.1f points, 95%% CI %.1f to %.1f, chi-square(%d) = %.2f, p = %.3f",
        100 * rd, 100 * rd_ci[1], 100 * rd_ci[2],
        as.integer(test$parameter), test$statistic, test$p.value)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>[1] "difference 19.1 points, 95% CI 2.7 to 33.5, chi-square(1) = 5.17, p = 0.023"</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>print(f"difference {100 * rd:.1f} points, 95% CI {100 * low:.1f} to {100 * high:.1f}, "
      f"chi-square({test.dof}) = {test.statistic:.2f}, p = {test.pvalue:.3f}")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>difference 19.1 points, 95% CI 2.7 to 33.5, chi-square(1) = 5.17, p = 0.023</code></pre>
  </div>
</div>
<div class="concept-box"><strong>A paragraph for a report:</strong><p>Results were available for 50 students with mentoring and 70 in the regular program (4 results were missing). The pass rates were 82.0% (41 of 50) and 62.9% (44 of 70), a difference of 19.1 percentage points (95% CI 2.7 to 33.5; chi-square test, χ²(1) = 5.17, p = 0.023). Students chose the program themselves, so the difference may have other causes.</p></div>

<h2 id="differences">Where the software can surprise you</h2>
<div style="max-width:100%;overflow-x:auto">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>Defaults and definitions that change the result</caption>
<thead><tr><th scope="col">Topic</th><th scope="col">R</th><th scope="col">Python</th></tr></thead>
<tbody>
<tr><th scope="row">Yates correction in a 2 × 2 table</th><td>on by default in <code>chisq.test()</code></td><td>on by default in <code>chi2_contingency()</code></td></tr>
<tr><th scope="row">How to switch it off</th><td><code>correct = FALSE</code></td><td><code>correction=False</code></td></tr>
<tr><th scope="row">Missing values in a table</th><td>left out; <code>useNA = "ifany"</code> shows them</td><td>left out by <code>crosstab()</code></td></tr>
<tr><th scope="row">Odds ratio from the Fisher test</th><td>2.67, conditional estimate</td><td>2.69, from the table</td></tr>
<tr><th scope="row">Risk ratio</th><td>not in base R</td><td><code>relative_risk()</code></td></tr>
</tbody>
</table>
</div>
<p>The first row matters most. With the default setting both languages report χ² = 4.29 and p = 0.038 instead of 5.17 and 0.023. The correction makes the test more cautious. Choose one version before you see the result, and name it in the report.</p>

<h2 id="practice">Check yourself</h2>
<details class="clab-answer">
  <summary>1. A report says: “Mentoring makes passing 2.69 times as likely.” What is wrong?</summary>
  <p>The number 2.69 is the odds ratio, (41/9) / (44/26). The pass rate is 1.30 times as high. Passing is common here, so the two ratios are far apart. The words “mentoring makes” are a second problem, because the students were not assigned at random.</p>
</details>
<details class="clab-answer">
  <summary>2. You analyze failing instead of passing. Which results change?</summary>
  <p>The rates are now 18.0% and 37.1%. The difference is −19.1 points, the same size with the other sign, and the test does not change. The ratio does: 18.0/37.1 = 0.48. So “1.30 times the pass rate” and “about half the failure rate” describe the same table. This is one more reason to give both percentages.</p>
</details>
<details class="clab-answer">
  <summary>3. Could the four missing results change the conclusion?</summary>
  <p>Yes. Suppose the missing student with mentoring failed and the three others passed. Then the rates are 41/51 = 80.4% and 47/73 = 64.4%, the difference is 16.0 points, and the test gives p = 0.053. This is the most unfavorable case, not the most likely one. It shows that a few missing values can matter.</p>
</details>

<h2 id="references">References</h2>
<ul>
  <li>Newcombe, R. G. (1998). Interval estimation for the difference between independent proportions: comparison of eleven methods. <em>Statistics in Medicine</em>, 17(8), 873–890.</li>
  <li>Katz, D., Baptista, J., Azen, S. P., &amp; Pike, M. C. (1978). Obtaining confidence intervals for the risk ratio in cohort studies. <em>Biometrics</em>, 34(3), 469–474.</li>
  <li>R documentation: <code>?chisq.test</code>, <code>?prop.test</code>, <code>?fisher.test</code>.</li>
  <li>SciPy documentation: <code>chi2_contingency</code>, <code>fisher_exact</code>, <code>relative_risk</code>.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/software/compare-two-groups/">← Guide 2: comparing two groups</a>
    <a class="btn" href="/software/simple-linear-regression/">Next: Guide 4, simple linear regression →</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
