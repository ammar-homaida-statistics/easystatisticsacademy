---
layout: default
title: "Understanding Limitations"
description: "What an analysis can and cannot establish: sampling, measurement, missing data, confounding and model choice, and how to state a limitation that helps the reader."
permalink: /applied-statistics/practice/understanding-limitations/
sidebar: false
learning_resource: true
translation_pair: understanding-limitations
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {
  const KEY = "esa_continue_applied_practice_lesson_v0";
  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/practice/understanding-limitations/",
      label: "Understanding Limitations",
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
      <span class="badge">Validity</span>
    </div>

    <h1>Understanding Limitations</h1>
    <p><a href="/ar/applied-statistics/practice/understanding-limitations/" lang="ar" dir="rtl">اقرأ بالعربية: فهم القيود</a></p>

    <p class="lead">Every analysis has limits. A useful limitation says what could be wrong, in which direction, and by how much.</p>
    <p class="lead">A list of standard phrases at the end of a report does not do this.</p>

    <div class="hero-actions">
      <a class="btn" href="/applied-statistics/practice/decisions-under-uncertainty/">← Previous Lesson</a>
      <a class="btn btn-outline" href="/applied-statistics/practice/context-and-domain-knowledge/">Next: Context and Domain Knowledge →</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>What the Interval Leaves Out</h2>
<p>A confidence interval covers random error under the assumptions of the model. It does not cover the other ways to be wrong:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="Sources of error and the effect of a larger sample">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Source</th><th scope="col">Question to ask</th><th scope="col">Does a larger sample help?</th></tr></thead>
<tbody>
<tr><td>Random error</td><td>Would another sample give the same result?</td><td>Yes</td></tr>
<tr><td>Selection</td><td>Who could not get into the sample?</td><td>No</td></tr>
<tr><td>Measurement</td><td>Does the instrument measure what we mean?</td><td>Partly: only the random part</td></tr>
<tr><td>Missing data</td><td>Are the missing cases different?</td><td>No</td></tr>
<tr><td>Confounding</td><td>Is there a common cause?</td><td>No</td></tr>
<tr><td>Model choice</td><td>Would another reasonable model change the answer?</td><td>Partly: it can show a poor fit</td></tr>
<tr><td>Many analyses</td><td>How many results were looked at?</td><td>No</td></tr>
</tbody>
</table>
</div>
<p>With a very large data set the interval becomes narrow, and the other sources remain. They are then most of the real uncertainty.</p>
<h2>Say How Much, Not Only That</h2>
<div class="table-wrap" tabindex="0" role="region" aria-label="Weak and useful statements of a limitation">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Weak limitation</th><th scope="col">Useful limitation</th></tr></thead>
<tbody>
<tr><td>“The sample was small.”</td><td>“The interval runs from 1.0 to 9.2 points, so the gain could be too small to matter.”</td></tr>
<tr><td>“Some data were missing.”</td><td>“Two of 50 students in the standard group missed the exam. Under extreme assumptions the difference is between 3.9 and 7.9 points.”</td></tr>
<tr><td>“The study was observational.”</td><td>“Participants had higher incomes. We adjusted for income, but not for motivation, which could explain part of the difference.”</td></tr>
</tbody>
</table>
</div>
<h2>Example: Bounds for Missing Scores</h2>
<p>In the teaching study, two of the 50 students in the standard group have no score. The mean of the other 48 is 69.1. We cannot know the two missing scores, but we can calculate what extreme values would do:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="Effect of the two missing scores">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Both missing scores</th><th scope="col">Mean of 50</th><th scope="col">Difference</th></tr></thead>
<tbody>
<tr><td>100 points</td><td>70.3</td><td>3.9</td></tr>
<tr><td>Equal to the group mean</td><td>69.1</td><td>5.1</td></tr>
<tr><td>0 points</td><td>66.3</td><td>7.9</td></tr>
</tbody>
</table>
</div>
<p>Even the worst case keeps the difference above the break-even value of 3 points. The conclusion about the best estimate does not depend on the missing scores. This check takes one minute and says more than the sentence “data were missing”.</p>
<h2>Example: How Strong Would a Hidden Cause Have to Be?</h2>
<p>An observational study finds a risk ratio of 2.0 (95% CI 1.2 to 3.3) after adjustment. Could an unmeasured common cause explain it?</p>
<p>The <strong>E-value</strong> (VanderWeele &amp; Ding, 2017) answers this. For a risk ratio RR above 1 it is RR + √(RR × (RR − 1)).</p>
<ul class="bullets">
<li>For the estimate: 2.0 + √(2.0 × 1.0) = 3.41</li>
<li>For the lower limit of the interval: 1.2 + √(1.2 × 0.2) = 1.69</li>
</ul>
<p>A hidden cause with a risk ratio of 3.41 with the exposure and also with the outcome, beyond the measured variables, could explain away the estimate completely. If both ratios are smaller than 3.41, it could not. To move the interval to 1, about 1.69 with both would be enough.</p>
<p>The two ratios do not have to be equal. If they are a and b, confounding can multiply the risk ratio by at most a × b ÷ (a + b − 1). With 2.5 and 6 this is 15 ÷ 7.5 = 2.0, so these values are also enough. A weaker link on one side can be balanced by a stronger one on the other. But neither can be below 2.0, the estimate itself.</p>
<p>Whether such a cause is plausible is a question for subject knowledge. The E-value does not show that there is none.</p>
<h2>Limits of the Question</h2>
<ul class="bullets">
<li><strong>Population:</strong> the study covers the people it could include. Others may react differently.</li>
<li><strong>Time:</strong> an effect after six weeks is not an effect after two years.</li>
<li><strong>Outcome:</strong> exam points are not the same as understanding.</li>
<li><strong>Comparison:</strong> “better than nothing” is not “better than the usual alternative”.</li>
</ul>
<h2>Limitations Belong in the Conclusion</h2>
<p>If a limitation could change the decision, it does not belong only in the last paragraph. Put it next to the result.</p>
<div class="example-box">
<p>“The method raised scores by 5.1 points (95% CI 1.0 to 9.2) in one school with experienced teachers. We do not know whether it works as well with new teachers.”</p>
</div>
<p>Reference:</p>
<ul class="bullets">
<li>VanderWeele, T. J., &amp; Ding, P. (2017). Sensitivity analysis in observational research: introducing the E-value. <em>Annals of Internal Medicine</em>, 167(4), 268–274.</li>
</ul>
<p>See also <a href="/inference/foundations/sampling-bias-vs-statistical-bias/">Sampling Bias vs Statistical Bias</a>.</p>

<div class="summary-box">
<h2>Lesson Takeaways</h2>
<ul class="bullets">
<li>An interval covers random error only</li>
<li>More data do not remove selection, confounding or missing-data bias</li>
<li>State the direction and the size of a limitation where possible</li>
<li>Bounds and E-values turn a doubt into a number</li>
<li>Put a limitation that could change the decision next to the result</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/applied-statistics/practice/decisions-under-uncertainty/">← Previous: Decisions Under Uncertainty</a>
<a class="btn" href="/applied-statistics/practice/context-and-domain-knowledge/">Next: Context and Domain Knowledge →</a>
</div>

</div>

</section>
