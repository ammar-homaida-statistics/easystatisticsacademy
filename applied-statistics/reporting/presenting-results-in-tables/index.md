---
layout: default
title: "Presenting Results in Tables"
description: "Build tables that can be read without the text: a clear title, units, denominators, missing values and aligned decimals. Includes a baseline and a regression table."
permalink: /applied-statistics/reporting/presenting-results-in-tables/
sidebar: false
learning_resource: true
translation_pair: presenting-results-in-tables
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {
  const KEY = "esa_continue_applied_reporting_lesson_v0";
  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/reporting/presenting-results-in-tables/",
      label: "Presenting Results in Tables",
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
      <span class="badge">Tables</span>
    </div>

    <h1>Presenting Results in Tables</h1>
    <p><a href="/ar/applied-statistics/reporting/presenting-results-in-tables/" lang="ar" dir="rtl">اقرأ بالعربية: عرض النتائج في الجداول</a></p>

    <p class="lead">A table is the right choice when readers need exact values.</p>
    <p class="lead">A good table can be understood without reading the text around it.</p>

    <div class="hero-actions">
      <a class="btn" href="/applied-statistics/reporting/writing-statistical-statements/">← Previous Lesson</a>
      <a class="btn btn-outline" href="/applied-statistics/reporting/presenting-results-in-figures/">Next: Presenting Results in Figures →</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>Text, Table or Figure?</h2>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Choose</th><th scope="col">When</th></tr></thead>
<tbody>
<tr><td>Text</td><td>One to three numbers</td></tr>
<tr><td>Table</td><td>Many exact values, or several measures for each group</td></tr>
<tr><td>Figure</td><td>A pattern, a trend or the shape of the data</td></tr>
</tbody>
</table>
</div>
<p>Do not show the same numbers in a table and in a figure. In the text, mention the main result instead of repeating every cell.</p>
<h2>A Table with Problems</h2>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>Table 1. Results</caption>
<thead><tr><th scope="col">Variable</th><th scope="col">New</th><th scope="col">Standard</th><th scope="col">P</th></tr></thead>
<tbody>
<tr><td>Age</td><td>20.4±1.9</td><td>20.13±2.2</td><td>NS</td></tr>
<tr><td>Female</td><td>56</td><td>58.3</td><td>0.8</td></tr>
<tr><td>Passed</td><td>82</td><td>62.5</td><td>0.03</td></tr>
</tbody>
</table>
</div>
<ul class="bullets">
<li>The title does not say who was studied</li>
<li>“±” is not explained</li>
<li>The units are missing: are 56 and 82 counts or percentages?</li>
<li>The number of students in each group is missing</li>
<li>Decimals differ within the same row</li>
<li>“NS” hides a p-value</li>
</ul>
<h2>The Same Table, Improved</h2>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>Table 1. Students who took the final exam, by teaching method</caption>
<thead><tr><th scope="col">Characteristic</th><th scope="col">New method (n = 50)</th><th scope="col">Standard (n = 48)</th></tr></thead>
<tbody>
<tr><td>Age in years, mean (SD)</td><td>20.4 (1.9)</td><td>20.1 (2.2)</td></tr>
<tr><td>Female, n (%)</td><td>28 (56%)</td><td>28 (58%)</td></tr>
<tr><td>Passed the exam, n (%)</td><td>41 (82%)</td><td>30 (63%)</td></tr>
</tbody>
</table>
</div>
<p><small>SD: standard deviation. Two students in the standard group missed the exam and are not included.</small></p>
<p>A reader can now check every percentage: 28/50 = 56%, 28/48 = 58%, 41/50 = 82% and 30/48 = 62.5%, which rounds to 63%.</p>
<h2>Rules for Readable Tables</h2>
<ul class="bullets">
<li>Say in the title what is shown, for whom and, if it matters, when</li>
<li>Put the unit in the row or column heading, not in every cell</li>
<li>Give counts with percentages, and make the denominator clear</li>
<li>Compare across columns: values that should be compared belong side by side</li>
<li>Use the same number of decimals within a row</li>
<li>Report missing values instead of leaving a cell empty</li>
<li>Explain abbreviations and symbols in a note</li>
</ul>
<h2>Percentages That Do Not Add Up to 100</h2>
<p>Three equal groups give 33.3% + 33.3% + 33.3% = 99.9%. Add the note “Percentages may not add up to 100% because of rounding”. Do not change a value to force the total.</p>
<p>If people could choose several answers, the total can be far above 100%. Say that in the note too.</p>
<h2>Do Not Test Baseline Differences in a Randomized Study</h2>
<p>Many tables compare the groups at the start with p-values. When assignment was random, every baseline difference arose by chance, so the test asks a question whose answer is already known. With 20 independent characteristics, one “significant” difference is expected at the 5% level even when everything was done correctly.</p>
<p>Judge a difference by its size and by how strongly the characteristic is related to the outcome. Choose the variables for adjustment before the analysis.</p>
<h2>A Regression Table</h2>
<p>An invented model for the exam score, with 98 students:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>Table 2. Linear regression for the exam score (0 to 100)</caption>
<thead><tr><th scope="col">Predictor</th><th scope="col">Difference in score (95% CI)</th><th scope="col">p</th></tr></thead>
<tbody>
<tr><td>New method (reference: standard)</td><td>4.8 (0.9 to 8.7)</td><td>0.016</td></tr>
<tr><td>Previous grade, per 10 points</td><td>3.9 (1.8 to 6.0)</td><td>&lt; 0.001</td></tr>
<tr><td>Female (reference: male)</td><td>0.7 (−3.2 to 4.6)</td><td>0.72</td></tr>
</tbody>
</table>
</div>
<p><small>All three predictors are in the same model.</small></p>
<p>The table names the outcome, the reference categories, the unit of each predictor and the variables in the model. Without the reference category, a coefficient for a group cannot be interpreted.</p>
<p>See also <a href="/descriptive/reporting/reporting-tables-properly/">Reporting Tables Properly</a> and <a href="/applied-statistics/common-mistakes/multiple-comparisons-problem/">Multiple Comparisons Problem</a>.</p>

<div class="summary-box">
<h2>Lesson Takeaways</h2>
<ul class="bullets">
<li>Use a table when exact values matter</li>
<li>The title, units and n make a table self-contained</li>
<li>Show counts together with percentages</li>
<li>Do not test baseline differences after random assignment</li>
<li>Name reference categories and units in regression tables</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/applied-statistics/reporting/writing-statistical-statements/">← Previous: Writing Statistical Statements</a>
<a class="btn" href="/applied-statistics/reporting/presenting-results-in-figures/">Next: Presenting Results in Figures →</a>
</div>

</div>

</section>
