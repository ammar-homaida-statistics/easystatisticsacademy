---
layout: default
title: "Choosing the Wrong Statistical Test"
description: "Four test choices that change the conclusion: paired data, unequal variances, clustered data and small counts, each with worked numbers."
permalink: /applied-statistics/common-mistakes/choosing-the-wrong-statistical-test/
sidebar: false
learning_resource: true
translation_pair: mistakes-wrong-test
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {
  const KEY = "esa_continue_applied_common-mistakes_lesson_v0";
  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/common-mistakes/choosing-the-wrong-statistical-test/",
      label: "Choosing the Wrong Statistical Test",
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
      <span class="badge">Tests</span>
    </div>

    <h1>Choosing the Wrong Statistical Test</h1>
    <p><a href="/ar/applied-statistics/common-mistakes/choosing-the-wrong-statistical-test/" lang="ar" dir="rtl">اقرأ بالعربية: اختيار الاختبار الإحصائي الخاطئ</a></p>

    <p class="lead">The wrong test can hide a clear effect or announce one that does not exist.</p>
    <p class="lead">Four examples show what goes wrong, and how the design of the study points to the right test.</p>

    <div class="hero-actions">
      <a class="btn" href="/applied-statistics/common-mistakes/">← Back to Block 5</a>
      <a class="btn btn-outline" href="/applied-statistics/common-mistakes/misinterpreting-p-values/">Next: Misinterpreting P-values →</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>The Test Follows the Design</h2>
<p>Most wrong tests come from ignoring how the data were collected. Before choosing, answer four questions:</p>
<ul class="bullets">
<li>What is the outcome: a measurement, an ordered category or a yes/no result?</li>
<li>Are the groups made of different people, or are the same people measured twice?</li>
<li>Is each row an independent unit, or do rows belong to clusters such as classes or clinics?</li>
<li>Is the sample large enough for the approximation behind the test?</li>
</ul>
<h2>Mistake 1: Treating Paired Data as Independent</h2>
<p>Blood pressure is measured in 10 patients before and after a treatment:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>Systolic pressure (mmHg)</caption>
<thead><tr><th scope="col">Patient</th><th scope="col">Before</th><th scope="col">After</th><th scope="col">Difference</th></tr></thead>
<tbody>
<tr><td>1</td><td>142</td><td>136</td><td>6</td></tr>
<tr><td>2</td><td>150</td><td>147</td><td>3</td></tr>
<tr><td>3</td><td>138</td><td>135</td><td>3</td></tr>
<tr><td>4</td><td>160</td><td>152</td><td>8</td></tr>
<tr><td>5</td><td>155</td><td>151</td><td>4</td></tr>
<tr><td>6</td><td>147</td><td>143</td><td>4</td></tr>
<tr><td>7</td><td>135</td><td>133</td><td>2</td></tr>
<tr><td>8</td><td>158</td><td>150</td><td>8</td></tr>
<tr><td>9</td><td>149</td><td>146</td><td>3</td></tr>
<tr><td>10</td><td>144</td><td>139</td><td>5</td></tr>
</tbody>
</table>
</div>
<p>The mean decrease is 4.6. The two tests disagree completely:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Test</th><th scope="col">t</th><th scope="col">p-value</th></tr></thead>
<tbody>
<tr><td>Independent samples (wrong)</td><td>1.34</td><td>0.20</td></tr>
<tr><td>Paired (right)</td><td>6.87</td><td>&lt; 0.001</td></tr>
</tbody>
</table>
</div>
<p>Patients differ a lot from each other (standard deviations 8.3 and 7.1). The changes within patients differ little (standard deviation 2.1). The paired test compares each patient with himself or herself, so the differences between patients drop out. The 95% interval for the mean decrease is 3.1 to 6.1.</p>
<p>Without a control group, this shows a change, not that the treatment caused it.</p>
<h2>Mistake 2: Assuming Equal Variances</h2>
<p>The classical t-test pools the two variances. This is harmful when the variances and the group sizes both differ. Here both groups have the same true mean, so every significant result is a false positive. The nominal level is 5%.</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>False positive rate (400,000 simulated studies)</caption>
<thead><tr><th scope="col">Groups</th><th scope="col">Pooled t</th><th scope="col">Welch t</th></tr></thead>
<tbody>
<tr><td>n = 10, SD 20<br>n = 40, SD 10</td><td>18.2%</td><td>5.1%</td></tr>
<tr><td>n = 40, SD 20<br>n = 10, SD 10</td><td>0.5%</td><td>5.0%</td></tr>
</tbody>
</table>
</div>
<p>If the small group has the large variance, the pooled test finds far too many effects. In the opposite case it finds too few. Welch’s test stays close to 5% in both.</p>
<div class="example-box">
<p><strong>Better:</strong> use Welch’s t-test by default for two independent means. Do not first test the variances and then decide.</p>
</div>
<h2>Mistake 3: Ignoring Clusters</h2>
<p>A teaching method is used in 5 classes, and 5 other classes serve as controls. Each class has 20 students. The method was assigned to classes, not to students, and students in the same class resemble each other (intraclass correlation 0.1).</p>
<p>A t-test on all 200 students ignores this. When the method has no effect, it still gives p &lt; 0.05 in about 25% of studies. Comparing the 10 class means gives the correct 5%.</p>
<div class="example-box">
<p><strong>Better:</strong> analyze the unit that was assigned, or use a mixed model that contains the clusters.</p>
</div>
<h2>Mistake 4: Large-Sample Tests on Small Counts</h2>
<p>In a small trial, 7 of 10 treated patients and 2 of 10 controls recover. The chi-square test without correction gives p = 0.025. Fisher’s exact test gives p = 0.070. Two expected counts are 4.5, so the chi-square approximation is doubtful here.</p>
<p>Fisher’s test is cautious: its true false positive rate is at most 5% and often lower. Choose the test before looking at the results, not by comparing p-values.</p>
<h2>Is a Normality Test the Answer?</h2>
<p>Many guides say: test for normality first, then choose between a t-test and a rank test. This is a weak rule. With few observations the normality test rarely detects a problem. With many observations it detects deviations that do not matter for a mean. Look at a plot, think about the outcome and the sample size, and decide in advance.</p>
<p>A rank test also answers a different question. In general it does not compare means or medians.</p>
<h2>A Short Guide</h2>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Situation</th><th scope="col">First choice</th></tr></thead>
<tbody>
<tr><td>Two independent means</td><td>Welch’s t-test</td></tr>
<tr><td>Two measurements per person</td><td>Paired t-test</td></tr>
<tr><td>Three or more independent means</td><td>ANOVA, or Welch’s ANOVA</td></tr>
<tr><td>Two proportions, small counts</td><td>Fisher’s exact test</td></tr>
<tr><td>Clusters or many repeated measurements</td><td>Mixed model or cluster summaries</td></tr>
</tbody>
</table>
</div>
<p>The full path is in <a href="/applied-statistics/method-selection/decision-framework/">Decision Framework</a>. You can try the numbers in <a href="/inference/classical-tests/paired-t-test/">Paired t-Test</a> and <a href="/inference/classical-tests/two-sample-t-test-independent/">Two-Sample t-Test</a>.</p>

<div class="summary-box">
<h2>Lesson Takeaways</h2>
<ul class="bullets">
<li>The design decides the test, not the software menu</li>
<li>Paired data need a paired analysis</li>
<li>Welch’s test is the safer default for two independent means</li>
<li>Ignoring clusters produces many false positives</li>
<li>Choose the test before seeing the results</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/applied-statistics/common-mistakes/">← Back to Block 5</a>
<a class="btn" href="/applied-statistics/common-mistakes/misinterpreting-p-values/">Next: Misinterpreting P-values →</a>
</div>

</div>

</section>
