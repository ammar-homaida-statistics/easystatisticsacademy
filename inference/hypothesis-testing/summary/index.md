---
layout: default
title: "Hypothesis Testing: Printable Summary"
description: "Eight common tests in a short summary to print: which test to use, formula, conditions and a checked example, with p-values, errors, power and wording for reports."
permalink: /inference/hypothesis-testing/summary/
sidebar: false
learning_resource: true
translation_pair: hypothesis-testing-summary
math: true
---
<style>
#esa-print-summary[hidden]{display:none}
.esa-ht-cards .card{min-width:0}
.esa-ht-table :is(th,td){text-align:center!important}
@media print{@page{size:A4;margin:11mm 12mm}.esa-lesson-toc,noscript{display:none!important}.hero-card{padding:6px 12px!important}main{font-size:9.5pt!important;line-height:1.35!important}.lead{font-size:10pt!important}.esa-ht-table :is(th,td){padding:2px 6px!important}main li{margin:0!important}.esa-ht-cards{display:grid!important;grid-template-columns:1fr 1fr!important;gap:8px!important}.esa-ht-cards .card{break-inside:avoid;padding:8px!important}.esa-ht-cards .esa-math-ltr{overflow:visible!important}.lesson-nav,.badge-row{display:none!important}main p,main ul,main h2,main h3{margin-top:.35em!important;margin-bottom:.35em!important}main section{padding:0!important;margin:0 0 .6em!important}}
</style>
<section class="hero hero-lesson">
  <div class="hero-card">
    <div class="badge-row"><span class="badge">Inference</span><span class="badge">Block 3</span><span class="badge">Summary</span></div>
    <h1>Hypothesis Testing: Summary</h1>
    <p><a href="/ar/inference/hypothesis-testing/summary/" lang="ar" dir="rtl">اقرأ بالعربية: ملخص اختبار الفرضيات</a></p>
    <p class="lead">Eight tests with their formulas, conditions and one checked example each. For review after the lessons, or to print.</p>
    <div class="hero-actions">
      <button type="button" class="btn" id="esa-print-summary" hidden>Print this summary</button>
      <a class="btn btn-outline" href="/inference/hypothesis-testing/">All lessons of this block</a>
    </div>
    <noscript><p class="muted-mini">To print, use the print command of your browser.</p></noscript>
  </div>
</section>

<section class="section">
  <h2>A test in five steps</h2>
<ol class="bullets">
  <li>State H₀ and H₁ about a parameter, before looking at the data. See <a href="/inference/hypothesis-testing/null-and-alternative/">the lesson</a>.</li>
  <li>Choose the significance level α and the test. Use a two-sided test unless the opposite direction is of no interest.</li>
  <li>Check the conditions, first of all independence.</li>
  <li>Calculate the test statistic and the p-value.</li>
  <li>Compare p with α. Report the estimate and its confidence interval as well.</li>
</ol>
</section>

<section class="section">
  <h2>Which test?</h2>
<p>All p-values below are two-sided, or upper-tail for χ² and F.</p>
<div class="grid grid-2 esa-ht-cards">
  <div class="card">
    <h3><a href="/inference/classical-tests/one-sample-z-test-for-mean/">One mean, σ known</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ z = \frac{\bar x-\mu_0}{\sigma/\sqrt n} \]</div>
    <p><strong>Conditions:</strong> independent observations; a normal population or a large sample. In practice σ is rarely known.</p>
    <p><strong>Example:</strong> x̄ = 492, μ₀ = 500, σ = 20, n = 100: z = −4.00, p = 0.00006.</p>
  </div>
  <div class="card">
    <h3><a href="/inference/classical-tests/one-sample-t-test-for-mean/">One mean, σ unknown</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ t = \frac{\bar x-\mu_0}{s/\sqrt n},\quad df=n-1 \]</div>
    <p><strong>Conditions:</strong> the same. Small samples need a population close to normal.</p>
    <p><strong>Example:</strong> x̄ = 18, μ₀ = 20, s = 4, n = 25: t = −2.50, df = 24, p = 0.020.</p>
  </div>
  <div class="card">
    <h3><a href="/inference/classical-tests/paired-t-test/">Mean difference, paired data</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ t = \frac{\bar d}{s_d/\sqrt n},\quad df=n-1 \]</div>
    <p><strong>Conditions:</strong> independent pairs; the differences nearly normal, or many pairs. n is the number of pairs.</p>
    <p><strong>Example:</strong> differences 5, 4, 5, 3, 4: mean 4.2, t = 11.22, df = 4, p = 0.0004.</p>
  </div>
  <div class="card">
    <h3><a href="/inference/classical-tests/two-sample-t-test-independent/">Two means, independent groups</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ t = \frac{\bar x_1-\bar x_2}{\sqrt{s_1^2/n_1+s_2^2/n_2}} \]</div>
    <p><strong>Conditions:</strong> independent groups and observations; each group nearly normal or large. This is the Welch test: it does not need equal variances, and software calculates its degrees of freedom.</p>
    <p><strong>Example:</strong> means 82 and 76, s 10 and 12, 25 per group: t = 1.92, df = 46.5, p = 0.061.</p>
  </div>
  <div class="card">
    <h3><a href="/inference/classical-tests/one-proportion-z-test/">One proportion</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ z = \frac{\hat p-p_0}{\sqrt{p_0(1-p_0)/n}} \]</div>
    <p><strong>Conditions:</strong> independent yes/no observations; n·p₀ and n·(1 − p₀) at least 10 as a rule of thumb. With small counts use the exact binomial test.</p>
    <p><strong>Example:</strong> 120 of 200, p₀ = 0.50: z = 2.83, p = 0.0047.</p>
  </div>
  <div class="card">
    <h3><a href="/inference/classical-tests/two-proportion-z-test/">Two proportions</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ z = \frac{\hat p_1-\hat p_2}{\sqrt{\hat p(1-\hat p)(1/n_1+1/n_2)}} \]</div>
    <p><strong>Conditions:</strong> independent groups; enough successes and failures in each group. p̂ is the proportion in both groups together.</p>
    <p><strong>Example:</strong> 120 of 200 and 90 of 200: z = 3.00, p = 0.0027.</p>
  </div>
  <div class="card">
    <h3><a href="/inference/classical-tests/chi-square-independence-test/">Two categorical variables</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \chi^2=\sum\frac{(O-E)^2}{E},\quad df=(r-1)(c-1) \]</div>
    <p><strong>Conditions:</strong> independent observations, each counted once; expected counts of at least 5 as a rule of thumb. For small 2 × 2 tables use Fisher’s exact test.</p>
    <p><strong>Example:</strong> rows 40, 60 and 70, 30: χ² = 18.18, df = 1, p = 0.00002.</p>
  </div>
  <div class="card">
    <h3><a href="/inference/classical-tests/one-way-anova-f-test/">Three or more means</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ F=\frac{SS_B/(k-1)}{SS_W/(N-k)} \]</div>
    <p><strong>Conditions:</strong> independent groups and observations; groups nearly normal with equal variances. With unequal variances use Welch’s ANOVA.</p>
    <p><strong>Example:</strong> {4, 5, 6}, {5, 6, 7} and {8, 9, 10}: F = 13.00, df = 2 and 6, p = 0.0066.</p>
  </div>
</div>
<p>Not sure? Use <a href="/inference/classical-tests/decision-framework-and-assumptions/">the decision framework</a>.</p>
</section>

<section class="section">
  <h2>What the p-value says</h2>
<ul class="bullets">
  <li>Correct: if H₀ and the model were true, p is the probability of a result at least as extreme as the observed one.</li>
  <li>Wrong: “p is the probability that H₀ is true.”</li>
  <li>Wrong: “p &gt; 0.05 shows that there is no effect.” The study may be too small to find it.</li>
  <li>Wrong: “A smaller p means a larger effect.” It also depends on the sample size.</li>
</ul>
<p>More in <a href="/inference/hypothesis-testing/p-value-meaning/">The p-Value</a>.</p>
</section>

<section class="section">
  <h2>Errors and power</h2>
<div class="table-wrap"><table class="esa-ht-table" style="display:table;min-width:0;white-space:normal"><caption>Decisions, errors and power</caption><thead><tr><th scope="col">Decision</th><th scope="col">H₀ is true</th><th scope="col">H₀ is false</th></tr></thead><tbody><tr><th scope="row">Reject H₀</th><td>Type I error, probability α</td><td>Correct, probability 1 − β (power)</td></tr><tr><th scope="row">Do not reject H₀</th><td>Correct, probability 1 − α</td><td>Type II error, probability β</td></tr></tbody></table></div>
<ul class="bullets">
  <li>Power grows with a larger true effect, a larger sample, less variation and a larger α.</li>
  <li>Power belongs to an assumed effect. Calculate it before the study, not from the observed effect.</li>
  <li>Many tests: the chance of a false positive grows. With 20 independent tests of true null hypotheses at α = 0.05 it is 64%.</li>
</ul>
<p>See <a href="/inference/hypothesis-testing/type1-type2-errors/">Type I and Type II Errors</a> and <a href="/inference/hypothesis-testing/power-and-effect-size/">Power and Effect Size</a>.</p>
</section>

<section class="section">
  <h2>How to report a test</h2>
<ul class="bullets">
  <li>Give the estimate, the interval, the statistic, its degrees of freedom and the exact p-value.</li>
  <li>Example: “The mean difference was 6.0 points (95% CI −0.3 to 12.3; Welch t = 1.92, df = 46.5, p = 0.061).”</li>
  <li>Write “the data do not show a clear difference”, not “there is no difference”.</li>
  <li>Say whether the effect matters in practice. A small p-value does not show this.</li>
</ul>
<p>See <a href="/inference/hypothesis-testing/practical-significance/">Practical Significance</a>.</p>
</section>

<section class="section">
  <h2>When these tests are not enough</h2>
<ul class="bullets">
  <li>Dependent observations (clusters, repeated measurements, time series): the p-value is wrong, usually too small.</li>
  <li>A biased sample: no test corrects it.</li>
  <li>Hypotheses chosen after looking at the data: the p-value no longer has its meaning.</li>
</ul>
</section>

<section class="section section-slim">
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/inference/hypothesis-testing/">← All lessons of this block</a>
    <a class="btn" href="/inference/classical-tests/">Next block: Classical Tests →</a>
  </div>
</section>

<script>
(function(){"use strict";const b=document.getElementById("esa-print-summary");if(!b)return;b.hidden=false;b.addEventListener("click",()=>window.print());})();
</script>
