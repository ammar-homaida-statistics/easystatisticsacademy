---
layout: default
title: "Presenting Results in Figures"
description: "Choose a figure by its message, show the data in small samples, label error bars, and read overlapping confidence intervals correctly. Includes an accessibility check."
permalink: /applied-statistics/reporting/presenting-results-in-figures/
sidebar: false
learning_resource: true
translation_pair: presenting-results-in-figures
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {
  const KEY = "esa_continue_applied_reporting_lesson_v0";
  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/reporting/presenting-results-in-figures/",
      label: "Presenting Results in Figures",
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
      <span class="badge">Figures</span>
    </div>

    <h1>Presenting Results in Figures</h1>
    <p><a href="/ar/applied-statistics/reporting/presenting-results-in-figures/" lang="ar" dir="rtl">اقرأ بالعربية: عرض النتائج في الأشكال</a></p>

    <p class="lead">A figure should show one message quickly and honestly.</p>
    <p class="lead">This lesson covers the choice of figure, error bars, overlapping intervals and captions.</p>

    <div class="hero-actions">
      <a class="btn" href="/applied-statistics/reporting/presenting-results-in-tables/">← Previous Lesson</a>
      <a class="btn btn-outline" href="/applied-statistics/reporting/reporting-effect-sizes-and-confidence-intervals/">Next: Reporting Effect Sizes and Confidence Intervals →</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>Start with the Message</h2>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Message</th><th scope="col">Suitable figure</th></tr></thead>
<tbody>
<tr><td>How values are distributed</td><td>Histogram, boxplot, dot plot</td></tr>
<tr><td>Difference between groups</td><td>Dots with means and intervals</td></tr>
<tr><td>Relationship of two measurements</td><td>Scatterplot</td></tr>
<tr><td>Change over time</td><td>Line chart</td></tr>
<tr><td>Counts or shares</td><td>Bar chart starting at 0</td></tr>
</tbody>
</table>
</div>
<p>People compare positions on a common scale more accurately than angles or areas (Cleveland and McGill, 1984). This is why dots and bars are usually easier to compare than slices of a pie.</p>
<h2>Show the Data When the Sample Is Small</h2>
<p>Three groups of eight measurements have the same mean and the same standard deviation:</p>
<figure style="margin:0;max-width:520px">
<svg viewBox="0 0 360 220" role="img" aria-label="Eight values in each of three groups. Group A is spread evenly, group B has two clusters, group C has seven low values and one high value of 74. All three means are 50." style="width:100%;height:auto"><line x1="34" x2="350" y1="190.0" y2="190.0" stroke="#cbd5e1" stroke-width="1"/><text x="28" y="194.0" text-anchor="end" font-size="12" fill="currentColor">30</text><line x1="34" x2="350" y1="156.0" y2="156.0" stroke="#cbd5e1" stroke-width="1"/><text x="28" y="160.0" text-anchor="end" font-size="12" fill="currentColor">40</text><line x1="34" x2="350" y1="122.0" y2="122.0" stroke="#cbd5e1" stroke-width="1"/><text x="28" y="126.0" text-anchor="end" font-size="12" fill="currentColor">50</text><line x1="34" x2="350" y1="88.0" y2="88.0" stroke="#cbd5e1" stroke-width="1"/><text x="28" y="92.0" text-anchor="end" font-size="12" fill="currentColor">60</text><line x1="34" x2="350" y1="54.0" y2="54.0" stroke="#cbd5e1" stroke-width="1"/><text x="28" y="58.0" text-anchor="end" font-size="12" fill="currentColor">70</text><line x1="34" x2="350" y1="20.0" y2="20.0" stroke="#cbd5e1" stroke-width="1"/><text x="28" y="24.0" text-anchor="end" font-size="12" fill="currentColor">80</text><line x1="64" x2="116" y1="122.0" y2="122.0" stroke="#b45309" stroke-width="2.5"/><circle cx="90" cy="169.6" r="4.5" fill="#1d4ed8"/><circle cx="90" cy="152.6" r="4.5" fill="#1d4ed8"/><circle cx="90" cy="149.2" r="4.5" fill="#1d4ed8"/><circle cx="90" cy="132.2" r="4.5" fill="#1d4ed8"/><circle cx="90" cy="111.8" r="4.5" fill="#1d4ed8"/><circle cx="90" cy="94.8" r="4.5" fill="#1d4ed8"/><circle cx="90" cy="91.4" r="4.5" fill="#1d4ed8"/><circle cx="90" cy="74.4" r="4.5" fill="#1d4ed8"/><text x="90" y="212" text-anchor="middle" font-size="13" fill="currentColor">Group A</text><line x1="164" x2="216" y1="122.0" y2="122.0" stroke="#b45309" stroke-width="2.5"/><circle cx="190" cy="162.8" r="4.5" fill="#1d4ed8"/><circle cx="190" cy="159.4" r="4.5" fill="#1d4ed8"/><circle cx="190" cy="145.8" r="4.5" fill="#1d4ed8"/><circle cx="190" cy="142.4" r="4.5" fill="#1d4ed8"/><circle cx="190" cy="101.6" r="4.5" fill="#1d4ed8"/><circle cx="190" cy="98.2" r="4.5" fill="#1d4ed8"/><circle cx="190" cy="84.6" r="4.5" fill="#1d4ed8"/><circle cx="190" cy="81.2" r="4.5" fill="#1d4ed8"/><text x="190" y="212" text-anchor="middle" font-size="13" fill="currentColor">Group B</text><line x1="264" x2="316" y1="122.0" y2="122.0" stroke="#b45309" stroke-width="2.5"/><circle cx="290" cy="149.2" r="4.5" fill="#1d4ed8"/><circle cx="290" cy="142.4" r="4.5" fill="#1d4ed8"/><circle cx="284" cy="132.2" r="4.5" fill="#1d4ed8"/><circle cx="296" cy="132.2" r="4.5" fill="#1d4ed8"/><circle cx="290" cy="128.8" r="4.5" fill="#1d4ed8"/><circle cx="284" cy="125.4" r="4.5" fill="#1d4ed8"/><circle cx="296" cy="125.4" r="4.5" fill="#1d4ed8"/><circle cx="290" cy="40.4" r="4.5" fill="#1d4ed8"/><text x="290" y="212" text-anchor="middle" font-size="13" fill="currentColor">Group C</text></svg>
<figcaption>Each dot is one measurement (n = 8 per group). Line: mean. All three groups have mean 50.0 and SD 10.0.</figcaption>
</figure>
<p>A bar chart with error bars would draw three identical bars. The dots show an even spread in A, two clusters in B and one unusual value in C.</p>
<p>A review of physiology journals found that most papers used bar or line graphs for continuous data, and that such graphs can hide very different distributions (Weissgerber et al., 2015).</p>
<h2>Say What the Error Bars Show</h2>
<p>For the new teaching method, with SD 9.8 and n = 50, three common error bars have very different lengths:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Error bar</th><th scope="col">Half-length</th><th scope="col">What it describes</th></tr></thead>
<tbody>
<tr><td>SD</td><td>9.8</td><td>How much students differ</td></tr>
<tr><td>SE</td><td>1.4</td><td>Precision of the mean</td></tr>
<tr><td>95% CI</td><td>2.8</td><td>Range of plausible means</td></tr>
</tbody>
</table>
</div>
<p>A figure without this information cannot be interpreted. Write in the caption: “Error bars: 95% confidence intervals” (Cumming, Fidler and Vaux, 2007).</p>
<h2>Overlapping Intervals Can Mislead</h2>
<p>Two independent means are 10 and 13, each with a standard error of 1. The 95% intervals are 8.0 to 12.0 and 11.0 to 15.0. They overlap, and many readers conclude that there is no significant difference.</p>
<p>The standard error of the difference is √(1 + 1) = 1.41. So z = 3/1.41 = 2.12 and p = 0.034.</p>
<div class="example-box">
<p><strong>Better:</strong> if the message is the difference, plot the difference with its own interval: 3.0 (95% CI 0.2 to 5.8).</p>
</div>
<p>The opposite reading is safe: if two such 95% intervals do not overlap, the difference is significant at the 5% level. For paired data, both intervals ignore the pairing, so plot the differences within pairs.</p>
<h2>Axes</h2>
<ul class="bullets">
<li>Bars show values by their length, so their axis must start at 0</li>
<li>Dots and lines may start elsewhere, but the axis must be labeled clearly</li>
<li>Use the same scale in panels that readers will compare</li>
<li>Name the variable and its unit on each axis</li>
<li>State it when an axis is logarithmic</li>
</ul>
<h2>Readable for Everyone</h2>
<ul class="bullets">
<li>Do not use color as the only difference: add shapes, line types or direct labels</li>
<li>Check the contrast and the size of the text at the final size</li>
<li>Add a text alternative that states the message of the figure</li>
<li>Avoid 3-D effects, because they distort lengths</li>
</ul>
<h2>A Complete Caption</h2>
<div class="example-box">
<p>“Figure 1. Exam scores by teaching method. Dots: individual students (n = 50 and n = 48). Lines: means. Error bars: 95% confidence intervals.”</p>
</div>
<p>References:</p>
<ul class="bullets">
<li>Cleveland, W. S., &amp; McGill, R. (1984). Graphical perception: theory, experimentation, and application to the development of graphical methods. <em>Journal of the American Statistical Association</em>, 79(387), 531–554.</li>
<li>Cumming, G., Fidler, F., &amp; Vaux, D. L. (2007). Error bars in experimental biology. <em>The Journal of Cell Biology</em>, 177(1), 7–11.</li>
<li>Weissgerber, T. L., Milic, N. M., Winham, S. J., &amp; Garovic, V. D. (2015). Beyond bar and line graphs: time for a new data presentation paradigm. <em>PLOS Biology</em>, 13(4), e1002128.</li>
</ul>
<p>See also <a href="/descriptive/reporting/reporting-graphs-properly/">Reporting Graphs Properly</a>.</p>

<div class="summary-box">
<h2>Lesson Takeaways</h2>
<ul class="bullets">
<li>Choose the figure from the message</li>
<li>Show individual values in small samples</li>
<li>Always say what the error bars show</li>
<li>Overlapping 95% intervals do not mean “no significant difference”</li>
<li>Color must not be the only way to tell groups apart</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/applied-statistics/reporting/presenting-results-in-tables/">← Previous: Presenting Results in Tables</a>
<a class="btn" href="/applied-statistics/reporting/reporting-effect-sizes-and-confidence-intervals/">Next: Reporting Effect Sizes and Confidence Intervals →</a>
</div>

</div>

</section>
