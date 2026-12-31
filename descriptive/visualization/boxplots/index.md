---
layout: default
title: Boxplots
seo_title: "Boxplots: How to Read Quartiles and Outliers"
description: Learn how boxplots summarize distributions using the five-number summary and help identify spread, skewness, and outliers.
permalink: /descriptive/visualization/boxplots/
sidebar: false
learning_resource: true
translation_pair: vis-boxplots
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_descriptive_visualization_lesson_v0";

  try {
  localStorage.setItem(KEY, JSON.stringify({
    url: "/descriptive/visualization/boxplots/",
    label: "Boxplots",
    ts: Date.now()
  }));
  } catch (_) {
    // A blocked browser storage API must not interrupt this lesson.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Descriptive Statistics</span>
      <span class="badge">Block 3</span>
      <span class="badge">Visualization</span>
      <span class="badge">Numerical Data</span>
    </div>

    <h1>Boxplots</h1>
{% include lab-noscript.html %}
    <p><a href="/ar/descriptive/visualization/boxplots/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">
      Histograms show the overall shape of a distribution.
    </p>

    <p class="lead">
      Boxplots provide a compact summary of a distribution using only a few key numbers.
      They are especially useful for comparing groups,
      detecting outliers,
      and understanding the spread of data.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/descriptive/visualization/density-curves/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/descriptive/visualization/scatterplots/">
         Next: Scatterplots →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section class="section">

  <div class="content-narrow">

    <h2>What Is a Boxplot?</h2>

    <p>
      A <strong>boxplot</strong>
      (also called a box-and-whisker plot)
      is a graphical summary of a numerical distribution.
    </p>

    <p>
      Rather than displaying every observation,
      it summarizes the data using key descriptive statistics.
    </p>

    <div class="concept-box">

      <strong>Key idea:</strong>

      <p>
        A boxplot compresses an entire distribution into a small visual summary.
      </p>

    </div>

    <div class="concept-box">

  <strong>Important insight:</strong>

  <p>
    Boxplots summarize distributions using only a few numbers,
    making them much more compact than histograms.
  </p>

</div>

<img src="{{ 'descriptive/images/boxplot-anatomy.png' | relative_url }}" width="900" height="350"
     alt="Anatomy of a boxplot"
     style="margin-top:15px; max-width:100%; height:auto;">

    <h2>The Five-Number Summary</h2>

    <p>
      Boxplots are built from the
      <strong>five-number summary</strong>.
    </p>

    <p>
      These values describe the location and spread of the data.
    </p>

    <div class="table-wrap">

      <table>
<caption>The numbers in a five-number summary</caption>

        <thead>
          <tr>
            <th scope="col">Statistic</th>
            <th scope="col">Description</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>Minimum</td>
            <td>Smallest observation</td>
          </tr>

          <tr>
            <td>Q1</td>
            <td>First quartile (25th percentile)</td>
          </tr>

          <tr>
            <td>Median</td>
            <td>50th percentile</td>
          </tr>

          <tr>
            <td>Q3</td>
            <td>Third quartile (75th percentile)</td>
          </tr>

          <tr>
            <td>Maximum</td>
            <td>Largest observation</td>
          </tr>

        </tbody>

      </table>

    </div>

    <img src="{{ 'descriptive/images/five-number-summary-boxplot.png' | relative_url }}" width="900" height="350"
     alt="Five-number summary visualized with a boxplot"
     style="margin-top:15px; max-width:100%; height:auto;">

    <h2>Understanding Quartiles</h2>

    <p>
      Quartiles divide ordered data into four parts of about equal size.
    </p>

    <ul class="bullets">

      <li>About 25% of observations fall below Q1</li>

      <li>About 50% fall below the median</li>

      <li>About 75% fall below Q3</li>

    </ul>

    <p>
      These values help describe where observations are concentrated.
    </p>

    <p>
      The shares are exact only in special cases. In a small sample they can be clearly different,
      and values equal to a quartile also change the count. The interval from Q1 to Q3
      therefore holds roughly the middle half of the data, not always exactly 50%.
    </p>

    <h2>A Numerical Example</h2>

    <p>
      Consider the ordered dataset:
    </p>

    <div class="example-box">

      <p>
        5, 7, 8, 10, 12, 13, 15, 17, 20
      </p>

    </div>

    <p>
      The five-number summary is:
    </p>

    <div class="table-wrap">

      <table>
<caption>Five-number summary of the example</caption>

        <thead>

          <tr>
            <th scope="col">Minimum</th>
            <th scope="col">Q1</th>
            <th scope="col">Median</th>
            <th scope="col">Q3</th>
            <th scope="col">Maximum</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>5</td>
            <td>7.5</td>
            <td>12</td>
            <td>16</td>
            <td>20</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      A boxplot visualizes these five values.
    </p>


    <p>
      Here 5 of the 9 values lie between Q1 and Q3, which is 56%, and 2 of the 9 lie below Q1, which is 22%.
      With nine observations no interval can hold exactly half of them.
    </p>

    <h2>Quartiles Depend on the Method</h2>

    <p>
      There is no single definition of a sample quartile. Hyndman and Fan (1996) compared the versions
      used in statistical software. For the nine values above, four common methods give two different boxes:
    </p>

    <div class="table-wrap" tabindex="0" role="region" aria-label="Quartiles and upper fence of the nine values under four methods">
      <table style="display:table;min-width:0;white-space:normal">
        <caption>Quartiles of the same nine values</caption>
        <thead><tr><th scope="col">Method</th><th scope="col">Q1</th><th scope="col">Q3</th><th scope="col">Upper fence</th></tr></thead>
        <tbody>
          <tr><th scope="row">Halves without the median</th><td>7.5</td><td>16</td><td>28.75</td></tr>
          <tr><th scope="row">Halves with the median (hinges)</th><td>8</td><td>15</td><td>25.5</td></tr>
          <tr><th scope="row">Linear interpolation</th><td>8</td><td>15</td><td>25.5</td></tr>
          <tr><th scope="row">Position (n + 1)p</th><td>7.5</td><td>16</td><td>28.75</td></tr>
        </tbody>
      </table>
    </div>

    <p>
      This lesson uses the first method, which is common in textbooks. R's <code>boxplot()</code> draws the hinges.
      Linear interpolation is the default of <code>numpy.percentile</code> in Python and of <code>quantile()</code> in R.
      The gaps between methods shrink as the sample grows, but in a small sample they can decide
      whether a value is flagged. State the method when exact quartiles matter.
    </p>

    <p><small>Reference: Hyndman, R. J., &amp; Fan, Y. (1996). Sample quantiles in statistical packages. <em>The American Statistician</em>, 50(4), 361–365.</small></p>

    <section class="example-box" id="esa-boxplot-lab" aria-labelledby="esa-boxplot-title">
      <h2 id="esa-boxplot-title">Interactive Boxplot and Outlier Explorer</h2>
      <p>Enter 4 to 60 numerical observations separated by commas, spaces or line breaks.
         By default, quartiles use the <strong>median of each half, excluding the overall median for odd n</strong>.
         Whiskers reach the most extreme observations inside the 1.5 × IQR fences;
         flagged values are plotted individually.</p>
      <label for="esa-boxplot-data"><strong>Observed data</strong></label>
      <textarea id="esa-boxplot-data" rows="3" style="box-sizing:border-box;width:100%;max-width:590px;font:inherit"
                spellcheck="false">5, 7, 8, 10, 12, 13, 15, 17, 20</textarea>
      <p><label for="esa-boxplot-method"><strong>Quartile method</strong></label><br>
        <select id="esa-boxplot-method" style="width:100%;max-width:340px;font:inherit">
          <option value="halves" selected>Halves without the median</option>
          <option value="hinges">Halves with the median (hinges)</option>
          <option value="linear">Linear interpolation</option>
          <option value="weibull">Position (n + 1)p</option>
        </select></p>
      <p id="esa-boxplot-error" role="alert" hidden></p>
      <svg id="esa-boxplot-figure" role="img" aria-label="Boxplot showing quartiles, whiskers, and outliers"
           viewBox="0 0 500 180" style="display:block;width:100%;max-width:590px;height:auto">
        <line x1="35" x2="465" y1="143" y2="143" stroke="currentColor"></line>
        <g id="esa-boxplot-marks"></g>
        <text x="35" y="165" fill="currentColor" font-size="12">Minimum</text>
        <text x="465" y="165" text-anchor="end" fill="currentColor" font-size="12">Maximum</text>
      </svg>
      <div role="status" aria-live="polite" aria-atomic="true">
        <p>n = <output id="esa-boxplot-n">9</output>;
           min = <output id="esa-boxplot-min">5</output>;
           Q1 = <output id="esa-boxplot-q1">7.5</output>;
           median = <output id="esa-boxplot-median">12</output>;
           Q3 = <output id="esa-boxplot-q3">16</output>;
           max = <output id="esa-boxplot-max">20</output>.</p>
        <p>IQR = <output id="esa-boxplot-iqr">8.5</output>;
           lower/upper fences = <output id="esa-boxplot-fences">−5.25 / 28.75</output>.</p>
        <p>Whisker endpoints = <output id="esa-boxplot-whiskers">5 / 20</output>;
           flagged outliers = <output id="esa-boxplot-outliers">none</output>.</p>
        <p>Observations from Q1 to Q3 = <output id="esa-boxplot-inside">5 of 9 (56%)</output>.</p>
      </div>
      <div style="display:flex;flex-wrap:wrap;gap:10px">
        <button id="esa-boxplot-reset" type="button" class="btn btn-outline">Reset example</button>
        <button id="esa-boxplot-extreme" type="button" class="btn btn-outline">Add extreme observation (120)</button>
      </div>
      <p class="muted-mini">Tukey-style fences flag potentially unusual observations; they
         do not prove mistakes or justify automatic removal.
         These whiskers are <em>not</em> necessarily the overall minimum and maximum.</p>
      <p><strong>Try this:</strong> change the last value from 20 to 27 and switch the method.
         The hinges and linear interpolation flag 27, the other two methods do not.</p>
    </section>
    <script src="/js/boxplot-quartile-lab.js" defer></script>
    <style>
      #esa-boxplot-lab[hidden],#esa-boxplot-lab [hidden]{display:none!important}
      #esa-boxplot-lab button{max-width:100%;white-space:normal}
      #esa-boxplot-lab p{overflow-wrap:anywhere}
      @media print{#esa-boxplot-lab textarea,#esa-boxplot-lab button{display:none}}
    </style>

    <h2>The Box</h2>

    <p>
      The box itself extends from:
    </p>

    <ul class="bullets">

      <li>Q1 (left side)</li>

      <li>Q3 (right side)</li>

    </ul>

    <p>
      This region contains about the middle 50% of observations.
    </p>

    <p>
      The width of the box reflects the spread of the central portion of the data.
    </p>

    <h2>The Median Line</h2>

    <p>
      A line inside the box marks the median.
    </p>

    <p>
      About half of the observations lie on each side of this line.
    </p>

    <p>
      Its position can reveal asymmetry in the distribution.
    </p>

    <h2>The Whiskers</h2>

    <p>
      Lines extending from the box are called whiskers.
    </p>

    <p>
      They connect the box to observations outside the middle 50%.
    </p>

    <p>
      Whiskers help show the overall range of the data.
    </p>

    <p>
  In many boxplots, whiskers extend only to the most extreme
  non-outlier observations rather than to the absolute minimum
  and maximum values.
</p>

    <h2>The Interquartile Range (IQR)</h2>

    <p>
      One of the most important measures in a boxplot is the
      <strong>interquartile range</strong>.
    </p>

    <p>
  The IQR measures the distance between the first and third quartiles,
  capturing the spread of roughly the middle 50% of observations.
</p>

    <p>
      It is resistant to extreme values and widely used in statistics.
    </p>

    <h2>Detecting Outliers</h2>

    <img src="{{ 'descriptive/images/boxplot-outlier-example.png' | relative_url }}" width="900" height="350"
     alt="Boxplot showing an outlier"
     style="margin-top:15px; max-width:100%; height:auto;">

    <p>
      Boxplots are famous for identifying outliers.
    </p>

    <p>
      A common rule classifies observations as potential outliers if they lie beyond:
    </p>

    \[
    \text{Lower fence} = Q_1 - 1.5 \times \text{IQR}
    \]

    \[
    \text{Upper fence} = Q_3 + 1.5 \times \text{IQR}
    \]

    <p>
      For the nine values above, IQR = 16 − 7.5 = 8.5, so the fences are
      7.5 − 1.5 × 8.5 = −5.25 and 16 + 1.5 × 8.5 = 28.75. No observation lies
      outside them, so none is flagged.
    </p>

    <p>
  Observations outside these boundaries are commonly flagged
  as potential outliers.
</p>

    <p>
      Such observations are often displayed as individual points.
    </p>

    <p>
      A flagged point is often nothing unusual. With the quartiles of this lesson, in simulated samples from a normal distribution,
      at least one point was flagged in about 37% of the samples with n = 50 and 52% of those with n = 100.
      For a strongly right-skewed (exponential) distribution and n = 50 it was about 90%.
    </p>

    <h2>What Boxplots Reveal</h2>

    <p>
      Boxplots provide information about:
    </p>

    <ul class="bullets">

      <li>Center</li>

      <li>Spread</li>

      <li>Skewness</li>

      <li>Outliers</li>

      <li>Variability</li>

    </ul>

    <p>
      All of this information is displayed in a compact form.
    </p>

    <h2>Recognizing Skewness</h2>

    <img src="{{ 'descriptive/images/symmetric-vs-skewed-boxplots.png' | relative_url }}" width="1000" height="500"
     alt="Symmetric and skewed boxplots"
     style="margin-top:15px; max-width:100%; height:auto;">

    <p>
      A boxplot may suggest skewness when:
    </p>

    <ul class="bullets">

      <li>The median is not centered within the box</li>

      <li>One whisker is noticeably longer than the other</li>

      <li>Outliers appear mainly on one side</li>

    </ul>

    <p>
      These features help identify asymmetric distributions.
    </p>

    <h2>Comparing Groups</h2>

    <img src="{{ 'descriptive/images/group-comparison-boxplots.png' | relative_url }}" width="900" height="500"
     alt="Comparing groups using boxplots"
     style="margin-top:15px; max-width:100%; height:auto;">

    <p>
      One of the greatest strengths of boxplots
      is comparing multiple distributions simultaneously.
    </p>

    <p>
      Example applications:
    </p>

    <ul class="bullets">

      <li>Exam scores across classrooms</li>

      <li>Income across regions</li>

      <li>Recovery times across treatments</li>

      <li>Sales across stores</li>

    </ul>

    <p>
      Multiple boxplots can reveal differences quickly.
    </p>

    <p>
  Comparing several boxplots side by side is often easier
  than comparing several histograms.
</p>

    <h2>Boxplots vs Histograms</h2>

    <div class="table-wrap">

      <table>
<caption>Boxplots and histograms compared</caption>

        <thead>

          <tr>
            <th scope="col">Boxplot</th>
            <th scope="col">Histogram</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Compact summary</td>
            <td>Detailed shape</td>
          </tr>

          <tr>
            <td>Five-number summary</td>
            <td>Distribution frequencies</td>
          </tr>

          <tr>
            <td>Good for comparisons</td>
            <td>Good for shape analysis</td>
          </tr>

          <tr>
            <td>Highlights outliers</td>
            <td>Shows clusters and peaks</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      The two graphs complement one another.
    </p>

    <h2>Histograms and Boxplots Together</h2>

    <img src="{{ 'descriptive/images/histogram-vs-boxplot.png' | relative_url }}" width="1000" height="500"
     alt="Histogram and boxplot comparison"
     style="margin-top:15px; max-width:100%; height:auto;">

<p>
  Analysts often examine both a histogram and a boxplot
  for the same dataset.
</p>

<p>
  The histogram reveals detailed shape,
  while the boxplot provides a compact summary.
</p>

    <h2>Limitations of Boxplots</h2>

    <p>
      Boxplots do not show every feature of a distribution.
    </p>

    <p>
      For example,
      they may hide:
    </p>

    <ul class="bullets">

      <li>Multiple peaks</li>

      <li>Detailed distribution shape</li>

      <li>Small clusters</li>

    </ul>

    <p>
      Histograms often provide more detail,
      while boxplots provide greater simplicity.
    </p>

    <h2>Why Boxplots Are Important</h2>

    <p>
      Boxplots are widely used because they:
    </p>

    <ul class="bullets">

      <li>Summarize data efficiently</li>

      <li>Handle large datasets well</li>

      <li>Support group comparisons</li>

      <li>Highlight outliers</li>

      <li>Connect directly to descriptive statistics</li>

    </ul>

    <p>
      They are a standard tool throughout statistics and data science.
    </p>

    <div class="concept-box">

  <strong>Key insight:</strong>

  <p>
    Boxplots summarize center, spread, and potential outliers
    in a compact visual form, making them especially useful
    for comparing groups.
  </p>

</div>

<h2>Creating Boxplots in SPSS</h2>

<ul class="bullets">

  <li>Graphs → Chart Builder</li>

  <li>Select Boxplot</li>

  <li>Assign the numerical variable</li>

  <li>SPSS automatically identifies potential outliers</li>

</ul>

<div style="flex:1; min-width:min(300px, 100%);">
    <img src="{{ '/descriptive/images/spss_boxplot_output.png' | relative_url }}" width="1211" height="822"
         alt="SPSS boxplot output"
         style="width:100%; height:auto;">
    <p style="text-align:center;">
      Boxplot showing spread and potential outlier
    </p>
  </div>

<p>
  Boxplots are commonly used as an initial screening tool
  during exploratory data analysis.
</p>

<h3>Python Example</h3>

<p>
This example creates a boxplot for numerical data.
</p>

<pre><code>import matplotlib.pyplot as plt

scores = [55,58,60,62,65,67,68,70,
          72,74,75,77,80,82,85,
          88,90,92,95,120]

plt.boxplot(scores)

plt.show()
</code></pre>

<h3>R Example</h3>

<p>
This example creates a boxplot for numerical data.
</p>

<pre><code>scores <- c(55,58,60,62,65,67,68,70,
            72,74,75,77,80,82,85,
            88,90,92,95,120)

boxplot(scores)
</code></pre>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Boxplots summarize distributions using the five-number summary</li>

        <li>The box contains about the middle 50% of observations</li>

        <li>Software packages use different quartile methods, so small samples can give different boxes</li>

        <li>The median is displayed inside the box</li>

        <li>The interquartile range measures central spread</li>

        <li>Boxplots are useful for identifying outliers</li>

        <li>They are excellent for comparing multiple groups</li>

        <li>Boxplots complement histograms rather than replace them</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/descriptive/visualization/density-curves/">
         ← Previous: Density Curves
      </a>

      <a class="btn"
         href="/descriptive/visualization/scatterplots/">
         Next: Scatterplots →
      </a>

    </div>

  </div>

</section>
