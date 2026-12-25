---
layout: default
title: "Misinterpreting P-values"
description: "What a p-value says and what it does not: false positives among significant results, replication, the 0.05 border and repeated looks at the data."
permalink: /applied-statistics/common-mistakes/misinterpreting-p-values/
sidebar: false
learning_resource: true
translation_pair: mistakes-p-values
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {
  const KEY = "esa_continue_applied_common-mistakes_lesson_v0";
  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/common-mistakes/misinterpreting-p-values/",
      label: "Misinterpreting P-values",
      ts: Date.now()
    }));
  } catch (_) {
    // Progress is optional; denied or full storage must not interrupt lessons.
  }
})();
</script>

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Applied Statistics</span>
      <span class="badge">Block 5</span>
      <span class="badge">Mistakes</span>
      <span class="badge">P-Values</span>
    </div>

    <h1>Misinterpre<wbr>ting P-values</h1>
    <p><a href="/ar/applied-statistics/common-mistakes/misinterpreting-p-values/" lang="ar" dir="rtl">اقرأ بالعربية: سوء تفسير القيم الاحتمالية</a></p>

    <p class="lead">A p-value answers one narrow question. Most mistakes come from asking it another one.</p>
    <p class="lead">This lesson uses counts of studies to show the difference.</p>

    <div class="hero-actions">
      <a class="btn" href="/applied-statistics/common-mistakes/choosing-the-wrong-statistical-test/">← Previous Lesson</a>
      <a class="btn btn-outline" href="/applied-statistics/common-mistakes/multiple-comparisons-problem/">Next: Multiple Comparisons Problem →</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>What a P-value Is</h2>
<div class="concept-box">
<strong>Definition:</strong>
<p>The p-value is the probability of a result at least as extreme as the observed one, calculated as if the null hypothesis and all other assumptions of the model were true.</p>
</div>
<p>A small p-value means that the data fit the whole model poorly. The null hypothesis may be false, but another assumption may be false too, for example independence or random assignment. The American Statistical Association published a statement on this in 2016 (Wasserstein and Lazar).</p>
<h2>Mistake 1: “p &lt; 0.05, so the Finding Has a 95% Chance of Being True”</h2>
<p>Imagine 1,000 studies of 1,000 different ideas. The test level is 5% and the power is 80%. How many significant results are false depends on how many ideas are true:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col"></th><th scope="col">100 of 1,000 true</th><th scope="col">500 of 1,000 true</th></tr></thead>
<tbody>
<tr><td>True effects found</td><td>80</td><td>400</td></tr>
<tr><td>False positives</td><td>45</td><td>25</td></tr>
<tr><td>Significant results</td><td>125</td><td>425</td></tr>
<tr><td>False among significant</td><td>36%</td><td>6%</td></tr>
</tbody>
</table>
</div>
<p>The p-value threshold is the same in both columns. The share of false findings is not. It also depends on the power and on how plausible the ideas were before the study.</p>
<h2>Mistake 2: “p = 0.05, so a Repetition Will Probably Succeed”</h2>
<p>Suppose the first study gives p = 0.05 and the true effect is exactly the one observed. The chance that an identical new study reaches p &lt; 0.05 is then only 50%. For p = 0.005 it is 80%. In practice the chance is often lower, because published significant effects tend to be too large.</p>
<h2>Mistake 3: Treating 0.05 as a Border Between Truth and Error</h2>
<p>A result with p = 0.04 corresponds to z = 2.05, and p = 0.06 corresponds to z = 1.88. The evidence is almost the same. Calling one “an effect” and the other “no effect” exaggerates a very small difference.</p>
<div class="example-box">
<p><strong>Better:</strong> report the exact p-value with the estimate and its interval: “difference 3.1 points, 95% CI −0.1 to 6.3, p = 0.06”.</p>
</div>
<h2>Mistake 4: Checking Again and Again</h2>
<p>A team adds 10 people per group, tests, and stops as soon as p &lt; 0.05. There is no true effect. The more often they look, the more often they “find” one:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>Two-sample t-test at 5%, no true effect (1,000,000 simulated studies)</caption>
<thead><tr><th scope="col">Looks</th><th scope="col">False positive rate</th></tr></thead>
<tbody>
<tr><td>1</td><td>5%</td></tr>
<tr><td>2</td><td>8%</td></tr>
<tr><td>5</td><td>14%</td></tr>
<tr><td>10</td><td>20%</td></tr>
</tbody>
</table>
</div>
<div class="example-box">
<p><strong>Better:</strong> fix the sample size in advance, or plan the interim looks with a group sequential method that corrects for them.</p>
</div>
<h2>Mistake 5: Reading the Size of the Effect from p</h2>
<p>The p-value mixes the size of the effect with the size of the sample. A tiny effect in a huge sample can give a very small p-value. The lesson <a href="/applied-statistics/effect-sizes/common-interpretation-mistakes/">Common Interpretation Mistakes</a> has worked numbers.</p>
<h2>Questions a P-value Cannot Answer</h2>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Question</th><th scope="col">What helps</th></tr></thead>
<tbody>
<tr><td>How large is the effect?</td><td>Estimate and confidence interval</td></tr>
<tr><td>Does it matter?</td><td>Smallest important difference</td></tr>
<tr><td>Is the hypothesis probably true?</td><td>Prior evidence, Bayesian analysis</td></tr>
<tr><td>Was the study done well?</td><td>Design, protocol, data quality</td></tr>
</tbody>
</table>
</div>
<p>References:</p>
<ul class="bullets">
<li>Wasserstein, R. L., &amp; Lazar, N. A. (2016). The ASA’s statement on p-values: context, process, and purpose. <em>The American Statistician</em>, 70(2), 129–133.</li>
<li>Greenland, S., Senn, S. J., Rothman, K. J., Carlin, J. B., Poole, C., Goodman, S. N., &amp; Altman, D. G. (2016). Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations. <em>European Journal of Epidemiology</em>, 31(4), 337–350.</li>
</ul>
<p>See also <a href="/inference/hypothesis-testing/p-value-meaning/">P-Value Meaning</a>.</p>

<div class="summary-box">
<h2>Lesson Takeaways</h2>
<ul class="bullets">
<li>A p-value is calculated as if the null hypothesis were true; it is not the probability that it is true</li>
<li>The share of false findings also depends on power and on prior plausibility</li>
<li>A result with p = 0.05 is repeated successfully only about half of the time, even if the estimate is exactly right</li>
<li>0.04 and 0.06 are nearly the same evidence</li>
<li>Unplanned repeated looks raise the false positive rate</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/applied-statistics/common-mistakes/choosing-the-wrong-statistical-test/">← Previous: Choosing the Wrong Statistical Test</a>
<a class="btn" href="/applied-statistics/common-mistakes/multiple-comparisons-problem/">Next: Multiple Comparisons Problem →</a>
</div>

</div>

</section>
