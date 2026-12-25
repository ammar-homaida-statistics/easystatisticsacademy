---
layout: default
title: "Multiple Comparisons Problem"
description: "Why many tests produce false positives, where hidden comparisons come from, and how Bonferroni, Holm and Benjamini–Hochberg treat the same p-values."
permalink: /applied-statistics/common-mistakes/multiple-comparisons-problem/
sidebar: false
learning_resource: true
translation_pair: mistakes-multiple-comparisons
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {
  const KEY = "esa_continue_applied_common-mistakes_lesson_v0";
  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/common-mistakes/multiple-comparisons-problem/",
      label: "Multiple Comparisons Problem",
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
      <span class="badge">Multiple Testing</span>
    </div>

    <h1>Multiple Comparisons Problem</h1>
    <p><a href="/ar/applied-statistics/common-mistakes/multiple-comparisons-problem/" lang="ar" dir="rtl">اقرأ بالعربية: مشكلة المقارنات المتعددة</a></p>

    <p class="lead">One test has a 5% chance of a false alarm. Twenty tests have a much larger one.</p>
    <p class="lead">This lesson shows where the extra tests hide and compares three common corrections.</p>

    <div class="hero-actions">
      <a class="btn" href="/applied-statistics/common-mistakes/misinterpreting-p-values/">← Previous Lesson</a>
      <a class="btn btn-outline" href="/applied-statistics/common-mistakes/misinterpreting-non-significant-results/">Next: Misinterpreting Non-Significant Results →</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>How the Error Grows</h2>
<p>Suppose no effect exists and each test is run at the 5% level. For k independent tests, the chance of at least one false positive is 1 − 0.95<sup>k</sup>:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Tests</th><th scope="col">At least one false positive</th></tr></thead>
<tbody>
<tr><td>1</td><td>5%</td></tr>
<tr><td>5</td><td>23%</td></tr>
<tr><td>10</td><td>40%</td></tr>
<tr><td>20</td><td>64%</td></tr>
<tr><td>100</td><td>99.4%</td></tr>
</tbody>
</table>
</div>
<p>Real tests are often correlated, and then the chance is usually smaller. It can never be larger than k × 5%, whatever the dependence.</p>
<h2>Where Comparisons Hide</h2>
<ul class="bullets">
<li><strong>Groups:</strong> 4 groups give 6 pairs, 6 groups give 15 pairs</li>
<li><strong>Outcomes:</strong> ten questionnaires, one of them significant</li>
<li><strong>Subgroups:</strong> men, women, young, old, and so on</li>
<li><strong>Choices in the analysis:</strong> with or without outliers, different cut-offs, different covariates</li>
<li><strong>Looks:</strong> testing again after each new wave of data</li>
</ul>
<p>Tests that were run but not reported count as well. A reader who sees one significant result needs to know that it was the best of twenty.</p>
<h2>A Famous Illustration</h2>
<p>Bennett and colleagues put a dead salmon in a brain scanner and showed it photographs of people. The analysis compared a very large number of small brain volumes. Without correction for multiple comparisons, some of them appeared “active”. After standard corrections, none did.</p>
<h2>Three Corrections, Same Data</h2>
<p>Five tests give the p-values 0.001, 0.012, 0.021, 0.040 and 0.300. Each method compares the ordered p-values with its own limits:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">p</th><th scope="col">Bonferroni</th><th scope="col">Holm</th><th scope="col">BH</th></tr></thead>
<tbody>
<tr><td>0.001</td><td>0.010 ✓</td><td>0.0100 ✓</td><td>0.01 ✓</td></tr>
<tr><td>0.012</td><td>0.010 ✗</td><td>0.0125 ✓</td><td>0.02 ✓</td></tr>
<tr><td>0.021</td><td>0.010 ✗</td><td>0.0167 ✗</td><td>0.03 ✓</td></tr>
<tr><td>0.040</td><td>0.010 ✗</td><td>0.0250 ✗</td><td>0.04 ✓</td></tr>
<tr><td>0.300</td><td>0.010 ✗</td><td>0.0500 ✗</td><td>0.05 ✗</td></tr>
<tr><td>Total ✓</td><td>1</td><td>2</td><td>4</td></tr>
</tbody>
</table>
</div>
<ul class="bullets">
<li><strong>Bonferroni</strong> uses 0.05/5 for every test.</li>
<li><strong>Holm</strong> uses 0.05/5, then 0.05/4, 0.05/3 and so on, and stops at the first failure. It gives the same protection as Bonferroni and never rejects less.</li>
<li><strong>Benjamini–Hochberg (BH)</strong> finds the largest rank i with p ≤ 0.05 × i/5 and rejects that test and all smaller p-values.</li>
</ul>
<h2>They Do Not Promise the Same Thing</h2>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Method</th><th scope="col">What is kept below 5%</th></tr></thead>
<tbody>
<tr><td>Bonferroni, Holm</td><td>Chance of <em>any</em> false positive</td></tr>
<tr><td>Benjamini–Hochberg</td><td>Expected <em>share</em> of false positives among the significant results</td></tr>
</tbody>
</table>
</div>
<p>Bonferroni and Holm work under any dependence between the tests. The basic guarantee of Benjamini–Hochberg needs independent tests or certain kinds of positive dependence.</p>
<p>Use the first kind when a single false alarm is costly, for example in a confirmatory trial. Use the second for screening, where the findings will be checked again.</p>
<h2>When Is a Correction Needed?</h2>
<p>There is no rule that fits every study. A useful question is: would I announce a success if <em>any</em> of these tests were significant? If yes, they form one family and need a correction. One primary outcome, chosen in advance, needs none.</p>
<div class="example-box">
<p><strong>Better:</strong> “We tested 12 outcomes. After Holm’s correction, one remained significant. The other results are exploratory.”</p>
</div>
<p>References:</p>
<ul class="bullets">
<li>Holm, S. (1979). A simple sequentially rejective multiple test procedure. <em>Scandinavian Journal of Statistics</em>, 6(2), 65–70.</li>
<li>Benjamini, Y., &amp; Hochberg, Y. (1995). Controlling the false discovery rate: a practical and powerful approach to multiple testing. <em>Journal of the Royal Statistical Society, Series B</em>, 57(1), 289–300.</li>
<li>Bennett, C. M., Baird, A. A., Miller, M. B., &amp; Wolford, G. L. Neural correlates of interspecies perspective taking in the post-mortem Atlantic salmon: an argument for proper multiple comparisons correction. <em>Journal of Serendipitous and Unexpected Results</em>, 1(1), 1–5. (First presented as a poster in 2009.)</li>
</ul>
<p>Try your own p-values in the lab of <a href="/inference/interpretation-reporting/multiple-testing-and-false-positives/">Multiple Testing and False Positives</a>.</p>

<div class="summary-box">
<h2>Lesson Takeaways</h2>
<ul class="bullets">
<li>The chance of a false positive grows quickly with the number of tests</li>
<li>Unreported tests and flexible choices count too</li>
<li>Holm protects like Bonferroni and never rejects less</li>
<li>Benjamini–Hochberg controls an expected share, not the chance of any error</li>
<li>Say how many tests were run</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/applied-statistics/common-mistakes/misinterpreting-p-values/">← Previous: Misinterpreting P-values</a>
<a class="btn" href="/applied-statistics/common-mistakes/misinterpreting-non-significant-results/">Next: Misinterpreting Non-Significant Results →</a>
</div>

</div>

</section>
