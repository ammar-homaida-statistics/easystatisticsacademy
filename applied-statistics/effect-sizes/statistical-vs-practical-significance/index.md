---
layout: default
title: "Statistical vs Practical Significance"
seo_title: "Practical vs Statistical Significance: Effect Size and Decisions"
description: "Why a significant result can be unimportant and an important effect can be non-significant, and how to choose the smallest effect that matters."
permalink: /applied-statistics/effect-sizes/statistical-vs-practical-significance/
sidebar: false
learning_resource: true
translation_pair: applied-statistical-vs-practical
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {
  const KEY = "esa_continue_applied_effect-sizes_lesson_v0";
  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/effect-sizes/statistical-vs-practical-significance/",
      label: "Statistical vs Practical Significance",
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
      <span class="badge">Decisions</span>
    </div>

    <h1>Statistical vs Practical Significance</h1>
    <p><a href="/ar/applied-statistics/effect-sizes/statistical-vs-practical-significance/" lang="ar" dir="rtl">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">“Significant” has two meanings. In a statistical report it says that the data are hard to reconcile with no effect.</p>
    <p class="lead">In everyday language it means important. Mixing the two leads to bad decisions.</p>

    <div class="hero-actions">
      <a class="btn" href="/applied-statistics/effect-sizes/what-is-effect-size/">← Previous Lesson</a>
      <a class="btn btn-outline" href="/applied-statistics/effect-sizes/direction-and-strength/">Next: Direction and Strength of Effects →</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>Two Different Questions</h2>
  <div class="table-wrap" tabindex="0" role="region" aria-label="Statistical and practical significance">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>Two questions</caption>
      <thead><tr><th scope="col">Question</th><th scope="col">Answered by</th></tr></thead>
      <tbody>
      <tr><th scope="row">Are the data hard to reconcile with no effect?</th><td>p-value or confidence interval</td></tr>
      <tr><th scope="row">Is the effect large enough to matter?</th><td>effect size, costs, benefits and context</td></tr>
      </tbody>
    </table>
  </div>
<div class="concept-box">
<strong>Main idea:</strong>
<p>Statistical significance depends on the effect and on the sample size. Practical significance depends on the effect and on the decision.</p>
</div>
<h2>A Tiny Effect Can Be Significant</h2>
<p>A new teaching method raises scores by 1 point. The standard deviation is 10, so d = 0.10. Only the number of students changes:</p>
  <div class="table-wrap" tabindex="0" role="region" aria-label="The same difference with three sample sizes">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>Difference of 1 point, SD 10</caption>
      <thead><tr><th scope="col">n per group</th><th scope="col">p-value</th><th scope="col">95% interval</th></tr></thead>
      <tbody>
      <tr><th scope="row">50</th><td>0.62</td><td>−3.0 to 5.0</td></tr>
      <tr><th scope="row">500</th><td>0.11</td><td>−0.2 to 2.2</td></tr>
      <tr><th scope="row">5,000</th><td>&lt; 0.001</td><td>0.6 to 1.4</td></tr>
      </tbody>
    </table>
  </div>
<p>With 5,000 students per group we are confident that the method helps. We are equally confident that it helps by less than 2 points. Whether that is worth the cost is not a statistical question.</p>
<h2>An Important Effect Can Be Non-Significant</h2>
<p>A small pilot study finds a gain of 8 points with standard deviation 20 and 10 people per group. Then d = 0.40 and p = 0.38, and the 95% interval runs from −10.8 to 26.8.</p>
<p>The study does not show that the treatment fails. It is too small to tell a harmful effect from a very useful one.</p>
<h2>Decide What Matters Before You Look</h2>
<p>Choose the <strong>smallest effect size of interest</strong> when you plan the study. After you have seen the result, it is too easy to move the line. Useful starting points are:</p>
<ul class="bullets">
<li>the smallest change that patients, students or customers would notice or value</li>
<li>the effect at which the benefit covers the cost</li>
<li>the size of ordinary measurement error, as a lower limit</li>
<li>results of earlier, comparable studies</li>
</ul>
<p>Cohen (1988) suggested d = 0.2, 0.5 and 0.8 as small, medium and large. These labels were meant for cases with no better basis. They are not limits of practical importance.</p>
<h2>Small Effects at Large Scale</h2>
<p>A change that raises a success rate from 10% to 11% looks minor for one person. For 1,000,000 users it means 10,000 more successes. If the change costs almost nothing, it may be an excellent decision. If it has side effects, it may not be.</p>
<h2>Four Possible Conclusions</h2>
  <div class="table-wrap" tabindex="0" role="region" aria-label="Conclusions from significance and size">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>Significance and size together</caption>
      <thead><tr><th scope="col"></th><th scope="col">Large enough to matter</th><th scope="col">Too small to matter</th></tr></thead>
      <tbody>
      <tr><th scope="row">Significant</th><td>Act, after checking design and costs</td><td>Real, but probably not worth acting on</td></tr>
      <tr><th scope="row">Not significant</th><td>Promising but uncertain: plan a larger study</td><td>No evidence of a useful effect; check the interval</td></tr>
      </tbody>
    </table>
  </div>
<p>The table is a first guide. It uses only the estimate. The interval shows whether the size is really known, and that is the topic of Lesson 4.</p>
<p>A larger study means a new one, or an extension that was planned with a correction. If 20 people per group give no significant result, and you add 20 more per group and test again at 5%, the chance of a false positive is no longer 5%. It is about 8%. See <a href="/applied-statistics/common-mistakes/misinterpreting-p-values/">Misinterpreting P-values</a>.</p>
<p>See also <a href="/inference/interpretation-reporting/statistical-vs-practical-significance/">Statistical vs Practical Significance</a> in the Inference section, with an interactive comparison.</p>

<div class="summary-box">
<h2>Lesson Takeaways</h2>
<ul class="bullets">
<li>Statistical significance is about evidence, practical significance about consequences</li>
<li>With enough data, almost any nonzero effect becomes significant</li>
<li>A non-significant result from a small study is uncertain, not negative</li>
<li>Choose the smallest effect that matters before you see the data</li>
<li>General labels such as small, medium and large do not replace context</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/applied-statistics/effect-sizes/what-is-effect-size/">← Previous: What Is an Effect Size?</a>
<a class="btn" href="/applied-statistics/effect-sizes/direction-and-strength/">Next: Direction and Strength of Effects →</a>
</div>

</div>

</section>
