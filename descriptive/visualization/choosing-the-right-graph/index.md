---
layout: default
title: Choosing the Right Graph
description: Learn a systematic approach for selecting the most appropriate graph for any dataset and statistical question.
permalink: /descriptive/visualization/choosing-the-right-graph/
sidebar: false
learning_resource: true
translation_pair: vis-choosing-the-right-graph
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_descriptive_visualization_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/descriptive/visualization/choosing-the-right-graph/",
    label: "Choosing the Right Graph",
    ts: Date.now()
    }));
  } catch (_) {
    // Browser storage may be blocked or full; reading must still work.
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
      <span class="badge">Final Lesson</span>
    </div>

    <h1>Choosing the Right Graph</h1>
    <p><a href="/ar/descriptive/visualization/choosing-the-right-graph/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">
      A graph is only useful if it helps answer a statistical question.
    </p>

    <p class="lead">
      Throughout this block you learned many visualization tools.
      The final challenge is knowing which graph to use,
      when to use it,
      and why.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/descriptive/visualization/misleading-graphs/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/descriptive/center/">
         Next Block: Center →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section class="section">

  <div class="content-narrow">

    <h2>The Golden Rule of Visualization</h2>

    <p>
      Never choose a graph because it looks attractive.
    </p>

    <p>
      Choose a graph because it answers the statistical question clearly.
    </p>

    <div class="concept-box">

      <strong>Key idea:</strong>

      <p>
        The correct graph depends on the type of data and the purpose of the analysis.
      </p>

    </div>

    <h2>Start With the Question</h2>

    <p>
      Before creating any graph,
      ask:
    </p>

    <ul class="bullets">

      <li>What am I trying to learn?</li>

      <li>What type of variable do I have?</li>

      <li>How many variables are involved?</li>

      <li>Am I comparing, describing, or exploring relationships?</li>

    </ul>

    <p>
      These questions usually determine the best visualization.
    </p>

    <img src="{{ 'descriptive/images/graph-selection-flowchart.png' | relative_url }}" width="1200" height="600"
     alt="Flowchart for selecting the appropriate graph"
     style="margin-top:15px; max-width:100%; height:auto;">

    <h2>Step 1: Identify the Variable Type</h2>

    <p>
      Visualization begins with understanding the data.
    </p>

    <div class="table-wrap">

      <table>
<caption>Variable types with examples</caption>

        <thead>

          <tr>
            <th scope="col">Variable Type</th>
            <th scope="col">Examples</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Categorical</td>
            <td>Blood type, major, gender</td>
          </tr>

          <tr>
            <td>Numerical</td>
            <td>Age, income, height</td>
          </tr>

          <tr>
            <td>Time-based</td>
            <td>Monthly sales, stock prices</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      Different variable types require different visualizations.
    </p>

    <h2>Graphs for Categorical Variables</h2>

    <p>
      If the variable is categorical,
      the primary goal is usually comparison.
    </p>

    <div class="table-wrap">

      <table>
<caption>Graphs for categorical variables</caption>

        <thead>

          <tr>
            <th scope="col">Goal</th>
            <th scope="col">Recommended Graph</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Compare categories</td>
            <td>Bar chart</td>
          </tr>

          <tr>
            <td>Show parts of a whole</td>
            <td>Pie chart</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      In most situations,
      statisticians prefer bar charts because comparisons are easier.
    </p>

    <h2>Graphs for Numerical Variables</h2>

    <p>
      If the variable is numerical,
      the goal is often understanding the distribution.
    </p>

    <div class="table-wrap">

      <table>
<caption>Graphs for numerical variables</caption>

        <thead>

          <tr>
            <th scope="col">Goal</th>
            <th scope="col">Recommended Graph</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Distribution shape</td>
            <td>Histogram</td>
          </tr>

          <tr>
            <td>Smoothed distribution</td>
            <td>Density curve</td>
          </tr>

          <tr>
            <td>Compact summary</td>
            <td>Boxplot</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>Graphs for Relationships</h2>

    <p>
      If two numerical variables are being studied,
      the goal is usually understanding association.
    </p>

    <div class="table-wrap">

      <table>
<caption>Graph for the relationship between two variables</caption>

        <thead>

          <tr>
            <th scope="col">Question</th>
            <th scope="col">Recommended Graph</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Relationship between two variables</td>
            <td>Scatterplot</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      Scatterplots reveal direction,
      strength,
      clusters,
      and outliers.
    </p>

    <h2>Graphs for Time-Based Data</h2>

    <p>
      When time is involved,
      preserving order becomes essential.
    </p>

    <div class="table-wrap">

      <table>
<caption>Graph for change over time</caption>

        <thead>

          <tr>
            <th scope="col">Question</th>
            <th scope="col">Recommended Graph</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Change over time</td>
            <td>Line chart</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      Line charts reveal trends,
      seasonality,
      cycles,
      and unusual events.
    </p>

    <h2>A Practical Decision Guide</h2>

    <div class="grid grid-2">

      <div class="card">

        <h3>One Categorical Variable</h3>

        <ul class="bullets">
          <li>Bar chart</li>
          <li>Pie chart</li>
        </ul>

      </div>

      <div class="card">

        <h3>One Numerical Variable</h3>

        <ul class="bullets">
          <li>Histogram</li>
          <li>Density curve</li>
          <li>Boxplot</li>
        </ul>

      </div>

      <div class="card">

        <h3>One Numerical Variable in Several Groups</h3>

        <ul class="bullets">
          <li>Side-by-side boxplots</li>
          <li>Histograms on the same axis</li>
          <li>Dot plot, if the groups are small</li>
        </ul>

      </div>

      <div class="card">

        <h3>Two Categorical Variables</h3>

        <ul class="bullets">
          <li>Grouped bar chart</li>
          <li>Stacked bars that each add up to 100%</li>
        </ul>

      </div>

      <div class="card">

        <h3>Two Numerical Variables</h3>

        <ul class="bullets">
          <li>Scatterplot</li>
        </ul>

      </div>

      <div class="card">

        <h3>Time Series</h3>

        <ul class="bullets">
          <li>Line chart</li>
        </ul>

      </div>

    </div>

    <img src="{{ 'descriptive/images/graph-types-overview.png' | relative_url }}" width="1200" height="500"
     alt="Overview of common statistical graphs"
     style="margin-top:15px; max-width:100%; height:auto;">

    <h2>The Same Data Can Have Different Graphs</h2>

    <p>
      A single dataset may be visualized in multiple ways.
    </p>

    <p>
      Example:
    </p>

    <ul class="bullets">

      <li>Histogram → detailed shape</li>

      <li>Density curve → smooth shape</li>

      <li>Boxplot → concise summary</li>

    </ul>

    <img src="{{ 'descriptive/images/same-data-different-graphs.png' | relative_url }}" width="1200" height="400"
     alt="Same data displayed using different graphs"
     style="margin-top:15px; max-width:100%; height:auto;">

<p>
Different visualizations emphasize different characteristics of the same dataset.
</p>

    <p>
      The best choice depends on what you want to communicate.
    </p>

    <h2>Think About the Audience</h2>

    <img src="{{ 'descriptive/images/audience-and-graphs.png' | relative_url }}" width="1000" height="500"
     alt="Different audiences may prefer different graphs"
     style="margin-top:15px; max-width:100%; height:auto;">

    <p>
      Different audiences need different visualizations.
    </p>

    <ul class="bullets">

      <li>Researchers may prefer detailed distributions</li>

      <li>Managers may prefer concise summaries</li>

      <li>General audiences may prefer simple comparisons</li>

    </ul>

    <p>
      Effective communication considers the reader.
    </p>

    <div class="concept-box">

  <strong>Graph Selection Checklist</strong>

  <ul class="bullets">
    <li>What type of variable do I have?</li>
    <li>How many variables are involved?</li>
    <li>Am I comparing, summarizing, or exploring relationships?</li>
    <li>Who is the audience?</li>
    <li>Will this graph communicate clearly?</li>
  </ul>

</div>

    <h2>Common Mistakes in Graph Selection</h2>

    <img src="{{ 'descriptive/images/common-graph-selection-mistakes.png' | relative_url }}" width="1000" height="500"
     alt="Examples of common graph selection mistakes"
     style="margin-top:15px; max-width:100%; height:auto;">

    <ul class="bullets">

      <li>Using pie charts with many categories</li>

      <li>Using bar charts for continuous distributions</li>

      <li>Using line charts for unordered categories</li>

      <li>Using scatterplots for categorical data</li>

      <li>Choosing a graph for appearance rather than clarity</li>

    </ul>

    <p>
      These mistakes often make interpretation more difficult.
    </p>

    <h2>There Is Rarely a Perfect Graph</h2>

    <p>
      Visualization involves trade-offs.
    </p>

    <p>
      Some graphs emphasize:
    </p>

    <ul class="bullets">

      <li>Detail</li>

      <li>Simplicity</li>

      <li>Comparison</li>

      <li>Distribution shape</li>

      <li>Relationships</li>

    </ul>

    <p>
      The goal is selecting the graph that best serves the purpose of the analysis.
    </p>

    <h2>The Statistical Workflow</h2>

    <p>
      The lessons in this block reflect a common workflow:
    </p>

    <ul class="bullets">

      <li>Understand the data</li>

      <li>Create tables</li>

      <li>Create visualizations</li>

      <li>Explore patterns</li>

      <li>Summarize the distribution</li>

      <li>Draw conclusions</li>

    </ul>

    <p>
      Good graph selection is a critical step in this process.
    </p>

    <h2>SPSS Application</h2>

<p>
SPSS provides many graphing options through the
<strong>Graphs</strong> menu and the
<strong>Chart Builder</strong>.
Choosing the correct graph follows the same principles discussed in this lesson.
</p>

<div class="table-wrap">

<table>
<caption>Graphs in SPSS for each goal</caption>

<thead>
<tr>
<th scope="col">Goal</th>
<th scope="col">SPSS Graph</th>
</tr>
</thead>

<tbody>

<tr>
<td>Compare categories</td>
<td>Bar Chart</td>
</tr>

<tr>
<td>Show distributions</td>
<td>Histogram / Boxplot</td>
</tr>

<tr>
<td>Study relationships</td>
<td>Scatterplot</td>
</tr>

<tr>
<td>Analyze time trends</td>
<td>Line Chart</td>
</tr>

</tbody>

</table>

</div>

<div class="example-box">

<p>
Before creating any graph in SPSS, first identify the variable type and the statistical question.
</p>

</div>

    <h2>Looking Ahead</h2>

    <p>
      Visualization helps us see distributions,
      but statisticians also need numerical summaries.
    </p>

    <p>
      The next block introduces measures of center,
      including:
    </p>

    <ul class="bullets">

      <li>Mean</li>

      <li>Median</li>

      <li>Mode</li>

    </ul>

    <p>
      These measures help quantify where data tend to be located.
    </p>

    <div class="example-box">

  <strong>Final Insight:</strong>

  <p>
    There is no universally best graph.
    The best graph is the one that answers the statistical question most clearly and honestly.
  </p>

</div>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Block 3 Takeaways</h2>

      <ul class="bullets">

        <li>Graph choice depends on the statistical question</li>

        <li>Variable type is the starting point for graph selection</li>

        <li>Bar charts compare categories</li>

        <li>Histograms, density curves, and boxplots describe distributions</li>

        <li>Scatterplots reveal relationships</li>

        <li>Line charts reveal changes through time</li>

        <li>Good visualizations communicate information clearly and honestly</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/descriptive/visualization/misleading-graphs/">
         ← Previous: Misleading Graphs
      </a>

      <a class="btn"
         href="/descriptive/center/">
         Next Block: Center →
      </a>

    </div>

  </div>

</section>
