---
layout: default
title: Misleading Graphs
description: Learn how graphs can unintentionally or intentionally mislead readers and how to critically evaluate statistical visualizations.
permalink: /descriptive/visualization/misleading-graphs/
sidebar: false
learning_resource: true
translation_pair: vis-misleading-graphs
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_descriptive_visualization_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/descriptive/visualization/misleading-graphs/",
      label: "Misleading Graphs",
      ts: Date.now()
    }));
  } catch (_) { /* Optional storage must not block the lesson. */ }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Descriptive Statistics</span>
      <span class="badge">Block 3</span>
      <span class="badge">Visualization</span>
      <span class="badge">Critical Thinking</span>
    </div>

    <h1>Misleading Graphs</h1>
{% include lab-noscript.html %}
    <p><a href="/ar/descriptive/visualization/misleading-graphs/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">
      Graphs are powerful tools for communicating information,
      but they can also create incorrect impressions.
    </p>

    <p class="lead">
      Some misleading graphs result from honest mistakes,
      while others are designed to influence opinions.
      A good statistician must learn to recognize both.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/descriptive/visualization/time-series-line-charts/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/descriptive/visualization/choosing-the-right-graph/">
         Next: Choosing the Right Graph →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section class="section">

  <div class="content-narrow">

    <h2>Why Misleading Graphs Matter</h2>

    <p>
      Most people understand information visually.
    </p>

    <p>
      Because graphs are processed quickly,
      readers often accept visual impressions without careful analysis.
    </p>

    <p>
      A poorly designed graph can therefore influence conclusions
      even when the underlying data are correct.
    </p>

    <div class="concept-box">

      <strong>Key idea:</strong>

      <p>
        A graph can be technically correct while still creating a misleading impression.
      </p>

    </div>

    <h2>Graphs Should Inform, Not Manipulate</h2>

    <p>
      The purpose of statistical visualization is to communicate information accurately.
    </p>

    <p>
      A graph should:
    </p>

    <ul class="bullets">

      <li>Represent data honestly</li>

      <li>Preserve important relationships</li>

      <li>Support understanding</li>

      <li>Avoid exaggeration</li>

    </ul>

    <p>
      When these principles are ignored,
      visualizations become misleading.
    </p>

    <h2>Misleading Technique #1: Truncated Axes</h2>

    <p>
      One of the most common problems occurs when the axis of a bar chart does not begin at zero.
    </p>

    <p>
      Consider two values:
    </p>

    <ul class="bullets">

      <li>95</li>

      <li>100</li>

    </ul>

    <p>
      The difference is relatively small.
    </p>

    <p>
      However,
      if a bar chart begins at 90 rather than 0,
      the visual difference may appear enormous.
    </p>

    <img src="{{ 'descriptive/images/truncated-axis-comparison.png' | relative_url }}" width="1000" height="500"
     alt="Effect of truncating a graph axis"
     style="margin-top:15px; max-width:100%; height:auto;">

<p>
The same data can appear dramatically different depending on where the axis begins.
</p>

<!-- INTERACTIVE TRUNCATED AXIS EXPLORER: independent numerical values, shared data -->
<section class="concept-box" id="esa-truncated-axis-lab" aria-labelledby="esa-axis-heading" style="max-width:100%;min-width:0;overflow-wrap:anywhere">
  <h3 id="esa-axis-heading">Interactive Misleading Graphs Explorer</h3>
  <p>Both charts display <strong>exactly the same values</strong>; only the vertical-axis starting point changes. A zero baseline is the standard comparison for bar lengths. Truncating a bar axis can magnify their apparent difference.</p>
  <div class="esa-axis-inputs">
    <label for="esa-axis-a">Value A
      <input id="esa-axis-a" type="number" min="0" max="1000" step="any" value="95">
    </label>
    <label for="esa-axis-b">Value B
      <input id="esa-axis-b" type="number" min="0" max="1000" step="any" value="100">
    </label>
    <label for="esa-axis-baseline">Truncated-axis start
      <input id="esa-axis-baseline" type="number" min="0" max="1000" step="any" value="90">
    </label>
    <button id="esa-axis-reset" class="btn btn-outline" type="button">Reset example</button>
  </div>
  <p role="alert" id="esa-axis-error" hidden></p>
  <div id="esa-axis-result" role="status" aria-live="polite">
    <p><strong>Actual absolute difference:</strong> <output id="esa-axis-difference">5</output>.
    <strong>Difference relative to smaller value:</strong> <output id="esa-axis-relative">5.26%</output>.
    <strong>Visible bar-height ratio on truncated chart:</strong> <output id="esa-axis-apparent">2.00×</output>.</p>
    <div class="esa-axis-charts">
      <figure><figcaption>Zero baseline (0)</figcaption><svg id="esa-axis-zero-chart"></svg></figure>
      <figure><figcaption>Adjusted baseline</figcaption><svg id="esa-axis-truncated-chart"></svg></figure>
    </div>
  </div>
  <p class="muted-mini"><strong>Important:</strong> Height ratios measure only the visible portions of the two bars; they are <em>not</em> the ratio of the original values. A truncated bar chart must clearly disclose the nonzero baseline. For comparing magnitudes, a zero-baseline bar chart is generally more faithful. This lesson uses nonnegative values from 0 to 1,000.</p>
</section>
<style>
  #esa-truncated-axis-lab .esa-axis-inputs{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,160px),1fr));gap:12px;align-items:end;margin:16px 0}
  #esa-truncated-axis-lab label{display:block;font-weight:600}
  #esa-truncated-axis-lab input{display:block;box-sizing:border-box;width:100%;min-width:0;padding:10px;background:var(--surface);color:var(--text);border:1px solid var(--border-strong);border-radius:8px;font:inherit}
  #esa-truncated-axis-lab input:focus-visible,#esa-truncated-axis-lab button:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
  #esa-truncated-axis-lab .esa-axis-charts{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,245px),1fr));gap:12px}
  #esa-truncated-axis-lab figure{min-width:0;margin:0;padding:10px;border:1px solid var(--border-strong);border-radius:8px}
  #esa-truncated-axis-lab figcaption{text-align:center;font-weight:600}
  #esa-truncated-axis-lab svg{display:block;width:100%;height:auto;max-width:340px;margin:auto}
  #esa-axis-error{color:#b42318;font-weight:650}
</style>
<script src="{{ '/js/misleading-graphs-explorer.js' | relative_url }}" defer></script>

    <div class="example-box">

      <strong>Warning:</strong>

      <p>
        Truncated axes can dramatically exaggerate small differences.
      </p>

    </div>

    <p>
      The rule concerns bars, because readers compare their lengths.
      Line charts and scatterplots show positions and slopes, so their axis may begin at another value,
      as long as the axis is clearly labelled.
    </p>

    <h2>Misleading Technique #2: Unequal Scales</h2>

    <img src="{{ 'descriptive/images/unequal-scale-example.png' | relative_url }}" width="1000" height="500"
     alt="Example of unequal scales"
     style="margin-top:15px; max-width:100%; height:auto;">

    <p>
      Equal distances on an axis should have the same meaning along the whole axis.
    </p>

    <p>
      Problems occur when:
    </p>

    <ul class="bullets">

      <li>Intervals are irregular</li>

      <li>Spacing is inconsistent</li>

      <li>Values are compressed or stretched without any notice</li>

    </ul>

    <p>
      A logarithmic axis is not such a mistake. On it, equal distances show equal ratios, as in 1, 10, 100.
      It suits growth rates and data that span several orders of magnitude, if the axis is clearly labelled as logarithmic.
    </p>

    <p>
      Unequal scales can distort perceived trends.
    </p>

    <h2>Misleading Technique #3: Distorted Time Axes</h2>

    <img src="{{ 'descriptive/images/distorted-time-axis.png' | relative_url }}" width="1000" height="500"
     alt="Distorted time axis example"
     style="margin-top:15px; max-width:100%; height:auto;">

    <p>
      Time series graphs require careful spacing.
    </p>

    <p>
      Example:
    </p>

    <ul class="bullets">

      <li>January</li>

      <li>February</li>

      <li>March</li>

      <li>December</li>

    </ul>

    <p>
      If these months are displayed with equal spacing,
      readers may incorrectly assume equal time intervals.
    </p>

    <h2>Misleading Technique #4: 3D Effects</h2>

    <img src="{{ 'descriptive/images/3d-vs-2d-chart.png' | relative_url }}" width="1000" height="500"
     alt="Three-dimensional versus two-dimensional chart"
     style="margin-top:15px; max-width:100%; height:auto;">

    <p>
      Three-dimensional charts often look impressive,
      but they can distort perception.
    </p>

    <p>
      Problems include:
    </p>

    <ul class="bullets">

      <li>Hidden values</li>

      <li>Distorted proportions</li>

      <li>Difficult comparisons</li>

    </ul>

    <p>
      For statistical communication,
      simple two-dimensional graphics are usually preferable.
    </p>

    <h2>Misleading Technique #5: Decorative Graphics</h2>

    <img src="{{ 'descriptive/images/pictograph-example.png' | relative_url }}" width="1000" height="500"
     alt="Decorative pictograph example"
     style="margin-top:15px; max-width:100%; height:auto;">

    <p>
      Sometimes bars are replaced with pictures or icons.
    </p>

    <p>
      For example,
      a graph might use images of coins,
      houses,
      or people.
    </p>

    <p>
      These designs often distort perceived differences because both height and area change simultaneously.
    </p>

    <p>
      Such visualizations are sometimes called
      <strong>pictographs</strong>.
    </p>

    <h2>Misleading Technique #6: Excessive Precision</h2>

    <p>
      Presenting too many decimal places may imply unrealistic accuracy.
    </p>

    <p>
      Example:
    </p>

    <div class="example-box">

      <p>
        27.843917%
      </p>

    </div>

    <p>
      In many situations,
      reporting:
    </p>

    <div class="example-box">

      <p>
        27.8%
      </p>

    </div>

    <p>
      communicates the information more effectively.
    </p>

    <h2>Misleading Technique #7: Missing Context</h2>

    <img src="{{ 'descriptive/images/missing-context-graph.png' | relative_url }}" width="1000" height="500"
     alt="Graph without labels and context"
     style="margin-top:15px; max-width:100%; height:auto;">

    <p>
      Graphs require context.
    </p>

    <p>
      Without titles,
      labels,
      units,
      or sample sizes,
      interpretation becomes difficult.
    </p>

    <p>
      Readers should always know:
    </p>

    <ul class="bullets">

      <li>What is being measured</li>

      <li>How it was measured</li>

      <li>What population is represented</li>

    </ul>

    <h2>Misleading Technique #8: Cherry-Picking Data</h2>

    <img src="{{ 'descriptive/images/cherry-picking-example.png' | relative_url }}" width="1000" height="500"
     alt="Cherry-picking data example"
     style="margin-top:15px; max-width:100%; height:auto;">

    <p>
      Sometimes only selected observations are displayed.
    </p>

    <p>
      Omitting inconvenient data can create a false impression.
    </p>

    <p>
      Example:
    </p>

    <ul class="bullets">

      <li>Showing only favorable years</li>

      <li>Excluding unusual periods</li>

      <li>Removing contradictory observations</li>

    </ul>

    <p>
      This practice is known as
      <strong>cherry-picking</strong>.
    </p>

    <h2>Misleading Technique #9: Wrong Graph Type</h2>

    <img src="{{ 'descriptive/images/wrong-graph-type-example.png' | relative_url }}" width="1000" height="500"
     alt="Wrong versus appropriate graph type"
     style="margin-top:15px; max-width:100%; height:auto;">

    <p>
      Even a perfectly constructed graph can mislead if the wrong graph is chosen.
    </p>

    <p>
      Examples:
    </p>

    <ul class="bullets">

      <li>Pie chart with many categories</li>

      <li>Bar chart for continuous distributions</li>

      <li>Line chart for unordered categories</li>

      <li>Scatterplot using categorical variables</li>

    </ul>

    <p>
      Matching graph type to data type is essential.
    </p>

    <h2>Misleading Technique #10: Ignoring Sample Size</h2>

    <img src="{{ 'descriptive/images/sample-size-matters.png' | relative_url }}" width="900" height="400"
     alt="Identical percentages with different sample sizes"
     style="margin-top:15px; max-width:100%; height:auto;">

    <p>
      Percentages alone can be deceptive.
    </p>

    <p>
      Example:
    </p>

    <ul class="bullets">

      <li>90% of 10 people</li>

      <li>90% of 10,000 people</li>

    </ul>

    <p>
      The percentages are identical,
      but the reliability of the information differs greatly.
    </p>

    <h2>A Useful Question</h2>

    <p>
      Whenever you see a graph,
      ask:
    </p>

    <div class="example-box">

      <p>
        "What impression is this graph trying to create?"
      </p>

    </div>

    <p>
      Then examine whether the data actually support that impression.
    </p>

    <div class="concept-box">

  <strong>Critical Graph Checklist:</strong>

  <ul class="bullets">
    <li>Does the axis begin at an appropriate value?</li>
    <li>Is the spacing of the scales consistent, and is a logarithmic axis labelled?</li>
    <li>Are labels and units present?</li>
    <li>Is the graph type appropriate?</li>
    <li>Is important information omitted?</li>
    <li>Is the graph trying to persuade rather than inform?</li>
  </ul>

</div>

    <h2>How Statisticians Read Graphs</h2>

    <p>
      Experienced statisticians rarely accept a graph at face value.
    </p>

    <p>
      They examine:
    </p>

    <ul class="bullets">

      <li>Axes</li>

      <li>Scales</li>

      <li>Labels</li>

      <li>Units</li>

      <li>Sample size</li>

      <li>Graph type</li>

      <li>Missing information</li>

    </ul>

    <p>
      Careful inspection prevents many interpretation errors.
    </p>

    <h2>Good Statistical Practice</h2>

    <p>
      When creating graphs:
    </p>

    <ul class="bullets">

      <li>Use appropriate scales</li>

      <li>Label clearly</li>

      <li>Avoid unnecessary decoration</li>

      <li>Choose the correct graph type</li>

      <li>Provide context</li>

      <li>Represent data honestly</li>

    </ul>

    <p>
      The goal should always be clarity rather than persuasion.
    </p>

    <h2>Visualization and Statistical Ethics</h2>

    <p>
      Ethical statistical communication requires honesty.
    </p>

    <p>
      A graph should help readers understand reality,
      not manipulate perception.
    </p>

    <p>
      This principle applies in research,
      journalism,
      business,
      government,
      and everyday decision-making.
    </p>

    <h2>SPSS Application</h2>

<div class="example-box">

  <p>
    SPSS allows extensive customization of charts.
    When editing SPSS graphs, always verify that:
  </p>

  <ul class="bullets">
    <li>Axes are appropriately scaled</li>
    <li>Labels are complete</li>
    <li>Visual effects do not distort interpretation</li>
  </ul>

</div>

<div class="example-box">

  <strong>Final Principle:</strong>

  <p>
    A graph should help readers understand the data,
    not persuade them to reach a predetermined conclusion.
  </p>

</div>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Graphs can influence interpretation strongly</li>

        <li>Misleading graphs may result from poor design or intentional manipulation</li>

        <li>Truncated axes are a common source of distortion in bar charts</li>

        <li>Inconsistent scales and distorted time axes can create false impressions</li>

        <li>3D effects and decorative graphics often reduce accuracy</li>

        <li>Choosing the wrong graph type can mislead readers</li>

        <li>Good visualization prioritizes clarity, accuracy, and honesty</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/descriptive/visualization/time-series-line-charts/">
         ← Previous: Time Series and Line Charts
      </a>

      <a class="btn"
         href="/descriptive/visualization/choosing-the-right-graph/">
         Next: Choosing the Right Graph →
      </a>

    </div>

  </div>

</section>
