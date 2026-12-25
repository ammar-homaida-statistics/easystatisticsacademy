---
layout: default
title: "Misinterpreting Non-Significant Results"
description: "A non-significant result can mean “no important effect” or “too little data”. The confidence interval, planned power and zero counts tell them apart."
permalink: /applied-statistics/common-mistakes/misinterpreting-non-significant-results/
sidebar: false
learning_resource: true
translation_pair: mistakes-non-significant
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {
  const KEY = "esa_continue_applied_common-mistakes_lesson_v0";
  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/common-mistakes/misinterpreting-non-significant-results/",
      label: "Misinterpreting Non-Significant Results",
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
      <span class="badge">Non-Significance</span>
    </div>

    <h1>Misinterpre<wbr>ting Non-Significant Results</h1>
    <p><a href="/ar/applied-statistics/common-mistakes/misinterpreting-non-significant-results/" lang="ar" dir="rtl">اقرأ بالعربية: سوء تفسير النتائج غير الدالّة</a></p>

    <p class="lead">“Not significant” is often reported as “no effect”. These are different statements.</p>
    <p class="lead">The confidence interval shows which of the two the data support.</p>

    <div class="hero-actions">
      <a class="btn" href="/applied-statistics/common-mistakes/multiple-comparisons-problem/">← Previous Lesson</a>
      <a class="btn btn-outline" href="/applied-statistics/common-mistakes/overinterpretation-of-results/">Next: Overinterpretation of Results →</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>Two Studies, Both Not Significant</h2>
<p>Two studies compare the same treatments. The standard deviation is 10, and experts agreed in advance that a difference below 3 points does not matter.</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col"></th><th scope="col">Study A</th><th scope="col">Study B</th></tr></thead>
<tbody>
<tr><td>People per group</td><td>20</td><td>400</td></tr>
<tr><td>Difference</td><td>4.0</td><td>0.3</td></tr>
<tr><td>p-value</td><td>0.21</td><td>0.67</td></tr>
<tr><td>95% interval</td><td>−2.4 to 10.4</td><td>−1.1 to 1.7</td></tr>
<tr><td>Conclusion</td><td>Undecided</td><td>No important difference</td></tr>
</tbody>
</table>
</div>
<p>Study A is compatible with a harmful effect, with no effect and with a large benefit. It says very little. Study B excludes every difference of 3 points or more. Only study B supports the sentence “there is no important difference”.</p>
<div class="example-box">
<p><strong>Better:</strong> for study A: “The study could not determine whether the treatments differ (difference 4.0, 95% CI −2.4 to 10.4).”</p>
</div>
<h2>Mistake 1: Forgetting the Power</h2>
<p>Power is the chance that a study detects an effect of a given size. For a medium effect (d = 0.5) and a two-sided test at 5%:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">People per group</th><th scope="col">Power</th></tr></thead>
<tbody>
<tr><td>20</td><td>34%</td></tr>
<tr><td>50</td><td>70%</td></tr>
<tr><td>64</td><td>80%</td></tr>
<tr><td>100</td><td>94%</td></tr>
</tbody>
</table>
</div>
<p>With 20 people per group, the study misses such an effect in about two of three cases. A non-significant result was the most likely outcome from the start.</p>
<h2>Mistake 2: Calculating the Power Afterwards from the Observed Effect</h2>
<p>Some reports calculate “observed power” from the effect found in the same study. It adds nothing, because it is only another way to write the p-value. In a z-test, p = 0.05 always gives an observed power of 50%, and larger p-values always give less (Hoenig and Heisey, 2001).</p>
<div class="example-box">
<p><strong>Better:</strong> report the confidence interval. For planning, use the smallest effect that matters, not the observed one.</p>
</div>
<h2>Mistake 3: Comparing “Significant” with “Not Significant”</h2>
<p>A treatment works significantly in women (p = 0.03) but not in men (p = 0.12). This does not show that it works only in women. The two effects may be almost equal. Test the interaction, which is the difference between the two effects.</p>
<h2>Mistake 4: “It Never Happened, so It Is Safe”</h2>
<p>No serious side effect occurred in 30 patients. The estimate is 0%, but the data are compatible with a much higher risk. If the true risk were 9.5%, there would still be a 5% chance of seeing no case in 30 patients, because 0.905<sup>30</sup> = 0.05.</p>
<p>A quick approximation for this upper limit is 3/n. Here it gives 3/30 = 10%.</p>
<h2>Mistake 5: “A Trend Toward Significance”</h2>
<p>A result with p = 0.08 is not “moving” toward 0.05. If more data were collected, the p-value could rise or fall. Describe the estimate and its uncertainty instead.</p>
<h2>How to Show That an Effect Is Too Small</h2>
<p>Choose the smallest important difference before the study. If the whole 90% interval lies between minus and plus this value, two one-sided tests at the 5% level support equivalence. In study B the 90% interval is −0.9 to 1.5, well inside −3 to 3.</p>
<p>The lesson <a href="/applied-statistics/effect-sizes/confidence-intervals-in-interpretation/">Confidence Intervals in Interpretation</a> has an explorer for this rule.</p>
<p>Reference:</p>
<ul class="bullets">
<li>Hoenig, J. M., &amp; Heisey, D. M. (2001). The abuse of power: the pervasive fallacy of power calculations for data analysis. <em>The American Statistician</em>, 55(1), 19–24.</li>
</ul>
<p>See also <a href="/inference/power-sample-size/underpowered-studies/">Underpowered Studies</a>.</p>

<div class="summary-box">
<h2>Lesson Takeaways</h2>
<ul class="bullets">
<li>Not significant does not mean no effect</li>
<li>Read the interval: does it still contain important effects?</li>
<li>Observed power repeats the p-value</li>
<li>Compare groups by testing the difference between their effects</li>
<li>Zero cases in a small sample do not prove safety</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/applied-statistics/common-mistakes/multiple-comparisons-problem/">← Previous: Multiple Comparisons Problem</a>
<a class="btn" href="/applied-statistics/common-mistakes/overinterpretation-of-results/">Next: Overinterpretation of Results →</a>
</div>

</div>

</section>
