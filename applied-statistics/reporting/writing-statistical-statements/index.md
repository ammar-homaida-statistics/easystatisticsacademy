---
layout: default
title: "Writing Statistical Statements"
description: "How to write a result so that a reader can check it: groups, numbers, estimate with units, interval, test and p-value, with sensible rounding and careful words."
permalink: /applied-statistics/reporting/writing-statistical-statements/
sidebar: false
learning_resource: true
translation_pair: writing-statistical-statements
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {
  const KEY = "esa_continue_applied_reporting_lesson_v0";
  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/reporting/writing-statistical-statements/",
      label: "Writing Statistical Statements",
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
      <span class="badge">Block 6</span>
      <span class="badge">Reporting</span>
      <span class="badge">Writing</span>
    </div>

    <h1>Writing Statistical Statements</h1>
    <p><a href="/ar/applied-statistics/reporting/writing-statistical-statements/" lang="ar" dir="rtl">اقرأ بالعربية: كتابة العبارات الإحصائية</a></p>

    <p class="lead">A statistical statement should let the reader see what was compared, how large the difference is and how uncertain it is.</p>
    <p class="lead">This lesson builds one sentence step by step and lists the wording problems to avoid.</p>

    <div class="hero-actions">
      <a class="btn" href="/applied-statistics/reporting/">← Back to Reporting Results</a>
      <a class="btn btn-outline" href="/applied-statistics/reporting/presenting-results-in-tables/">Next: Presenting Results in Tables →</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>The Study Used in This Block</h2>
<p>The examples in this block use one invented study. One hundred students were assigned at random to a new teaching method or to the standard one, 50 to each. Two students in the standard group missed the exam, so 50 and 48 scores were analyzed.</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Group</th><th scope="col">n</th><th scope="col">Mean score</th><th scope="col">SD</th></tr></thead>
<tbody>
<tr><td>New method</td><td>50</td><td>74.2</td><td>9.8</td></tr>
<tr><td>Standard</td><td>48</td><td>69.1</td><td>10.6</td></tr>
</tbody>
</table>
</div>
<h2>From a Weak Statement to a Complete One</h2>
<div class="example-box">
<p><strong>Weak:</strong> “The new method was significantly better (p &lt; 0.05).”</p>
</div>
<p>The reader cannot see how much better, on which scale, for how many students or how certain the result is.</p>
<div class="example-box">
<p><strong>Better:</strong> “The mean exam score was 74.2 (SD 9.8, n = 50) with the new method and 69.1 (SD 10.6, n = 48) with the standard method. The difference was 5.1 points (95% CI 1.0 to 9.2; Welch t-test, t = 2.47, df = 94.7, p = 0.015).”</p>
</div>
<h2>What a Complete Statement Contains</h2>
<ul class="bullets">
<li>What was measured, and its unit</li>
<li>The groups and the number of people analyzed in each</li>
<li>A summary of each group</li>
<li>The estimated effect, with its direction and unit</li>
<li>A confidence interval for that effect</li>
<li>The name of the test, the test statistic, the degrees of freedom and the p-value, if a test was planned</li>
</ul>
<p>Put the estimate and its interval first. The p-value adds information to them. It does not replace them.</p>
<h2>How to Round</h2>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Quantity</th><th scope="col">Common practice</th><th scope="col">Example</th></tr></thead>
<tbody>
<tr><td>Mean and SD</td><td>One decimal more than the data</td><td>74.2, not 74.1837</td></tr>
<tr><td>Percentage</td><td>Whole number in small samples</td><td>82%, with 41/50</td></tr>
<tr><td>p-value</td><td>Two or three decimals, exact</td><td>p = 0.015</td></tr>
<tr><td>Very small p-value</td><td>An upper limit</td><td>p &lt; 0.001</td></tr>
</tbody>
</table>
</div>
<p>Never write p = 0.000. Software prints it when the value is below 0.0005, but the p-value is not zero. Write p &lt; 0.001.</p>
<p>Give the exact p-value also when it is above 0.05. “NS” or “p &gt; 0.05” hides the difference between 0.06 and 0.90.</p>
<p>Round only at the end. Calculations with rounded values can change the last digit.</p>
<h2>SD or SE? Say Which</h2>
<p>“74.2 ± 9.8” is unclear, because ± can show a standard deviation, a standard error or the half-width of an interval. In this group the standard deviation is 9.8 and the standard error is 9.8/√50 = 1.4.</p>
<p>Write “mean 74.2 (SD 9.8)”. The SD describes how much students differ. The SE describes how precisely the mean is estimated.</p>
<h2>Words That Need Care</h2>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Avoid</th><th scope="col">Why</th><th scope="col">Write instead</th></tr></thead>
<tbody>
<tr><td>“proves that”</td><td>Data support a claim; they do not prove it</td><td>“the data support”</td></tr>
<tr><td>“no difference (p = 0.21)”</td><td>Not significant is not equal</td><td>“the study could not show a difference”, with the interval</td></tr>
<tr><td>“highly significant”</td><td>A small p-value is not a large effect</td><td>The estimate and its interval</td></tr>
<tr><td>“reduces” in an observational study</td><td>Other causes are possible</td><td>“was associated with lower”</td></tr>
<tr><td>“significant” alone</td><td>It can be read as “important”</td><td>“statistically significant”</td></tr>
</tbody>
</table>
</div>
<p>Here the students were assigned at random, so the sentence “the new method raised the mean score” is a fair description of the estimate. In an observational study it would not be.</p>
<h2>Describe the Method in One or Two Sentences</h2>
<div class="example-box">
<p>“Mean scores were compared with a two-sided Welch t-test at the 5% level. The comparison was planned before the data were collected. Analyses were carried out in R, version 4.x.”</p>
</div>
<p>Give the exact software version that you used. If the data were paired, transformed or adjusted for other variables, say so here.</p>
<p>The SAMPL guidelines list what to report for common methods, from means to regression models.</p>
<p>Reference:</p>
<ul class="bullets">
<li>Lang, T. A., &amp; Altman, D. G. (2015). Basic statistical reporting for articles published in biomedical journals: the “Statistical Analyses and Methods in the Published Literature” or the SAMPL Guidelines. <em>International Journal of Nursing Studies</em>, 52(1), 5–9.</li>
</ul>
<p>See also <a href="/inference/interpretation-reporting/reporting-results-clear-language/">Reporting Results in Clear Language</a>.</p>

<div class="summary-box">
<h2>Lesson Takeaways</h2>
<ul class="bullets">
<li>Report the estimate with its unit, direction and interval</li>
<li>Give the number analyzed in each group</li>
<li>Write exact p-values, and p &lt; 0.001 for very small ones</li>
<li>Say whether a value after ± is an SD, an SE or an interval</li>
<li>Match causal words to the study design</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/applied-statistics/reporting/">← Block 6: Reporting Results</a>
<a class="btn" href="/applied-statistics/reporting/presenting-results-in-tables/">Next: Presenting Results in Tables →</a>
</div>

</div>

</section>
