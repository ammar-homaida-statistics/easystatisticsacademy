---
layout: default
title: "What Is an Effect Size?"
description: "What an effect size measures, raw and standardized versions, Cohen’s d, Hedges’ g, risk difference, risk ratio, odds ratio and NNT, with worked numbers."
permalink: /applied-statistics/effect-sizes/what-is-effect-size/
sidebar: false
learning_resource: true
math: true
translation_pair: applied-what-is-effect-size
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {
  const KEY = "esa_continue_applied_effect-sizes_lesson_v0";
  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/effect-sizes/what-is-effect-size/",
      label: "What Is an Effect Size?",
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
      <span class="badge">Magnitude</span>
    </div>

    <h1>What Is an Effect Size?</h1>
    <p><a href="/ar/applied-statistics/effect-sizes/what-is-effect-size/" lang="ar" dir="rtl">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">A p-value tells you how surprising the data would be if there were no effect. It does not tell you how large the effect is.</p>
    <p class="lead">An effect size answers that second question.</p>

    <div class="hero-actions">
      <a class="btn" href="/applied-statistics/effect-sizes/">← Block Home</a>
      <a class="btn btn-outline" href="/applied-statistics/effect-sizes/statistical-vs-practical-significance/">Next: Statistical vs Practical Significance →</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>How Much, Not Whether</h2>
<p>An <strong>effect size</strong> is a number that describes the magnitude of a difference or a relationship. The value in your sample is an estimate of the value in the population, so it should always come with a measure of uncertainty.</p>
<div class="concept-box">
<strong>Main idea:</strong>
<p>A test asks whether the data are compatible with no effect. An effect size says how large the effect appears to be.</p>
</div>
<h2>Raw Effect Sizes</h2>
<p>A <strong>raw</strong> effect size keeps the original units. It is usually the easiest to understand.</p>
<div class="example-box">
<p>Students with tutoring scored 74 points on average, students without tutoring 70 points. Each group has 50 students, and the standard deviation is 10 points in both.</p>
<p>Raw effect: 74 − 70 = <strong>4 points</strong>.</p>
</div>
<p>If your readers know the unit, report the raw effect first.</p>
<h2>Standardized Effect Sizes</h2>
<p>A <strong>standardized</strong> effect size divides by a standard deviation, so it has no units. For two means, Cohen’s d uses the pooled standard deviation:</p>
\[
d = \frac{\bar x_1 - \bar x_2}{s_p}
\]
<p>Here d = 4/10 = 0.40: the means are 0.40 standard deviations apart. If both groups are normal with equal spread, a random tutored student scores higher than a random untutored one in about 61% of pairs.</p>
<p>In small samples d is slightly too large on average. Hedges’ g corrects this with the factor 1 − 3/(4 df − 1). With df = 98, g = 0.397.</p>
<h2>Effect Size Does Not Grow with the Sample</h2>
<p>Keep the same means and standard deviation, and change only the number of students per group:</p>
  <div class="table-wrap" tabindex="0" role="region" aria-label="Effect size, t statistic and p-value for two sample sizes">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>Same effect, different sample sizes</caption>
      <thead><tr><th scope="col">n per group</th><th scope="col">d</th><th scope="col">t</th><th scope="col">p-value</th></tr></thead>
      <tbody>
      <tr><th scope="row">50</th><td>0.40</td><td>2.00</td><td>0.048</td></tr>
      <tr><th scope="row">200</th><td>0.40</td><td>4.00</td><td>0.00008</td></tr>
      </tbody>
    </table>
  </div>
<p>The p-value falls because the evidence grows. The effect is the same. More data make the estimate more precise, not larger.</p>
<h2>Standardized Values Depend on the Spread</h2>
<p>Suppose the same 4-point gain is measured in a school where all students have a similar level and the standard deviation is 5. Then d = 4/5 = 0.80, twice as large, although the gain in points is identical.</p>
<p>So compare values of d between studies only when the populations and the measurements are similar.</p>
<h2>Effect Sizes for Yes-or-No Outcomes</h2>
<p>In a trial, 20 of 200 patients (10%) have a complication with treatment A and 30 of 200 (15%) with treatment B. B compared with A:</p>
  <div class="table-wrap" tabindex="0" role="region" aria-label="Effect sizes for two proportions">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>15% compared with 10%</caption>
      <thead><tr><th scope="col">Effect size</th><th scope="col">Calculation</th><th scope="col">Value</th></tr></thead>
      <tbody>
      <tr><th scope="row">Risk difference</th><td>0.15 − 0.10</td><td>5 percentage points</td></tr>
      <tr><th scope="row">Risk ratio</th><td>0.15 / 0.10</td><td>1.50</td></tr>
      <tr><th scope="row">Odds ratio</th><td>(0.15/0.85) / (0.10/0.90)</td><td>1.59</td></tr>
      <tr><th scope="row">Number needed to treat</th><td>1 / 0.05</td><td>20</td></tr>
      </tbody>
    </table>
  </div>
<p>The last row means: on average, treating 20 patients with A instead of B prevents one complication.</p>
<p>The odds ratio is not the risk ratio. The two are close only when the outcome is rare. The next lessons return to this point.</p>
<h2>Effect Sizes for Relationships</h2>
<ul class="bullets">
<li><strong>Slope:</strong> the raw effect. For example, 2.5 points more per extra hour of study.</li>
<li><strong>Correlation r:</strong> a standardized measure of a linear relationship, from −1 to 1.</li>
<li><strong>R²:</strong> the share of the variation in the outcome that the model accounts for in the sample.</li>
</ul>
<h2>Which One Should You Report?</h2>
<ul class="bullets">
<li>Report the raw effect whenever the unit means something to the reader.</li>
<li>Add a standardized effect when scales differ between studies, or for a later meta-analysis.</li>
<li>For proportions give both risks, not only a ratio.</li>
<li>Name the exact version you used (d or g, and which standard deviation).</li>
<li>Always add a confidence interval.</li>
</ul>
<p>Reference: Lakens, D. (2013). Calculating and reporting effect sizes to facilitate cumulative science: a practical primer for t-tests and ANOVAs. <em>Frontiers in Psychology</em>, 4, 863.</p>
<p>See also <a href="/inference/interpretation-reporting/interpreting-effect-sizes/">Interpreting Effect Sizes</a>, with a lab on effect size and sample size.</p>

<div class="summary-box">
<h2>Lesson Takeaways</h2>
<ul class="bullets">
<li>An effect size measures magnitude, not evidence</li>
<li>Raw effects keep the units; standardized effects divide by a standard deviation</li>
<li>The effect size does not grow with the sample, but t does</li>
<li>The same raw effect can give different values of d</li>
<li>For proportions report both risks, and do not read an odds ratio as a risk ratio</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/applied-statistics/effect-sizes/">← Block Home</a>
<a class="btn" href="/applied-statistics/effect-sizes/statistical-vs-practical-significance/">Next: Statistical vs Practical Significance →</a>
</div>

</div>

</section>
