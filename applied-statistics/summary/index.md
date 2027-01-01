---
layout: default
title: "Applied Statistics: Printable Summary"
description: "Applied statistics on a short sheet to print: choosing a method, what a larger sample repairs, one example from data to decision, safe wording, common mistakes and R code."
permalink: /applied-statistics/summary/
sidebar: false
learning_resource: true
translation_pair: applied-statistics-summary
---
<style>
#esa-print-summary[hidden]{display:none}
.esa-ds-table :is(th,td){text-align:center!important}
.esa-ds-table :is(.esa-ds-f,th){white-space:nowrap}
@media print{@page{size:A4;margin:8mm 12mm}.esa-lesson-toc,noscript{display:none!important}.hero-card{padding:6px 12px!important}main{font-size:9.5pt!important;line-height:1.35!important}.lead{font-size:10pt!important}.esa-ds-table :is(th,td){padding:2px 6px!important}main li{margin:0!important}.esa-ds-cards{display:grid!important;grid-template-columns:1fr 1fr!important;gap:8px!important}.esa-ds-cards .card{break-inside:avoid;padding:8px!important}.esa-ds-cards .esa-math-ltr{overflow:visible!important}mjx-container[display]{margin:.1em 0!important}.hero-card a[lang]{display:none!important}main h1{font-size:18pt!important;margin:0!important}main h2{font-size:13pt!important}main pre,main pre code{line-height:1.25!important}main section.section{margin:0 0 .25em!important}.lesson-nav,.badge-row{display:none!important}main p,main ul,main h2,main h3{margin-top:.35em!important;margin-bottom:.35em!important}main section{padding:0!important;margin:0 0 .6em!important}main .table-wrap,main pre{break-inside:avoid}main h2{break-after:avoid}main pre,main pre code{background:#fff!important;color:#111!important}main pre{border:1px solid #999!important;padding:6px!important;margin:.3em 0!important}}
</style>
<section class="hero hero-lesson">
  <div class="hero-card">
    <div class="badge-row"><span class="badge">Applied Statistics</span> <span class="badge">Summary</span></div>
    <h1>Applied Statistics: Summary</h1>
    <p><a href="/ar/applied-statistics/summary/" lang="ar" dir="rtl">اقرأ بالعربية: ملخص الإحصاء التطبيقي</a></p>
    <p class="lead">From the question to the report: which method fits, what can go wrong, one example, and wording that says no more than the data. For review after the lessons, or to print.</p>
    <div class="hero-actions">
      <button type="button" class="btn" id="esa-print-summary" hidden>Print this summary</button>
      <a class="btn btn-outline" href="/applied-statistics/">All blocks of Applied Statistics</a>
    </div>
    <noscript><p class="muted-mini">To print, use the print command of your browser.</p></noscript>
  </div>
</section>

<section class="section">
  <h2>Before the analysis</h2>
<ol class="bullets">
  <li>What is the <a href="/applied-statistics/method-selection/research-questions/">question</a>, and which decision depends on the answer?</li>
  <li>What is the unit: a person, a class, a clinic? Rows from the same unit are not independent.</li>
  <li>How were people <a href="/applied-statistics/study-design/sampling-representativeness/">selected</a>, and how were they assigned to groups?</li>
  <li>What is the smallest difference that matters? Write it down before you see the results.</li>
  <li>How many comparisons are planned, and which one is the <a href="/applied-statistics/common-mistakes/multiple-comparisons-problem/">primary one</a>?</li>
</ol>
</section>

<section class="section">
  <h2>Choose by outcome and design</h2>
<div class="table-wrap"><table class="esa-ds-table" style="white-space:normal"><caption>First choice of method</caption><thead><tr><th scope="col">Situation</th><th scope="col">Method</th></tr></thead><tbody><tr><th scope="row" style="white-space:normal">Mean of two independent groups</th><td><a href="/inference/classical-tests/two-sample-t-test-independent/">Welch’s t-test</a></td></tr><tr><th scope="row" style="white-space:normal">Same people measured twice</th><td><a href="/inference/classical-tests/paired-t-test/">paired t-test</a></td></tr><tr><th scope="row" style="white-space:normal">Before and after, with a control group</th><td><a href="/software/before-after-control/">analysis of covariance</a></td></tr><tr><th scope="row" style="white-space:normal">Means of three or more groups</th><td><a href="/inference/classical-tests/one-way-anova-f-test/">ANOVA, or Welch’s version</a></td></tr><tr><th scope="row" style="white-space:normal">Two categorical variables</th><td><a href="/inference/classical-tests/chi-square-independence-test/">chi-square test; Fisher’s test for small counts</a></td></tr><tr><th scope="row" style="white-space:normal">Numerical outcome, several predictors</th><td><a href="/modeling/multiple-regression/why-multiple/">multiple regression</a></td></tr><tr><th scope="row" style="white-space:normal">Yes/no outcome, several predictors</th><td><a href="/modeling/extensions/logistic-regression/">logistic regression</a></td></tr><tr><th scope="row" style="white-space:normal">Groups assigned as wholes, or clusters</th><td>mixed model, or one summary per cluster</td></tr></tbody></table></div>
<p>The full path is in the <a href="/applied-statistics/method-selection/decision-framework/">decision framework</a>.</p>
</section>

<section class="section">
  <h2>Does a larger sample help?</h2>
<div class="table-wrap"><table class="esa-ds-table" style="white-space:normal"><caption>Actual coverage of a 95% interval</caption><thead><tr><th scope="col">Problem</th><th scope="col">n = 25</th><th scope="col">n = 400</th><th scope="col">Remedy</th></tr></thead><tbody><tr><th scope="row" style="white-space:normal">Skewed data</th><td>92%</td><td>95%</td><td>more data</td></tr><tr><th scope="row" style="white-space:normal">Unequal variances, pooled t</th><td>81%</td><td>82%</td><td>Welch</td></tr><tr><th scope="row" style="white-space:normal">Clusters ignored</th><td>70%</td><td>71%</td><td>model the clusters</td></tr><tr><th scope="row" style="white-space:normal">Selective sample</th><td>84%</td><td>2%</td><td>better selection</td></tr></tbody></table></div>
<p>The settings are in the lesson on <a href="/applied-statistics/assumptions/violations/">assumption violations</a>. Check normality, spread and form with the residuals, after the fit. Independence comes from the design.</p>
</section>

<section class="section">
  <h2>One example from the data to the decision</h2>
<p>Invented study: 100 students assigned at random to a new or the standard teaching method. Two missed the exam. Mean scores: 74.2 (SD 9.8, n = 50) and 69.1 (SD 10.6, n = 48). Passed: 41 of 50 and 30 of 48.</p>
<div class="table-wrap"><table class="esa-ds-table" style="white-space:normal"><caption>Results of the teaching study</caption><thead><tr><th scope="col">Quantity</th><th scope="col">Value</th><th scope="col">How to read it</th></tr></thead><tbody><tr><th scope="row" style="white-space:normal">Difference in means</th><td>5.1 points (95% CI 1.0 to 9.2)</td><td>effect in the original unit, with its precision</td></tr><tr><th scope="row" style="white-space:normal">Welch test</th><td>t(94.7) = 2.47, p = 0.015</td><td>evidence against “no difference”, not its size</td></tr><tr><th scope="row" style="white-space:normal">Cohen’s d</th><td>0.50</td><td>only to compare studies with different scales</td></tr><tr><th scope="row" style="white-space:normal">Pass rates</th><td>82% and 62.5%</td><td>always give both</td></tr><tr><th scope="row" style="white-space:normal">Difference</th><td>19.5 points (1.8 to 35.9)</td><td>absolute effect, in percentage points</td></tr><tr><th scope="row" style="white-space:normal">Risk ratio, odds ratio</th><td>1.31 and 2.73</td><td>the odds ratio is not “2.73 times as likely”</td></tr><tr><th scope="row" style="white-space:normal">Break-even effect</th><td>3 points</td><td>cost 30 per student, value 10 per point</td></tr></tbody></table></div>
<p>The best estimate lies above 3, but the interval also contains smaller gains. So the school may adopt the method for one year and check again. The decision needs costs and values that are <a href="/applied-statistics/practice/from-results-to-decisions/">not in the data</a>.</p>
</section>

<section class="section">
  <h2>What the sentence may say</h2>
<div class="table-wrap"><table class="esa-ds-table" style="white-space:normal"><caption>Wording for each design and result</caption><thead><tr><th scope="col">You have</th><th scope="col">Write</th><th scope="col">Do not write</th></tr></thead><tbody><tr><th scope="row" style="white-space:normal">Random assignment, well run</th><td>“raised the mean by …”</td><td>“helps everyone”</td></tr><tr><th scope="row" style="white-space:normal">Observational study</th><td>“is associated with”</td><td>“causes”, “reduces”</td></tr><tr><th scope="row" style="white-space:normal">p above 0.05</th><td>“the data are compatible with … to …”</td><td>“no effect”</td></tr><tr><th scope="row" style="white-space:normal">90% interval inside ±M</th><td>“too small to matter”</td><td>“exactly equal”</td></tr><tr><th scope="row" style="white-space:normal">Found while exploring</th><td>“needs confirmation in new data”</td><td>“we confirmed”</td></tr></tbody></table></div>
</section>

<section class="section">
  <h2>Common mistakes</h2>
<ul class="bullets">
  <li><a href="/applied-statistics/common-mistakes/misinterpreting-p-values/">Testing again after adding data</a>: two looks at 5% give about 8% false positives, 10 looks about 20%.</li>
  <li><a href="/applied-statistics/common-mistakes/misinterpreting-non-significant-results/">“A significant, B not, so A is better”</a>: test the difference between them.</li>
  <li><a href="/applied-statistics/common-mistakes/overinterpretation-of-results/">Before/after without a control group</a>: extreme values move back toward the mean by themselves.</li>
  <li><a href="/applied-statistics/effect-sizes/common-interpretation-mistakes/">Trusting the size of a significant effect from a small study</a>: it is usually too large.</li>
  <li><a href="/applied-statistics/reporting/transparency-and-reproducibility/">Hiding what was tried</a>: report all planned outcomes, missing people and changes of the plan.</li>
</ul>
</section>

<section class="section">
  <h2>In R</h2>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="R code">
<pre><code>m &lt;- c(74.2, 69.1); s &lt;- c(9.8, 10.6); n &lt;- c(50, 48)
d &lt;- m[1] - m[2]; v &lt;- s^2 / n
se &lt;- sqrt(sum(v))                      # 2.064372
df &lt;- sum(v)^2 / sum(v^2 / (n - 1))     # 94.65
d + c(-1, 1) * qt(0.975, df) * se       # 1.002 to 9.198
2 * pt(-d / se, df)                     # 0.0153</code></pre>
</div>
<p>With the raw data use <code>t.test(score ~ method, data = d)</code>. It is Welch’s test by default.</p>
</section>

<section class="section section-slim">
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/applied-statistics/">← All blocks of Applied Statistics</a>
    <a class="btn" href="/applied-statistics/case-study/">Case study: all steps on real data →</a>
  </div>
</section>

<script>
(function(){"use strict";const b=document.getElementById("esa-print-summary");if(!b)return;b.hidden=false;b.addEventListener("click",()=>window.print());})();
</script>
