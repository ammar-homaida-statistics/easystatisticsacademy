---
layout: default
title: "Reporting Effect Sizes and Confidence Intervals"
description: "Report effects in original units, give absolute and relative measures together, avoid reading an odds ratio as a risk ratio, and state direction, unit and interval."
permalink: /applied-statistics/reporting/reporting-effect-sizes-and-confidence-intervals/
sidebar: false
learning_resource: true
translation_pair: reporting-effect-sizes-and-intervals
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {
  const KEY = "esa_continue_applied_reporting_lesson_v0";
  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/reporting/reporting-effect-sizes-and-confidence-intervals/",
      label: "Reporting Effect Sizes and Confidence Intervals",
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
      <span class="badge">Effect Sizes</span>
    </div>

    <h1>Reporting Effect Sizes and Confidence Intervals</h1>
    <p><a href="/ar/applied-statistics/reporting/reporting-effect-sizes-and-confidence-intervals/" lang="ar" dir="rtl">اقرأ بالعربية: عرض أحجام الأثر وفترات الثقة</a></p>

    <p class="lead">An effect size answers “how much?”. Its interval answers “how precisely do we know it?”.</p>
    <p class="lead">Readers need both, in units that they understand.</p>

    <div class="hero-actions">
      <a class="btn" href="/applied-statistics/reporting/presenting-results-in-figures/">← Previous Lesson</a>
      <a class="btn btn-outline" href="/applied-statistics/reporting/transparency-and-reproducibility/">Next: Transparency and Reproducibility →</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>Original Units First</h2>
<p>In the teaching study, the difference was 5.1 points (95% CI 1.0 to 9.2) on a scale from 0 to 100. Teachers understand points. Report this first.</p>
<p>A standardized effect helps to compare studies that use different scales. Here Cohen’s d is 5.1/10.2 = 0.50 (95% CI 0.10 to 0.90). Say which version you used: the pooled standard deviation is 10.2, and Hedges’ g, which corrects for small samples, is also 0.50.</p>
<h2>Report the Interval for the Effect</h2>
<p>Two intervals for the two means, 71.4 to 77.0 and 66.0 to 72.2, do not answer the main question. The reader wants to know how large the difference is. Report the interval for the difference.</p>
<h2>Give Absolute and Relative Effects Together</h2>
<p>41 of 50 students passed with the new method (82%), and 30 of 48 with the standard method (62.5%).</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Measure</th><th scope="col">Estimate</th><th scope="col">95% CI</th></tr></thead>
<tbody>
<tr><td>Difference in pass rates</td><td>19.5 percentage points</td><td>1.8 to 35.9</td></tr>
<tr><td>Ratio of pass rates (risk ratio)</td><td>1.31</td><td>1.02 to 1.69</td></tr>
<tr><td>Odds ratio</td><td>2.73</td><td>1.08 to 6.92</td></tr>
</tbody>
</table>
</div>
<p><small>Methods: Newcombe interval for the difference; logarithmic intervals for the two ratios.</small></p>
<p>A relative effect alone can mislead. “Twice as many” can mean 40% instead of 20%, or 0.02% instead of 0.01%. CONSORT 2025 asks for both the absolute and the relative effect when an outcome has two categories.</p>
<h2>An Odds Ratio Is Not a Risk Ratio</h2>
<div class="example-box">
<p><strong>Wrong:</strong> “Students were 2.7 times as likely to pass.”</p>
<p><strong>Correct:</strong> “The odds of passing were 2.7 times as high.” Or: “The pass rate was 1.3 times as high (82% compared with 62.5%).”</p>
</div>
<p>The two ratios are close when the outcome is rare in both groups. Here most students pass, so they differ greatly.</p>
<h2>State the Direction and the Unit</h2>
<ul class="bullets">
<li>Write “new minus standard”, so that the sign has a meaning</li>
<li>For a ratio, say which group is in the denominator</li>
<li>For a regression coefficient, give the unit: “0.39 points per point of previous grade” is the same as “3.9 points per 10 points”</li>
</ul>
<p>Choose a unit that corresponds to a realistic change. A coefficient per one euro of yearly income is close to zero even when income matters.</p>
<h2>Intervals for Ratios Are Not Symmetric</h2>
<p>The odds ratio is 2.73, and its interval runs from 1.08 to 6.92. The upper limit is further away because the calculation uses the logarithm. For a ratio, “no effect” is 1, not 0.</p>
<h2>Interpret the Whole Interval</h2>
<p>Decide which effects matter in practice, and compare them with both limits. If 3 points is the smallest important difference, the interval from 1.0 to 9.2 contains effects that are too small to matter and effects that are clearly important.</p>
<div class="example-box">
<p><strong>Better:</strong> “The new method raised the mean score by 5.1 points (95% CI 1.0 to 9.2). The data are compatible with a gain too small to matter and with a gain of about 9 points.”</p>
</div>
<p>Reference:</p>
<ul class="bullets">
<li>Hopewell, S., Chan, A.-W., Collins, G. S., et al. (2025). CONSORT 2025 statement: updated guideline for reporting randomised trials. <em>BMJ</em>, 389, e081123.</li>
</ul>
<p>See also <a href="/applied-statistics/effect-sizes/confidence-intervals-in-interpretation/">Confidence Intervals in Interpretation</a> and <a href="/modeling/extensions/odds/">Odds</a>.</p>

<div class="summary-box">
<h2>Lesson Takeaways</h2>
<ul class="bullets">
<li>Report the effect in original units before any standardized effect</li>
<li>Give the interval for the difference, not only for each group</li>
<li>Report absolute and relative effects together</li>
<li>Do not read an odds ratio as a ratio of probabilities</li>
<li>Compare both limits with the smallest effect that matters</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/applied-statistics/reporting/presenting-results-in-figures/">← Previous: Presenting Results in Figures</a>
<a class="btn" href="/applied-statistics/reporting/transparency-and-reproducibility/">Next: Transparency and Reproducibility →</a>
</div>

</div>

</section>
