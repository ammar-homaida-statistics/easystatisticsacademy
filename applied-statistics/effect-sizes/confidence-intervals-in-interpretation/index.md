---
layout: default
title: "Confidence Intervals in Interpretation"
description: "Read a confidence interval for an effect: location, width and the smallest important difference, equivalence, ratios and overlap, with an interactive explorer."
permalink: /applied-statistics/effect-sizes/confidence-intervals-in-interpretation/
sidebar: false
learning_resource: true
translation_pair: applied-intervals-in-interpretation
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {
  const KEY = "esa_continue_applied_effect-sizes_lesson_v0";
  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/effect-sizes/confidence-intervals-in-interpretation/",
      label: "Confidence Intervals in Interpretation",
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
      <span class="badge">Block 4</span>
      <span class="badge">Effect Sizes</span>
      <span class="badge">Uncertainty</span>
    </div>

    <h1>Confidence Intervals in Interpre<wbr>tation</h1>
{% include lab-noscript.html %}
    <p><a href="/ar/applied-statistics/effect-sizes/confidence-intervals-in-interpretation/" lang="ar" dir="rtl">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">An effect size without an interval hides how uncertain it is. An interval shows which effects are compatible with the data.</p>
    <p class="lead">This lesson turns the interval into a conclusion.</p>

    <div class="hero-actions">
      <a class="btn" href="/applied-statistics/effect-sizes/direction-and-strength/">← Previous Lesson</a>
      <a class="btn btn-outline" href="/applied-statistics/effect-sizes/common-interpretation-mistakes/">Next: Common Interpretation Mistakes →</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>What a 95% Interval Means</h2>
<p>If we repeated the study many times and the assumptions held, about 95% of the intervals calculated in this way would contain the true effect. The 95% describes the method. It is not the probability that one particular published interval contains the truth.</p>
<p>In practice we read the interval as a range of effects that are reasonably compatible with the data. Values near the middle are more compatible than values near the ends.</p>
<h2>Three Things to Read</h2>
<ul class="bullets">
<li><strong>Location:</strong> which effects are inside, and is 0 (or 1 for a ratio) among them?</li>
<li><strong>Width:</strong> how precise is the estimate?</li>
<li><strong>Position relative to the smallest important effect:</strong> does the interval contain only important effects, only unimportant ones, or both?</li>
</ul>
<div class="example-box">
<p>Tutoring example: difference 4 points, SD 10, 50 students per group.</p>
<p>95% interval: 0.03 to 7.97 points, p = 0.048.</p>
<p>The result is significant, but the true gain could be almost nothing or almost 8 points.</p>
</div>
<h2>From Interval to Conclusion</h2>
<p>Suppose that differences below 2 points do not matter. Four situations are possible:</p>
  <div class="table-wrap" tabindex="0" role="region" aria-label="Conclusions from an interval and a smallest important difference of 2 points">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>Smallest important difference: 2 points</caption>
      <thead><tr><th scope="col">Example (n per group)</th><th scope="col">95% interval</th><th scope="col">Conclusion</th></tr></thead>
      <tbody>
      <tr><th scope="row">4 points, SD 10 (200)</th><td>2.03 to 5.97</td><td>Large enough to matter</td></tr>
      <tr><th scope="row">4 points, SD 10 (50)</th><td>0.03 to 7.97</td><td>A difference, but its size is open</td></tr>
      <tr><th scope="row">1 point, SD 10 (5,000)</th><td>0.61 to 1.39</td><td>A difference, but too small to matter</td></tr>
      <tr><th scope="row">8 points, SD 20 (10)</th><td>−10.79 to 26.79</td><td>Inconclusive</td></tr>
      </tbody>
    </table>
  </div>
<div class="concept-box" id="esa-effect-lab" aria-labelledby="esa-effect-title" style="min-width:0;overflow-wrap:anywhere">
<h3 id="esa-effect-title">Interactive Explorer: What Does the Interval Allow You to Say?</h3>
<p>Two independent groups of equal size with a common standard deviation. The smallest important difference is your decision, not a result of the data.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:1rem">
<label>Observed mean difference
<input id="esa-effect-diff" type="number" min="-1000" max="1000" step="any" value="4" style="display:block;width:100%"></label>
<label>Standard deviation
<input id="esa-effect-sd" type="number" min="0.01" max="1000" step="any" value="10" style="display:block;width:100%"></label>
<label>People per group
<input id="esa-effect-n" type="number" min="2" max="100000" step="1" value="50" style="display:block;width:100%"></label>
<label>Smallest important difference
<input id="esa-effect-margin" type="number" min="0.001" max="1000" step="any" value="2" style="display:block;width:100%"></label>
</div>
<p style="display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem">
<button type="button" class="btn btn-outline" id="esa-effect-large">200 per group</button>
<button type="button" class="btn btn-outline" id="esa-effect-small">Tiny effect, 5,000 per group</button>
<button type="button" class="btn btn-outline" id="esa-effect-wide">Big effect, 10 per group</button>
<button type="button" class="btn btn-outline" id="esa-effect-reset">Reset</button>
</p>
<p id="esa-effect-status" role="status" aria-live="polite"></p>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Intervals, p-value and effect size">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>Results for the difference</caption>
<thead><tr><th scope="col">Quantity</th><th scope="col">Value</th></tr></thead>
<tbody id="esa-effect-table"></tbody>
</table>
</div>
<figure style="margin:0;max-width:520px">
<svg id="esa-effect-chart" viewBox="0 0 360 150" role="img" aria-label="95% and 90% intervals with the zone of small differences" style="width:100%;height:auto"></svg>
<figcaption>Gray zone: differences smaller than the smallest important one. Dashed line: no difference.</figcaption>
</figure>
<p>The calculation uses the t distribution with 2n − 2 degrees of freedom. It assumes independent observations, similar spread in both groups, and means that are approximately normal.</p>
</div>
<script src="/js/effect-interval-lab.js" defer></script>
<h2>Showing That an Effect Is Too Small</h2>
<p>A non-significant test does not show that two groups are equivalent. For that, we must rule out important differences in both directions. The usual method is <strong>two one-sided tests</strong> (Schuirmann, 1987). At the 5% level it gives the same answer as this rule:</p>
<div class="concept-box">
<strong>Equivalence rule:</strong>
<p>Conclude that the difference is too small to matter if the whole <strong>90%</strong> interval lies between −M and M, where M is the smallest important difference chosen in advance.</p>
</div>
<p>The level is 90% and not 95% because each of the two one-sided tests uses 5%. In the explorer enter a difference of 0.5, SD 10 and 2,000 per group. The 90% interval is −0.02 to 1.02. The difference is not significant, and important differences are ruled out.</p>
<h2>Intervals for Ratios</h2>
<p>With 30 of 200 against 20 of 200 events, the risk ratio is 1.50 and its 95% interval is 0.88 to 2.55. The interval is not symmetric around 1.50, because it is calculated on the logarithmic scale. It is symmetric in the sense of ratios: 1.50/0.88 and 2.55/1.50 are both 1.70.</p>
<p>The data are compatible with a 12% lower risk and with a risk more than twice as high. “50% higher risk” alone would mislead.</p>
<h2>Do Not Judge by Overlap</h2>
<p>Two groups have means 10 and 13, each with standard error 1. The separate 95% intervals are 8.04 to 11.96 and 11.04 to 14.96. They overlap. The difference is 3 with standard error √2 = 1.41, so z = 2.12 and p = 0.034.</p>
<div class="concept-box">
<strong>Rule:</strong>
<p>To compare two groups, calculate the interval for the difference. Overlap of the two separate intervals does not show that the groups are similar.</p>
</div>
<h2>How to Write It</h2>
<div class="example-box">
<p>“Tutoring raised the mean score by 4 points (95% CI 0.03 to 7.97). Gains below 2 points would not justify the cost, and this study cannot exclude them.”</p>
</div>
<p>Reference: Schuirmann, D. J. (1987). A comparison of the two one-sided tests procedure and the power approach for assessing the equivalence of average bioavailability. <em>Journal of Pharmacokinetics and Biopharmaceutics</em>, 15(6), 657–680.</p>
<p>See also <a href="/inference/interpretation-reporting/interpreting-confidence-intervals/">Interpreting Confidence Intervals</a> for the general theory.</p>

<div class="summary-box">
<h2>Lesson Takeaways</h2>
<ul class="bullets">
<li>Read the location, the width and the position relative to the smallest important effect</li>
<li>A significant result can leave the size of the effect open</li>
<li>Equivalence needs a 90% interval inside ±M, not a large p-value</li>
<li>Intervals for ratios are symmetric on the logarithmic scale</li>
<li>Compare groups with the interval for the difference, not by overlap</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/applied-statistics/effect-sizes/direction-and-strength/">← Previous: Direction and Strength of Effects</a>
<a class="btn" href="/applied-statistics/effect-sizes/common-interpretation-mistakes/">Next: Common Interpretation Mistakes →</a>
</div>

</div>

</section>
