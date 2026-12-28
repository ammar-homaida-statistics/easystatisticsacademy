---
layout: default
title: "From Results to Decisions"
description: "Turn a statistical result into a decision: name the options, find the break-even effect, compare it with the interval and weigh the cost of each error."
permalink: /applied-statistics/practice/from-results-to-decisions/
sidebar: false
learning_resource: true
translation_pair: from-results-to-decisions
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {
  const KEY = "esa_continue_applied_practice_lesson_v0";
  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/practice/from-results-to-decisions/",
      label: "From Results to Decisions",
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
      <span class="badge">Decisions</span>
    </div>

    <h1>From Results to Decisions</h1>
    <p><a href="/ar/applied-statistics/practice/from-results-to-decisions/" lang="ar" dir="rtl">اقرأ بالعربية: من النتائج إلى القرارات</a></p>

    <p class="lead">An analysis estimates an effect. A decision chooses between options. The second step needs information that is not in the data.</p>
    <p class="lead">This lesson shows which information that is, and in which order to use it.</p>

    <div class="hero-actions">
      <a class="btn" href="/applied-statistics/practice/">← Back to From Analysis to Practice</a>
      <a class="btn btn-outline" href="/applied-statistics/practice/practical-vs-statistical-significance/">Next: Practical vs Statistical Significance →</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>What the Data Cannot Tell You</h2>
<p>The study used in <a href="/applied-statistics/reporting/writing-statistical-statements/">Reporting Results</a> compared a new teaching method with the standard one. The new method gave 5.1 more points on the exam (95% CI 1.0 to 9.2, p = 0.015).</p>
<p>Should a school change its method? The p-value does not answer this. Neither does the interval alone. The school also has to know what the change costs and what a point is worth.</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="Questions behind a decision">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Question</th><th scope="col">Who answers it</th></tr></thead>
<tbody>
<tr><td>How large is the effect, and how certain is it?</td><td>The analysis</td></tr>
<tr><td>What does each option cost?</td><td>The organization</td></tr>
<tr><td>How valuable is the outcome?</td><td>The people affected and those responsible</td></tr>
<tr><td>What happens if we are wrong?</td><td>Subject knowledge and values</td></tr>
</tbody>
</table>
</div>
<h2>Step 1: Name the Options</h2>
<p>“Adopt or do nothing” is rarely the full list. A school could also run a larger trial, adopt the method in some classes only, or adopt it now and review it after one year.</p>
<h2>Step 2: Find the Break-Even Effect</h2>
<p>Suppose that the new method costs 30 per student, and that the school values one exam point at 10. These two numbers are invented for the example. In practice they need a discussion.</p>
<div class="concept-box">
<strong>Break-even effect:</strong>
<p>cost ÷ value of one unit = 30 ÷ 10 = 3 points. A true effect above 3 points is worth its cost. A smaller one is not.</p>
</div>
<p>The break-even effect moves the question away from zero. The school does not need an effect that differs from 0. It needs one that is larger than 3.</p>
<h2>Step 3: Compare the Interval With It</h2>
<div class="table-wrap" tabindex="0" role="region" aria-label="Four intervals and a break-even effect of 3 points">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">95% interval</th><th scope="col">Relation to 3 points</th><th scope="col">What it suggests</th></tr></thead>
<tbody>
<tr><td>4.2 to 6.0</td><td>Fully above</td><td>Adopting is supported</td></tr>
<tr><td>1.0 to 9.2</td><td>3 is inside</td><td>The best estimate favors adopting, but a loss is possible</td></tr>
<tr><td>0.4 to 1.8</td><td>Fully below</td><td>An effect exists, but it does not pay for the method</td></tr>
<tr><td>−2.0 to 2.4</td><td>Fully below</td><td>No support for adopting</td></tr>
</tbody>
</table>
</div>
<p>The third row is statistically significant, and the method is still not worth its cost. Our study is in the second row.</p>
<h2>Step 4: Weigh the Two Errors</h2>
<div class="table-wrap" tabindex="0" role="region" aria-label="Decisions and their consequences">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Decision</th><th scope="col">True effect above 3</th><th scope="col">True effect below 3</th></tr></thead>
<tbody>
<tr><td>Adopt</td><td>Right</td><td>Money spent for too little</td></tr>
<tr><td>Do not adopt</td><td>A useful method is missed</td><td>Right</td></tr>
</tbody>
</table>
</div>
<p>The usual 5% level treats a false positive as the more serious error in every study. In a real decision the costs differ. They also depend on whether the decision can be reversed. A one-year contract can be ended. A new building cannot.</p>
<h2>Step 5: Decide and Record Why</h2>
<div class="example-box">
<p>“We adopt the method in all classes for one year. The estimated gain of 5.1 points is above our break-even value of 3 points. The interval (1.0 to 9.2) also contains smaller gains, so we will compare exam results again next summer.”</p>
</div>
<p>This statement keeps the result, the threshold, the remaining uncertainty and the next check together. Someone who disagrees can see with which part.</p>
<h2>Set the Threshold Before You See the Result</h2>
<p>If the break-even value is chosen after the analysis, it is easy to choose one that fits the wish. Write it down during planning, together with the sample size.</p>
<p><a href="/applied-statistics/effect-sizes/confidence-intervals-in-interpretation/">Confidence Intervals in Interpretation</a> has an explorer for intervals and a smallest important difference.</p>

<div class="summary-box">
<h2>Lesson Takeaways</h2>
<ul class="bullets">
<li>A decision needs costs, values and options in addition to the estimate</li>
<li>The break-even effect is the cost divided by the value of one unit</li>
<li>Compare the interval with the break-even effect, not only with 0</li>
<li>The two possible errors usually have different costs</li>
<li>Choose the threshold before the results are known</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/applied-statistics/practice/">← Block 7: From Analysis to Practice</a>
<a class="btn" href="/applied-statistics/practice/practical-vs-statistical-significance/">Next: Practical vs Statistical Significance →</a>
</div>

</div>

</section>
