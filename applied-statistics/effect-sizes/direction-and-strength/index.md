---
layout: default
title: "Direction and Strength of Effects"
description: "How to read the sign and the size of an effect: group order, ratios below 1, correlation, slope, odds ratio versus risk ratio, and benchmarks."
permalink: /applied-statistics/effect-sizes/direction-and-strength/
sidebar: false
learning_resource: true
math: true
translation_pair: applied-direction-and-strength
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {
  const KEY = "esa_continue_applied_effect-sizes_lesson_v0";
  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/effect-sizes/direction-and-strength/",
      label: "Direction and Strength of Effects",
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
      <span class="badge">Relationships</span>
    </div>

    <h1>Direction and Strength of Effects</h1>
    <p><a href="/ar/applied-statistics/effect-sizes/direction-and-strength/" lang="ar" dir="rtl">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">Two readers can look at the same number and tell opposite stories. The reason is often the sign, the reference group or the scale.</p>
    <p class="lead">This lesson shows how to read direction and strength without mistakes.</p>

    <div class="hero-actions">
      <a class="btn" href="/applied-statistics/effect-sizes/statistical-vs-practical-significance/">← Previous Lesson</a>
      <a class="btn btn-outline" href="/applied-statistics/effect-sizes/confidence-intervals-in-interpretation/">Next: Confidence Intervals in Interpretation →</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>Direction Depends on the Order</h2>
<p>A difference changes its sign when you swap the groups. Tutoring minus no tutoring is +4 points. No tutoring minus tutoring is −4 points.</p>
<div class="concept-box">
<strong>Rule:</strong>
<p>Always say which group is compared with which, and what a high value means. “d = −0.40” alone cannot be interpreted.</p>
</div>
<p>For some scales a lower value is better, such as pain or waiting time. There a negative difference can be good news.</p>
<h2>Ratios Turn Around 1, Not 0</h2>
<p>For a risk ratio or an odds ratio, 1 means no difference. A ratio of 1.5 becomes 1/1.5 = 0.67 when the groups are swapped. The two values describe the same strength.</p>
  <div class="table-wrap" tabindex="0" role="region" aria-label="Reading ratios">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>Direction of a ratio</caption>
      <thead><tr><th scope="col">Risk ratio</th><th scope="col">Meaning</th></tr></thead>
      <tbody>
      <tr><th scope="row">1.50</th><td>risk is 50% higher</td></tr>
      <tr><th scope="row">1.00</th><td>same risk</td></tr>
      <tr><th scope="row">0.67</th><td>risk is 33% lower</td></tr>
      </tbody>
    </table>
  </div>
<p>The percentages 50% and 33% differ because they start from different bases.</p>
<h2>The Strength of a Linear Relationship</h2>
<p>The sign of a correlation gives the direction and its absolute value gives the strength of a <em>linear</em> relationship. A correlation of −0.7 is stronger than a correlation of 0.4.</p>
<ul class="bullets">
<li><strong>r is not a percentage.</strong> With r = 0.3, a straight line accounts for r² = 9% of the variation.</li>
<li><strong>r = 0 does not mean no relationship.</strong> For x = −2, −1, 0, 1, 2 and y = x², the correlation is exactly 0, although y is completely determined by x.</li>
<li><strong>r is uncertain in small samples.</strong> With r = 0.30 and n = 50, the 95% interval runs from 0.02 to 0.53.</li>
</ul>
<p>So look at the scatterplot before you describe the strength.</p>
<h2>Strong Is Not the Same as Steep</h2>
<p>The slope and the correlation answer different questions. In simple regression they are linked by</p>
\[
b_1 = r\,\frac{s_y}{s_x}
\]
<p>With r = 0.8 and s<sub>x</sub> = 1, the slope is 0.8 if s<sub>y</sub> = 1 and 8 if s<sub>y</sub> = 10. The points lie equally close to the line in both cases. The slope says how much y changes, and r says how closely the points follow the line.</p>
<h2>Odds Ratio and Risk Ratio</h2>
<p>The two ratios always point in the same direction, but the odds ratio lies further from 1. The gap grows as the outcome becomes more common:</p>
  <div class="table-wrap" tabindex="0" role="region" aria-label="Risk ratio and odds ratio for a rare and a common outcome">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>Same risk ratio, different odds ratios</caption>
      <thead><tr><th scope="col">Risks compared</th><th scope="col">Risk ratio</th><th scope="col">Odds ratio</th></tr></thead>
      <tbody>
      <tr><th scope="row">1.5% vs 1%</th><td>1.50</td><td>1.51</td></tr>
      <tr><th scope="row">15% vs 10%</th><td>1.50</td><td>1.59</td></tr>
      <tr><th scope="row">60% vs 40%</th><td>1.50</td><td>2.25</td></tr>
      </tbody>
    </table>
  </div>
<p>“The odds are 2.25 times as high” is correct in the last row. “The risk is 2.25 times as high” is wrong. Logistic regression reports odds ratios, so this mistake is frequent. Zhang and Yu (1998) discuss it for cohort studies.</p>
<h2>Words for Strength</h2>
<p>Weak, moderate and strong have no fixed limits. Cohen (1988) suggested r = 0.1, 0.3 and 0.5 as small, medium and large. A correlation of 0.3 may be impressive for predicting human behavior and very poor for comparing two measuring devices.</p>
<ul class="bullets">
<li>Give the number first, then the word.</li>
<li>Compare with typical values in the same field.</li>
<li>Do not call an effect strong because its p-value is small.</li>
</ul>
<h2>The Sign Can Change After Adjustment</h2>
<p>An effect may change direction when another variable is taken into account. In <a href="/descriptive/reporting/comparing-groups-responsibly/">Comparing Groups Responsibly</a> one region has the higher overall disease rate but the lower rate in every age group. Say whether an effect is crude or adjusted, and for which variables.</p>
<p>Reference: Zhang, J., &amp; Yu, K. F. (1998). What’s the relative risk? A method of correcting the odds ratio in cohort studies of common outcomes. <em>JAMA</em>, 280(19), 1690–1691.</p>

<div class="summary-box">
<h2>Lesson Takeaways</h2>
<ul class="bullets">
<li>State the order of the comparison before you interpret the sign</li>
<li>Ratios are read around 1, and swapping the groups gives the reciprocal</li>
<li>The correlation measures linear strength, the slope measures the size of the change</li>
<li>An odds ratio lies further from 1 than the risk ratio, most of all for common outcomes</li>
<li>Labels such as weak or strong need a context</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/applied-statistics/effect-sizes/statistical-vs-practical-significance/">← Previous: Statistical vs Practical Significance</a>
<a class="btn" href="/applied-statistics/effect-sizes/confidence-intervals-in-interpretation/">Next: Confidence Intervals in Interpretation →</a>
</div>

</div>

</section>
