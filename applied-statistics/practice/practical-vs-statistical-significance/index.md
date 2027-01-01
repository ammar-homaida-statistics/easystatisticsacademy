---
layout: default
title: "Practical vs Statistical Significance"
seo_title: "Practical vs Statistical Significance in Real Decisions"
description: "Why a small p-value does not mean a useful effect: sample size, smallest important difference, absolute and relative risk, and the overlap between groups."
permalink: /applied-statistics/practice/practical-vs-statistical-significance/
sidebar: false
learning_resource: true
translation_pair: practice-practical-significance
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {
  const KEY = "esa_continue_applied_practice_lesson_v0";
  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/practice/practical-vs-statistical-significance/",
      label: "Practical vs Statistical Significance",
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
      <span class="badge">Block 7</span>
      <span class="badge">Practice</span>
      <span class="badge">Impact</span>
    </div>

    <h1>Practical vs Statistical Significance</h1>
    <p><a href="/ar/applied-statistics/practice/practical-vs-statistical-significance/" lang="ar" dir="rtl">اقرأ بالعربية: الأهمية العملية والدلالة الإحصائية في القرارات</a></p>

    <p class="lead">Statistical significance asks whether an effect could be zero. Practical significance asks whether it is large enough to matter.</p>
    <p class="lead">The two questions can have different answers in both directions.</p>

    <div class="hero-actions">
      <a class="btn" href="/applied-statistics/practice/from-results-to-decisions/">← Previous Lesson</a>
      <a class="btn btn-outline" href="/applied-statistics/practice/decisions-under-uncertainty/">Next: Decisions Under Uncertainty →</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>The Same Effect, Three Sample Sizes</h2>
<p>Two groups differ by 1 point on an exam with standard deviation 10. Only the number of people changes:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="One effect at three sample sizes">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Per group</th><th scope="col">95% interval</th><th scope="col">p-value</th></tr></thead>
<tbody>
<tr><td>100</td><td>−1.8 to 3.8</td><td>0.48</td></tr>
<tr><td>1,000</td><td>0.1 to 1.9</td><td>0.025</td></tr>
<tr><td>10,000</td><td>0.7 to 1.3</td><td>&lt; 0.001</td></tr>
</tbody>
</table>
</div>
<p>The effect is 1 point in every row. The p-value measures how clearly the data show that it is not zero. With enough data, almost any difference becomes significant.</p>
<p>The American Statistical Association makes the same point: a p-value does not measure the size of an effect or the importance of a result (Wasserstein &amp; Lazar, 2016).</p>
<h2>Four Possible Results</h2>
<p>Assume that differences below 3 points do not matter:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="Statistical and practical significance together">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col"></th><th scope="col">Interval above 3 or near it</th><th scope="col">Interval clearly below 3</th></tr></thead>
<tbody>
<tr><td><strong>Significant</strong></td><td>An effect that may matter</td><td>A real but small effect</td></tr>
<tr><td><strong>Not significant</strong></td><td>Open: the study cannot decide</td><td>No important effect, if the interval also lies above −3</td></tr>
</tbody>
</table>
</div>
<p>With 100 people per group, the interval −1.8 to 3.8 contains 0 and also values above 3. The study does not show an effect, and it does not rule out an important one. With 10,000 per group the difference is clearly there, and clearly too small.</p>
<p>Check both sides of the interval. An interval from −8 to 2 lies below 3, but it still allows important harm.</p>
<p>If the question stays open, plan a new and larger study. Adding people to the same study and testing again as if nothing had happened raises the false positive rate. See <a href="/applied-statistics/common-mistakes/misinterpreting-p-values/">Misinterpreting P-values</a>.</p>
<h2>Relative Effects Can Hide the Size</h2>
<p>Two programs reduce the risk of an unwanted event:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="Relative and absolute reduction of risk">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col"></th><th scope="col">Program A</th><th scope="col">Program B</th></tr></thead>
<tbody>
<tr><td>Risk without</td><td>20%</td><td>0.2%</td></tr>
<tr><td>Risk with</td><td>15%</td><td>0.1%</td></tr>
<tr><td>Relative reduction</td><td>25%</td><td>50%</td></tr>
<tr><td>Absolute reduction</td><td>5 percentage points</td><td>0.1 percentage points</td></tr>
<tr><td>People needed for one fewer event</td><td>20</td><td>1,000</td></tr>
</tbody>
</table>
</div>
<p>Program B sounds twice as good. For one avoided event it has to reach 50 times as many people. Report both numbers, and always the starting risk.</p>
<h2>When a Small Effect Matters</h2>
<p>Small is not the same as unimportant. A small effect can matter if</p>
<ul class="bullets">
<li>it reaches very many people</li>
<li>it adds up over time</li>
<li>it costs almost nothing</li>
<li>the outcome is severe</li>
</ul>
<div class="example-box">
<p>A website has 10 million visitors a year. A new page raises the share of buyers from 2.0% to 2.1%.</p>
<p>That is 0.1 percentage points, and 10,000 additional sales.</p>
</div>
<h2>Averages Are Not People</h2>
<p>A mean difference does not say whether everyone gains, and neither does the overlap of the two groups. For two normal distributions with the same spread, take one person from each group at random. How often does the person from the better group have the higher score?</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="Probability that a random person from the better group scores higher">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Standardized difference d</th><th scope="col">Higher in the better group</th></tr></thead>
<tbody>
<tr><td>0.1</td><td>53%</td></tr>
<tr><td>0.5</td><td>64%</td></tr>
<tr><td>0.8</td><td>71%</td></tr>
</tbody>
</table>
</div>
<p>Without any effect the share would be 50%. The value 64% belongs to d = 0.5, the size found in the teaching study. The groups overlap a lot.</p>
<p>The 64% is not the share of people who benefit. If every person gained exactly half a standard deviation, the share would be the same. Two separate groups show the average effect. They do not show who gains and who loses.</p>
<h2>How to Judge Practical Significance</h2>
<ul class="bullets">
<li>Name the smallest important difference before the analysis, and say where it comes from</li>
<li>Report the effect in the original unit</li>
<li>Give the interval and compare it with that difference</li>
<li>For risks, give absolute numbers</li>
<li>Ask the people affected which changes they notice</li>
</ul>
<div class="example-box">
<p>“The course raised the mean score by 1.0 point (95% CI 0.7 to 1.3). We had defined 3 points as the smallest useful gain, so the effect is real but too small for our purpose.”</p>
</div>
<p>Reference:</p>
<ul class="bullets">
<li>Wasserstein, R. L., &amp; Lazar, N. A. (2016). The ASA’s statement on p-values: context, process, and purpose. <em>The American Statistician</em>, 70(2), 129–133.</li>
</ul>
<p>The theory is in <a href="/inference/interpretation-reporting/statistical-vs-practical-significance/">Statistical vs Practical Significance</a> in the inference section.</p>

<div class="summary-box">
<h2>Lesson Takeaways</h2>
<ul class="bullets">
<li>A p-value mixes the size of the effect with the size of the sample</li>
<li>Define the smallest important difference before the analysis</li>
<li>A non-significant result can leave an important effect open</li>
<li>Report absolute as well as relative changes of risk</li>
<li>Small effects matter when they reach many people or cost little</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/applied-statistics/practice/from-results-to-decisions/">← Previous: From Results to Decisions</a>
<a class="btn" href="/applied-statistics/practice/decisions-under-uncertainty/">Next: Decisions Under Uncertainty →</a>
</div>

</div>

</section>
