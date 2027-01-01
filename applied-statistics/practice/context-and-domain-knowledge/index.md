---
layout: default
title: "Context and Domain Knowledge"
description: "How subject knowledge enters an analysis before, during and after the calculation, why the same number means different things, and how to avoid wishful reading."
permalink: /applied-statistics/practice/context-and-domain-knowledge/
sidebar: false
learning_resource: true
translation_pair: context-and-domain-knowledge
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {
  const KEY = "esa_continue_applied_practice_lesson_v0";
  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/practice/context-and-domain-knowledge/",
      label: "Context and Domain Knowledge",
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
      <span class="badge">Context</span>
    </div>

    <h1>Context and Domain Knowledge</h1>
    <p><a href="/ar/applied-statistics/practice/context-and-domain-knowledge/" lang="ar" dir="rtl">اقرأ بالعربية: السياق والمعرفة بالمجال</a></p>

    <p class="lead">The same number can be good news in one setting and useless in another. The calculation does not know the setting.</p>
    <p class="lead">Domain knowledge supplies it. It also needs rules, so that it does not become a way to explain any result.</p>

    <div class="hero-actions">
      <a class="btn" href="/applied-statistics/practice/understanding-limitations/">← Previous Lesson</a>
      <a class="btn btn-outline" href="/applied-statistics/">Applied Statistics Home →</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>One Test, Two Settings</h2>
<p>A test finds 90% of the cases (sensitivity) and is negative in 90% of the people without the condition (specificity). A person tests positive. How likely is the condition?</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="The same test in two settings">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Setting</th><th scope="col">Share with the condition</th><th scope="col">Probability after a positive test</th></tr></thead>
<tbody>
<tr><td>General screening</td><td>1%</td><td>8%</td></tr>
<tr><td>Specialist clinic</td><td>30%</td><td>79%</td></tr>
</tbody>
</table>
</div>
<p>The test is the same, and we assume that it has the same sensitivity and specificity in both settings. In practice they can differ, for example because a clinic sees more advanced cases, which are easier to detect.</p>
<p>In screening, most positive results are false alarms, because very few people have the condition. The data of the test cannot show this. Someone has to know the setting. See <a href="/probability/conditional/bayes-theorem/">Bayes’ Theorem</a> for the calculation.</p>
<h2>One Effect, Two Populations</h2>
<p>A program reduces a risk by a quarter. We assume that this relative effect is the same everywhere:</p>
<div class="table-wrap" tabindex="0" role="region" aria-label="The same relative effect in two populations">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Population</th><th scope="col">Risk without</th><th scope="col">Risk with</th><th scope="col">Fewer cases per 1,000</th></tr></thead>
<tbody>
<tr><td>High risk</td><td>20%</td><td>15%</td><td>50</td></tr>
<tr><td>Low risk</td><td>2%</td><td>1.5%</td><td>5</td></tr>
</tbody>
</table>
</div>
<p>A decision for the second group cannot use the number 50 from the first. Whether the relative effect really carries over is again a question of subject knowledge.</p>
<h2>Where Knowledge Enters</h2>
<div class="table-wrap" tabindex="0" role="region" aria-label="Domain knowledge before, during and after the analysis">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Stage</th><th scope="col">What it contributes</th></tr></thead>
<tbody>
<tr><td>Before</td><td>A useful question, the right outcome, common causes to measure, the smallest important difference</td></tr>
<tr><td>During</td><td>Impossible or doubtful values, sensible units and groups, a plausible form of the model</td></tr>
<tr><td>After</td><td>Whether the size is believable, what else could explain it, where it applies</td></tr>
</tbody>
</table>
</div>
<h2>Knowledge About the Data</h2>
<div class="example-box">
<p>A data set of adults contains a height of 17.2 cm. A program accepts it. Someone who knows the data sees a misplaced decimal point, and checks the original record.</p>
<p>In a sales table, the value 999 appears 40 times. It is a code for “unknown”, not a price.</p>
</div>
<p>Correct such values from the source, not from a guess, and report what was changed.</p>
<h2>Knowledge About Causes</h2>
<p>The data alone rarely show which variables to adjust for. A common cause of exposure and outcome should be adjusted for. A variable on the path between them should not, if the total effect is the question. To tell them apart, we have to know how the process works. The lesson <a href="/modeling/multiple-regression/confounding/">Confounding</a> gives examples.</p>
<h2>Is the Size Believable?</h2>
<p>A result that is much larger than anything known deserves a second look before it is celebrated. In a small study, the estimates that reach significance tend to be too large. Check the data, then the analysis, then look for a repetition.</p>
<p>In the lab of <a href="/applied-statistics/practice/decisions-under-uncertainty/">Decisions Under Uncertainty</a>, the skeptical option does this with numbers: it combines the estimate of 5.1 points with the experience that most effects are near 0, and gives 4.0.</p>
<h2>When Knowledge Misleads</h2>
<ul class="bullets">
<li><strong>A story for every result:</strong> if the expert can explain both an increase and a decrease, the explanation has no value</li>
<li><strong>Expected results are checked less:</strong> apply the same checks to welcome and unwelcome results</li>
<li><strong>Authority replaces evidence:</strong> ask what observation would change the expert’s mind</li>
</ul>
<p>A simple protection: write down the expected direction, the range of believable sizes and the planned adjustments before you see the results.</p>
<h2>Working Together</h2>
<div class="table-wrap" tabindex="0" role="region" aria-label="Questions between analyst and subject expert">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">The analyst asks</th><th scope="col">The subject expert asks</th></tr></thead>
<tbody>
<tr><td>What would be a meaningful difference?</td><td>How sure are we?</td></tr>
<tr><td>How were these values recorded?</td><td>What could the data not show?</td></tr>
<tr><td>What else affects the outcome?</td><td>Would another analysis give the same answer?</td></tr>
</tbody>
</table>
</div>
<h2>A Final Checklist for Applied Statistics</h2>
<ol>
<li>Is the question clear, and does it lead to a decision?</li>
<li>Does the design fit the question?</li>
<li>Were the data checked and the assumptions examined?</li>
<li>Are the effect, its unit and its interval reported?</li>
<li>Is the size important for the people concerned?</li>
<li>Which limitation could change the conclusion?</li>
<li>What will be checked after the decision?</li>
</ol>
<p>This lesson completes Applied Statistics. To build models of your own, continue with <a href="/modeling/">Modeling</a>.</p>

<div class="summary-box">
<h2>Lesson Takeaways</h2>
<ul class="bullets">
<li>The same number can lead to different conclusions in different settings</li>
<li>Subject knowledge is needed before, during and after the analysis</li>
<li>Adjustment for other variables needs knowledge of the causes</li>
<li>Write down expectations before you see the results</li>
<li>Check welcome results as carefully as unwelcome ones</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/applied-statistics/practice/understanding-limitations/">← Previous: Understanding Limitations</a>
<a class="btn" href="/applied-statistics/">Applied Statistics Home →</a>
</div>

</div>

</section>
