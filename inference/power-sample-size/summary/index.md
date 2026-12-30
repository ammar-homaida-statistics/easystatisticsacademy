---
layout: default
title: "Power and Sample Size: Printable Summary"
description: "Six sample-size formulas in a short summary to print: precision and power for means and proportions, each with a checked example, and the adjustments people forget."
permalink: /inference/power-sample-size/summary/
sidebar: false
learning_resource: true
translation_pair: power-summary
math: true
---
<style>
#esa-print-summary[hidden]{display:none}
.esa-pw-cards .card{min-width:0}
.esa-pw-table :is(th,td){text-align:center!important}
@media print{@page{size:A4;margin:11mm 12mm}.esa-lesson-toc,noscript{display:none!important}.hero-card{padding:6px 12px!important}main{font-size:9.5pt!important;line-height:1.35!important}.lead{font-size:10pt!important}.esa-pw-table :is(th,td){padding:2px 6px!important}main li{margin:0!important}.esa-pw-cards{display:grid!important;grid-template-columns:1fr 1fr!important;gap:8px!important}.esa-pw-cards .card{break-inside:avoid;padding:8px!important}.esa-pw-cards .esa-math-ltr{overflow:visible!important}.lesson-nav,.badge-row{display:none!important}main p,main ul,main h2,main h3{margin-top:.35em!important;margin-bottom:.35em!important}main section{padding:0!important;margin:0 0 .6em!important}main .table-wrap,main pre{break-inside:avoid}main h2{break-after:avoid}main pre,main pre code{background:#fff!important;color:#111!important}main pre{border:1px solid #999!important;padding:6px!important;margin:.3em 0!important}}
</style>
<section class="hero hero-lesson">
  <div class="hero-card">
    <div class="badge-row"><span class="badge">Inference</span><span class="badge">Block 5</span><span class="badge">Summary</span></div>
    <h1>Power and Sample Size: Summary</h1>
    <p><a href="/ar/inference/power-sample-size/summary/" lang="ar" dir="rtl">اقرأ بالعربية: ملخص القوة وحجم العيّنة</a></p>
    <p class="lead">Six planning formulas with one checked example each, and what to add for dropout and clusters. For review after the lessons, or to print.</p>
    <div class="hero-actions">
      <button type="button" class="btn" id="esa-print-summary" hidden>Print this summary</button>
      <a class="btn btn-outline" href="/inference/power-sample-size/">All lessons of this block</a>
    </div>
    <noscript><p class="muted-mini">To print, use the print command of your browser.</p></noscript>
  </div>
</section>

<section class="section">
  <h2>Before you calculate</h2>
<ol class="bullets">
  <li>Decide the goal: a precise estimate, or a test that can detect an effect. See <a href="/inference/power-sample-size/precision-vs-detectability/">Precision vs Detectability</a>.</li>
  <li>Name the smallest effect that matters in practice. Do not use the effect that you hope for.</li>
  <li>Choose α (often 0.05, two-sided) and the power (often 0.80 or 0.90).</li>
  <li>Find a value for the standard deviation or the proportion: earlier studies, or a pilot study with its uncertainty.</li>
  <li>Calculate, round up, and then add for dropout and clusters.</li>
</ol>
</section>

<section class="section">
  <h2>Six formulas</h2>
<p>n is the number of observations, or the number <strong>in each group</strong> when there are two groups of equal size. For 95% confidence or a two-sided α = 0.05, z<sub>α/2</sub> = 1.960. For power 0.80, z<sub>β</sub> = 0.842; for 0.90, z<sub>β</sub> = 1.282.</p>
<div class="grid grid-2 esa-pw-cards">
  <div class="card">
    <h3><a href="/inference/power-sample-size/sample-size-for-mean/">Estimate a mean</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ n=\left(\frac{z_{\alpha/2}\,\sigma}{E}\right)^2 \]</div>
    <p><strong>Use:</strong> σ is a planning value, and E is the margin of error.</p>
    <p><strong>Example:</strong> σ = 20, E = 4: 96.04, so n = 97.</p>
  </div>
  <div class="card">
    <h3><a href="/inference/power-sample-size/sample-size-for-proportion/">Estimate a proportion</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ n=\frac{z_{\alpha/2}^2\,p(1-p)}{E^2} \]</div>
    <p><strong>Use:</strong> p = 0.5 gives the largest n when nothing is known.</p>
    <p><strong>Example:</strong> E = 0.03, p = 0.5: 1067.1, so n = 1068.</p>
  </div>
  <div class="card">
    <h3><a href="/inference/power-sample-size/what-is-statistical-power/">Test one mean</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ n=\left(\frac{z_{\alpha/2}+z_\beta}{d}\right)^2 \]</div>
    <p><strong>Use:</strong> d = (μ − μ₀)/σ is the standardized effect.</p>
    <p><strong>Example:</strong> d = 0.3, power 0.80: 87.2, so n = 88. The t test needs 90.</p>
  </div>
  <div class="card">
    <h3><a href="/inference/classical-tests/paired-t-test/">Test a mean difference, pairs</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ n=\left(\frac{(z_{\alpha/2}+z_\beta)\,\sigma_D}{\Delta}\right)^2 \]</div>
    <p><strong>Use:</strong> σ<sub>D</sub> is the standard deviation of the differences, and n counts pairs.</p>
    <p><strong>Example:</strong> Δ = 4, σ<sub>D</sub> = 7.75, power 0.80: 29.5, so n = 30. The t test needs 32 pairs.</p>
  </div>
  <div class="card">
    <h3><a href="/inference/power-sample-size/effect-size-and-practical-importance/">Compare two means</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ n=2\left(\frac{z_{\alpha/2}+z_\beta}{d}\right)^2 \]</div>
    <p><strong>Use:</strong> d = (μ₁ − μ₂)/σ, with equal variances and equal groups.</p>
    <p><strong>Example:</strong> d = 0.5, power 0.80: 62.8, so n = 63 per group. The t test needs 64.</p>
  </div>
  <div class="card">
    <h3><a href="/inference/power-sample-size/sample-size-for-proportion/">Compare two proportions</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ n=\frac{\left(z_{\alpha/2}A+z_\beta B\right)^2}{(p_1-p_2)^2} \]</div>
    <p><strong>Use:</strong> A² = 2p̄(1 − p̄) with p̄ = (p₁ + p₂)/2, and B² = p₁(1 − p₁) + p₂(1 − p₂).</p>
    <p><strong>Example:</strong> 50% and 60%, power 0.80: 387.3, so n = 388 per group.</p>
  </div>
</div>
<p>The formulas with z are approximations. With an estimated standard deviation the t test needs a little more, and software gives the exact number.</p>
</section>

<section class="section">
  <h2>Per group for a two-sample t test</h2>
<p>Two-sided α = 0.05, equal groups:</p>
<div class="table-wrap"><table class="esa-pw-table" style="display:table;min-width:0;white-space:normal"><caption>Sample size per group by effect size and power</caption><thead><tr><th scope="col">Effect d</th><th scope="col">Power 0.80</th><th scope="col">Power 0.90</th></tr></thead><tbody><tr><th scope="row">0.2</th><td>394</td><td>527</td></tr><tr><th scope="row">0.5</th><td>64</td><td>86</td></tr><tr><th scope="row">0.8</th><td>26</td><td>34</td></tr></tbody></table></div>
<p>Half the effect needs about four times the sample. With 50 per group, power 0.80 is reached for d = 0.57, not for smaller effects.</p>
</section>

<section class="section">
  <h2>What the formulas leave out</h2>
<ul class="bullets">
  <li><strong>Dropout:</strong> divide by the share that stays. With 64 needed and 15% dropout: 64/0.85 = 75.3, so recruit 76 per group.</li>
  <li><strong>Clusters:</strong> multiply by 1 + (m − 1) × ICC. With 20 people per cluster and ICC = 0.05 the factor is 1.95, and 64 becomes 125 per group.</li>
  <li><strong>Several tests:</strong> a smaller α for each test needs a larger sample.</li>
  <li><strong>Unequal groups:</strong> for the same total size, equal groups give the most power when the variances are equal.</li>
  <li><strong>Bias:</strong> no sample size repairs a biased sample or poor measurement.</li>
</ul>
</section>

<section class="section">
  <h2>What low power does</h2>
<p>If only significant results are reported, their estimates are too large on average:</p>
<div class="table-wrap"><table class="esa-pw-table" style="display:table;min-width:0;white-space:normal"><caption>Power and the average significant estimate</caption><thead><tr><th scope="col">Power</th><th scope="col">Average significant estimate</th></tr></thead><tbody><tr><th scope="row">0.20</th><td>2.3 times the true effect</td></tr><tr><th scope="row">0.50</th><td>1.4 times</td></tr><tr><th scope="row">0.80</th><td>1.1 times</td></tr></tbody></table></div>
<p>The values hold for an estimate with a normal distribution and a known standard error. See <a href="/inference/power-sample-size/underpowered-studies/">Underpowered Studies</a>.</p>
</section>

<section class="section">
  <h2>In R</h2>
<p>R gives 63.77 and 387.34 per group. Round up:</p>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="R code">
<pre><code>power.t.test(delta = 0.5, sd = 1, power = 0.80)
power.prop.test(p1 = 0.50, p2 = 0.60, power = 0.80)</code></pre>
</div>
<p>See <a href="/inference/power-sample-size/software-and-power-analysis/">Software and Power Analysis</a>.</p>
</section>

<section class="section">
  <h2>How to report the plan</h2>
<ul class="bullets">
  <li>Give the effect, its source, the standard deviation, α, the power, the test and the additions.</li>
  <li>Example: “With 64 students per group, a two-sided t test at α = 0.05 has power 0.80 for a difference of 5 points (SD 10). We recruit 76 per group to allow for 15% dropout.”</li>
  <li>Do not calculate power from the observed effect after the study. Report the confidence interval.</li>
</ul>
</section>

<section class="section section-slim">
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/inference/power-sample-size/">← All lessons of this block</a>
    <a class="btn" href="/inference/interpretation-reporting/">Next block: Interpretation &amp; Reporting →</a>
  </div>
</section>

<script>
(function(){"use strict";const b=document.getElementById("esa-print-summary");if(!b)return;b.hidden=false;b.addEventListener("click",()=>window.print());})();
</script>
