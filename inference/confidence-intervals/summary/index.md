---
layout: default
title: "Confidence Intervals: Printable Summary"
description: "Six confidence intervals in a short summary to print: formula, conditions, a checked example and the lesson for each, with critical values of z and t."
permalink: /inference/confidence-intervals/summary/
sidebar: false
learning_resource: true
translation_pair: confidence-intervals-summary
math: true
---
<style>
#esa-print-summary[hidden]{display:none}
.esa-ci-cards .card{min-width:0}
.esa-cv :is(th,td){text-align:center!important}
@media print{@page{size:A4;margin:11mm 12mm}.esa-lesson-toc,noscript{display:none!important}.hero-card{padding:6px 12px!important}main{font-size:9.5pt!important;line-height:1.35!important}.lead{font-size:10pt!important}.esa-cv :is(th,td){padding:2px 6px!important}main li{margin:0!important}.esa-ci-cards{display:grid!important;grid-template-columns:1fr 1fr!important;gap:8px!important}.esa-ci-cards .card{break-inside:avoid;padding:8px!important}.esa-ci-cards .esa-math-ltr{overflow:visible!important}.lesson-nav,.badge-row{display:none!important}main p,main ul,main h2,main h3{margin-top:.35em!important;margin-bottom:.35em!important}main section{padding:0!important;margin:0 0 .6em!important}}
</style>
<section class="hero hero-lesson">
  <div class="hero-card">
    <div class="badge-row"><span class="badge">Inference</span><span class="badge">Block 2</span><span class="badge">Summary</span></div>
    <h1>Confidence Intervals: Summary</h1>
    <p><a href="/ar/inference/confidence-intervals/summary/" lang="ar" dir="rtl">اقرأ بالعربية: ملخص فترات الثقة</a></p>
    <p class="lead">Six intervals with their formulas, conditions and one checked example each. For review after the lessons, or to print.</p>
    <div class="hero-actions">
      <button type="button" class="btn" id="esa-print-summary" hidden>Print this summary</button>
      <a class="btn btn-outline" href="/inference/confidence-intervals/">All lessons of this block</a>
    </div>
    <noscript><p class="muted-mini">To print, use the print command of your browser.</p></noscript>
  </div>
</section>

<section class="section">
  <h2>The common form</h2>
<div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \hat\theta \pm c \cdot \operatorname{SE}(\hat\theta) \]</div>
<p>Estimate, plus or minus a critical value c times the standard error. The product is the margin of error. See <a href="/inference/confidence-intervals/interval-blueprint-estimate-plus-minus/">the blueprint lesson</a>.</p>
</section>

<section class="section">
  <h2>Critical values</h2>
<p>Two-sided values. Use z when σ is known and for proportions; use t when the standard deviation is estimated from the data.</p>
<div class="table-wrap"><table class="esa-cv" style="display:table;min-width:0;white-space:normal"><caption>Critical values of z and t</caption><thead><tr><th scope="col">Distribution</th><th scope="col">90%</th><th scope="col">95%</th><th scope="col">99%</th></tr></thead><tbody><tr><th scope="row">z</th><td>1.645</td><td>1.960</td><td>2.576</td></tr><tr><th scope="row">t, df = 10</th><td>1.812</td><td>2.228</td><td>3.169</td></tr><tr><th scope="row">t, df = 20</th><td>1.725</td><td>2.086</td><td>2.845</td></tr><tr><th scope="row">t, df = 30</th><td>1.697</td><td>2.042</td><td>2.750</td></tr><tr><th scope="row">t, df = 60</th><td>1.671</td><td>2.000</td><td>2.660</td></tr><tr><th scope="row">t, df = 120</th><td>1.658</td><td>1.980</td><td>2.617</td></tr></tbody></table></div>
<p>As the degrees of freedom increase, t approaches z. See <a href="/inference/confidence-intervals/critical-values-z-and-t/">Critical Values</a>.</p>
</section>

<section class="section">
  <h2>Which interval?</h2>
<div class="grid grid-2 esa-ci-cards">
  <div class="card">
    <h3><a href="/inference/confidence-intervals/ci-for-mean-sigma-known-z/">One mean, σ known</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \bar x \pm z^{*}\,\frac{\sigma}{\sqrt n} \]</div>
    <p><strong>Conditions:</strong> independent observations; a normal population, or a sample large enough for the sample mean to be nearly normal. In practice σ is rarely known.</p>
    <p><strong>Example (95%):</strong> x̄ = 50, σ = 12, n = 36: 50 ± 3.92, from 46.08 to 53.92.</p>
  </div>
  <div class="card">
    <h3><a href="/inference/confidence-intervals/ci-for-mean-sigma-unknown-t/">One mean, σ unknown</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \bar x \pm t^{*}\,\frac{s}{\sqrt n} \]</div>
    <p><strong>Conditions:</strong> the same, with n − 1 degrees of freedom. Small samples need a population close to normal.</p>
    <p><strong>Example (95%):</strong> x̄ = 80, s = 15, n = 25, t* = 2.064: 80 ± 6.19, from 73.81 to 86.19.</p>
  </div>
  <div class="card">
    <h3><a href="/inference/confidence-intervals/ci-for-paired-mean-difference/">Mean difference, paired data</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \bar d \pm t^{*}\,\frac{s_d}{\sqrt n} \]</div>
    <p><strong>Conditions:</strong> independent pairs; the differences, not the two raw variables, should be nearly normal, or n large. There are n pairs and n − 1 degrees of freedom.</p>
    <p><strong>Example (95%):</strong> d̄ = −4.5, s of the differences 8, n = 36, t* = 2.030: −4.5 ± 2.71, from −7.21 to −1.79.</p>
  </div>
  <div class="card">
    <h3><a href="/inference/confidence-intervals/ci-for-difference-of-means-independent/">Difference of two means, independent groups</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ (\bar x_1-\bar x_2) \pm t^{*}\sqrt{\frac{s_1^2}{n_1}+\frac{s_2^2}{n_2}} \]</div>
    <p><strong>Conditions:</strong> independent groups and independent observations within them. This is the Welch interval: it does not need equal variances, and software calculates its degrees of freedom.</p>
    <p><strong>Example (95%):</strong> 82 and 76, s 10 and 12, n 40 and 35, df = 66.5, t* = 1.996: 6 ± 5.13, from 0.87 to 11.13.</p>
  </div>
  <div class="card">
    <h3><a href="/inference/confidence-intervals/ci-for-proportion/">One proportion</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \hat p \pm z^{*}\sqrt{\frac{\hat p(1-\hat p)}{n}} \]</div>
    <p><strong>Conditions:</strong> independent yes/no observations; at least 10 successes and 10 failures as a rule of thumb. This is the Wald interval; the Wilson interval is more reliable.</p>
    <p><strong>Example (95%):</strong> 310 of 500: 0.620 ± 0.043, from 0.577 to 0.663. Wilson: 0.577 to 0.661.</p>
  </div>
  <div class="card">
    <h3><a href="/inference/confidence-intervals/ci-for-difference-of-proportions/">Difference of two proportions</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ (\hat p_1-\hat p_2) \pm z^{*}\sqrt{\frac{\hat p_1(1-\hat p_1)}{n_1}+\frac{\hat p_2(1-\hat p_2)}{n_2}} \]</div>
    <p><strong>Conditions:</strong> independent groups; at least 10 successes and 10 failures in each group. Newcombe’s interval is more reliable in small samples.</p>
    <p><strong>Example (95%):</strong> 240 of 600 and 180 of 600: 0.100 ± 0.054, from 0.046 to 0.154. Newcombe: 0.046 to 0.153.</p>
  </div>
</div>
</section>

<section class="section">
  <h2>What changes the width</h2>
<ul class="bullets">
  <li>Four times as many observations: about half the width.</li>
  <li>Higher confidence level: wider. From 95% to 99%, a z interval becomes 31% wider.</li>
  <li>Larger standard deviation: wider in the same proportion.</li>
  <li>For a proportion, the Wald interval is widest at p̂ = 0.5.</li>
</ul>
</section>

<section class="section">
  <h2>How to read an interval</h2>
<ul class="bullets">
  <li>Correct: the procedure gives intervals that contain the parameter in about 95% of repeated samples.</li>
  <li>Wrong: “The parameter is in this interval with probability 95%.” The parameter is fixed, and this interval either contains it or not.</li>
  <li>Wrong: “95% of the observations lie in the interval.” The interval is about a parameter, not about single values.</li>
  <li>A 95% interval for a difference that excludes 0 corresponds to p &lt; 0.05 in the matching two-sided test.</li>
</ul>
<p>More in <a href="/inference/confidence-intervals/common-mistakes-and-interpretation/">Common Mistakes</a>.</p>
</section>

<section class="section">
  <h2>When these formulas are not enough</h2>
<ul class="bullets">
  <li>Dependent observations (clusters, time series): the standard error is wrong, usually too small. See <a href="/inference/confidence-intervals/conditions-normality-clt-independence/">Conditions</a>.</li>
  <li>A biased sample: no formula corrects it, and a larger sample only makes the interval narrower around the wrong value.</li>
  <li>Few successes or failures: use the Wilson interval, for example in <a href="/inference/confidence-intervals/ci-for-proportion/">the lab for one proportion</a>.</li>
</ul>
</section>

<section class="section section-slim">
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/inference/confidence-intervals/">← All lessons of this block</a>
    <a class="btn" href="/inference/hypothesis-testing/">Next block: Hypothesis Testing →</a>
  </div>
</section>

<script>
(function(){"use strict";const b=document.getElementById("esa-print-summary");if(!b)return;b.hidden=false;b.addEventListener("click",()=>window.print());})();
</script>
