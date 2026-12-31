---
layout: default
title: "Descriptive Statistics: Printable Summary"
description: "Descriptive statistics on a short sheet to print: which numbers and graphs fit which data, nine measures with one checked example, shape, common mistakes and R code."
permalink: /descriptive/summary/
sidebar: false
learning_resource: true
translation_pair: descriptive-summary
---
<style>
#esa-print-summary[hidden]{display:none}
.esa-ds-table :is(th,td){text-align:center!important}
.esa-ds-table :is(.esa-ds-f,th){white-space:nowrap}
@media print{@page{size:A4;margin:8mm 12mm}.esa-lesson-toc,noscript{display:none!important}.hero-card{padding:6px 12px!important}main{font-size:9.5pt!important;line-height:1.35!important}.lead{font-size:10pt!important}.esa-ds-table :is(th,td){padding:2px 6px!important}main li{margin:0!important}.esa-ds-cards{display:grid!important;grid-template-columns:1fr 1fr!important;gap:8px!important}.esa-ds-cards .card{break-inside:avoid;padding:8px!important}.esa-ds-cards .esa-math-ltr{overflow:visible!important}mjx-container[display]{margin:.1em 0!important}.hero-card a[lang]{display:none!important}main h1{font-size:18pt!important;margin:0!important}main h2{font-size:13pt!important}main pre,main pre code{line-height:1.25!important}main section.section{margin:0 0 .25em!important}.lesson-nav,.badge-row{display:none!important}main p,main ul,main h2,main h3{margin-top:.35em!important;margin-bottom:.35em!important}main section{padding:0!important;margin:0 0 .6em!important}main .table-wrap,main pre{break-inside:avoid}main h2{break-after:avoid}main pre,main pre code{background:#fff!important;color:#111!important}main pre{border:1px solid #999!important;padding:6px!important;margin:.3em 0!important}}
</style>
<section class="hero hero-lesson">
  <div class="hero-card">
    <div class="badge-row"><span class="badge">Descriptive Statistics</span> <span class="badge">Summary</span></div>
    <h1>Descriptive Statistics: Summary</h1>
    <p><a href="/ar/descriptive/summary/" lang="ar" dir="rtl">اقرأ بالعربية: ملخص الإحصاء الوصفي</a></p>
    <p class="lead">The right numbers and graphs for each type of data, nine measures with one example, and the usual mistakes. For review after the lessons, or to print.</p>
    <div class="hero-actions">
      <button type="button" class="btn" id="esa-print-summary" hidden>Print this summary</button>
      <a class="btn btn-outline" href="/descriptive/">All blocks of Descriptive Statistics</a>
    </div>
    <noscript><p class="muted-mini">To print, use the print command of your browser.</p></noscript>
  </div>
</section>

<section class="section">
  <h2>Before you calculate</h2>
<ol class="bullets">
  <li>What is one row? A person, a visit, a machine? See <a href="/descriptive/data-variables/units-observations-and-variables/">units and observations</a>.</li>
  <li>Which <a href="/descriptive/data-variables/measurement-scales/">scale</a> does the variable have? Numbers can be mere labels.</li>
  <li>How many values are <a href="/descriptive/tabular-summaries/handling-missing-values/">missing</a>, and why? Always report n.</li>
  <li>Draw first. A graph shows two groups, gaps and typing errors that a mean hides.</li>
</ol>
</section>

<section class="section">
  <h2>Choose by the type of data</h2>
<div class="table-wrap"><table class="esa-ds-table" style="white-space:normal"><caption>Summaries and graphs for each type of data</caption><thead><tr><th scope="col">Data</th><th scope="col">Numbers</th><th scope="col">Graph</th></tr></thead><tbody><tr><th scope="row"><a href="/descriptive/data-variables/nominal-vs-ordinal/">Nominal</a></th><td>counts and percentages, mode</td><td><a href="/descriptive/visualization/bar-charts/">bar chart</a></td></tr><tr><th scope="row"><a href="/descriptive/center/center-for-ordinal-data/">Ordinal</a></th><td>percentages in order, median category</td><td>bar chart in the order of the categories</td></tr><tr><th scope="row">Numerical, roughly symmetric</th><td>mean and SD</td><td><a href="/descriptive/visualization/histograms/">histogram</a></td></tr><tr><th scope="row"><a href="/descriptive/shape/skewness-and-center-choice/">Numerical, skewed</a></th><td>median and quartiles; the mean if totals matter</td><td>histogram or <a href="/descriptive/visualization/boxplots/">boxplot</a></td></tr><tr><th scope="row">Numerical in several groups</th><td>the same numbers for each group</td><td>side-by-side boxplots</td></tr><tr><th scope="row">Two categorical variables</th><td><a href="/descriptive/tabular-summaries/choosing-the-right-percentage/">percentages within each group</a></td><td>grouped bar chart</td></tr><tr><th scope="row">Two numerical variables</th><td>correlation, only if the pattern is straight</td><td><a href="/descriptive/visualization/scatterplots/">scatterplot</a></td></tr></tbody></table></div>
</section>

<section class="section">
  <h2>The measures with one example</h2>
<p>Nine delivery times in minutes: 2, 4, 4, 5, 6, 7, 8, 9, 27. The last column shows what happens if the 27 is left out.</p>
<div class="table-wrap"><table class="esa-ds-table" style="white-space:normal"><caption>Center and spread of the nine times</caption><thead><tr><th scope="col">Measure</th><th scope="col">How</th><th scope="col">Result</th><th scope="col">Without 27</th></tr></thead><tbody><tr><th scope="row"><a href="/descriptive/center/arithmetic-mean/">Mean</a></th><td>Σx/n = 72/9</td><td>8</td><td>5.6</td></tr><tr><th scope="row"><a href="/descriptive/center/median/">Median</a></th><td>middle value of the ordered data</td><td>6</td><td>5.5</td></tr><tr><th scope="row"><a href="/descriptive/center/mode/">Mode</a></th><td>most frequent value</td><td>4</td><td>4</td></tr><tr><th scope="row"><a href="/descriptive/center/trimmed-mean/">Trimmed mean</a></th><td>without the smallest and the largest value: 43/7</td><td>6.1</td><td>5.7</td></tr><tr><th scope="row"><a href="/descriptive/spread/range/">Range</a></th><td>27 − 2</td><td>25</td><td>7</td></tr><tr><th scope="row"><a href="/descriptive/spread/interquartile-range/">IQR</a></th><td>Q3 − Q1 = 8.5 − 4</td><td>4.5</td><td>3.5</td></tr><tr><th scope="row"><a href="/descriptive/spread/variance/">Variance</a></th><td>Σ(x − x̄)²/(n − 1) = 444/8</td><td>55.5</td><td>5.4</td></tr><tr><th scope="row"><a href="/descriptive/spread/standard-deviation/">SD</a></th><td>√55.5</td><td>7.4</td><td>2.3</td></tr><tr><th scope="row"><a href="/descriptive/spread/coefficient-of-variation/">CV</a></th><td>7.45/8</td><td>93%</td><td>41%</td></tr></tbody></table></div>
<p>One value of nine more than triples the SD, while the median moves by 0.5. Do not delete the 27 for that reason: find out what happened and report it. Quartiles here are the medians of the two halves; other rules give slightly different values.</p>
</section>

<section class="section">
  <h2>Shape and unusual values</h2>
<ul class="bullets">
  <li><strong><a href="/descriptive/shape/symmetry-and-skewness/">Skewness</a>:</strong> here the long tail is on the right, and the mean (8) is above the median (6). The gap is a clue, not proof.</li>
  <li><strong><a href="/descriptive/visualization/boxplots/">Boxplot rule</a>:</strong> values above Q3 + 1.5 × IQR = 8.5 + 6.75 = 15.25 are drawn as points, so 27 is flagged. A flag is a question, not an error. In normal samples of 100, about half have at least one.</li>
  <li><strong><a href="/descriptive/shape/z-scores/">z-score</a>:</strong> (27 − 8)/7.45 = 2.55. With n = 9 no z-score can exceed (n − 1)/√n = 2.67, so the rule “above 3” can never find an outlier here.</li>
  <li><strong><a href="/descriptive/shape/empirical-rule/">68–95–99.7 rule</a>:</strong> for nearly normal data only.</li>
</ul>
</section>

<section class="section">
  <h2>Common mistakes</h2>
<ul class="bullets">
  <li><strong>“Average” without a name:</strong> write mean or median, with the unit, a measure of spread and n.</li>
  <li><strong>“8 ± 7.4”:</strong> the reader cannot know whether 7.4 is an SD, a standard error or a margin. Write 8 (SD 7.4).</li>
  <li><strong>Percentages without the base:</strong> 50% of 4 is not 50% of 400.</li>
  <li><strong>The wrong direction in a table:</strong> the share of smokers among patients is not the share of patients among smokers.</li>
  <li><strong><a href="/descriptive/visualization/misleading-graphs/">Bars that do not start at zero</a>:</strong> their lengths then no longer show the ratio.</li>
  <li><strong><a href="/descriptive/reporting/association-not-causation/">A difference read as an effect</a>:</strong> a description shows what is there, not why.</li>
</ul>
</section>

<section class="section">
  <h2>In R</h2>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="R code">
<pre><code>x &lt;- c(2, 4, 4, 5, 6, 7, 8, 9, 27)
mean(x)               # 8
median(x)             # 6
mean(x, trim = 0.12)  # 6.142857
sd(x)                 # 7.449832
IQR(x)                # 4
boxplot.stats(x)$out  # 27
hist(x)</code></pre>
</div>
<p>R uses another quartile rule by default, so its IQR is 4, not 4.5. Use <code>na.rm = TRUE</code> if values are missing, and report how many.</p>
</section>

<section class="section section-slim">
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/descriptive/">← All blocks of Descriptive Statistics</a>
    <a class="btn" href="/probability/">Next: Probability →</a>
  </div>
</section>

<script>
(function(){"use strict";const b=document.getElementById("esa-print-summary");if(!b)return;b.hidden=false;b.addEventListener("click",()=>window.print());})();
</script>
