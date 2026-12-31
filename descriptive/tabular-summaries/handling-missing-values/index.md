---
layout: default
title: Handling Missing Values
description: Learn what missing data is, why it occurs, how it affects analysis, and how statisticians report and summarize missing values.
permalink: /descriptive/tabular-summaries/handling-missing-values/
sidebar: false
learning_resource: true
translation_pair: ts-handling-missing-values
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_descriptive_tabular_summaries_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/descriptive/tabular-summaries/handling-missing-values/",
    label: "Handling Missing Values",
    ts: Date.now()
  }));
  } catch (_) {
    // Optional browser storage may be disabled, blocked, or full.
  }

})();
</script>

<!-- HERO -->
<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Descriptive Statistics</span>
      <span class="badge">Block 2</span>
      <span class="badge">Data Quality</span>
      <span class="badge">Missing Data</span>
    </div>

    <h1>Handling Missing Values</h1>
    <p><a href="/ar/descriptive/tabular-summaries/handling-missing-values/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">
      Real-world datasets are rarely complete.
    </p>

    <p class="lead">
      Missing values occur in surveys,
      experiments,
      medical studies,
      business databases,
      and almost every form of data collection.
      Understanding how to identify and report missing data is an essential statistical skill.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/descriptive/tabular-summaries/choosing-the-right-percentage/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/descriptive/tabular-summaries/standard-table-layout-and-reporting/">
         Next: Standard Table Layout and Reporting
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->
<section class="section">

  <div class="content-narrow">

    <h2>What Is a Missing Value?</h2>

    <p>
      A <strong>missing value</strong>
      occurs when information that should exist for an observation
      is unavailable.
    </p>

    <p>
      Instead of a recorded value,
      the dataset contains a blank,
      a special code,
      or a missing-data indicator.
    </p>

    <p>
      Example:
    </p>

    <div class="table-wrap">

      <table>
<caption>Participants with a missing value</caption>

        <thead>
          <tr>
            <th scope="col">Participant</th>
            <th scope="col">Age</th>
            <th scope="col">Income</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>P01</td>
            <td>32</td>
            <td>4200</td>
          </tr>

          <tr>
            <td>P02</td>
            <td>29</td>
            <td>Missing</td>
          </tr>

          <tr>
            <td>P03</td>
            <td>41</td>
            <td>5100</td>
          </tr>

        </tbody>

      </table>

    </div>

    <img src="{{ 'descriptive/images/complete-vs-missing-data.png' | relative_url }}" width="1000" height="500"
     alt="Complete versus missing data"
     style="margin-top:15px; max-width:100%; height:auto;">

<p>
Missing values create gaps in otherwise complete datasets.
</p>

    <p>
      Participant P02 did not provide income information.
    </p>

    <div class="concept-box">

      <strong>Key idea:</strong>

      <p>
        Missing data means information is unavailable,
        not that the value equals zero.
      </p>

    </div>

    <p>
  Missing values represent uncertainty about the true value,
  not the absence of a value.
</p>

    <h2>Why Do Missing Values Occur?</h2>

    <p>
      Missing values arise for many reasons.
    </p>

    <ul class="bullets">

      <li>Survey questions skipped by participants</li>

      <li>Data entry errors</li>

      <li>Measurement failures</li>

      <li>Equipment malfunctions</li>

      <li>Lost records</li>

      <li>Participant dropout</li>

      <li>Privacy concerns</li>

    </ul>

    <p>
      Missingness is a natural part of real-world data collection.
    </p>

    <h2>Missing Values Are Not Zeros</h2>

    <p>
      One of the most common mistakes is treating missing values as zero.
    </p>

    <p>
      Example:
    </p>

    <ul class="bullets">
      <li>Missing income ≠ $0 income</li>
      <li>Missing age ≠ 0 years old</li>
      <li>Missing blood pressure ≠ 0 mmHg</li>
    </ul>

    <img src="{{ 'descriptive/images/missing-vs-zero.png' | relative_url }}" width="900" height="400"
     alt="Missing values versus zero values"
     style="margin-top:15px; max-width:100%; height:auto;">

<p>
A value of zero contains information.
A missing value indicates unknown information.
</p>

    <p>
      A missing value means the true value is unknown.
    </p>

    <div class="example-box">

      <strong>Important:</strong>

      <p>
        Unknown and zero are fundamentally different concepts.
      </p>

    </div>

    <h2>How Missing Data Appears in Datasets</h2>

    <p>
      Different software packages use different representations.
    </p>

    <div class="table-wrap">

      <table>
<caption>How missing values are written in data files</caption>

        <thead>
          <tr>
            <th scope="col">Representation</th>
            <th scope="col">Example</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>Blank cell</td>
            <td>(empty)</td>
          </tr>

          <tr>
            <td>NA</td>
            <td>NA</td>
          </tr>

          <tr>
            <td>NULL</td>
            <td>NULL</td>
          </tr>

          <tr>
            <td>Special code</td>
            <td>-99 or 999</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      Analysts must understand how missing values are coded
      before performing calculations.
    </p>

    <div class="concept-box">

  <strong>Important insight:</strong>

  <p>
    Missing data affects not only the amount of information available,
    but also the reliability of conclusions drawn from the data.
  </p>

</div>

    <h2>Why Missing Data Matters</h2>

    <p>
      Missing values can affect:
    </p>

    <ul class="bullets">

      <li>Means</li>

      <li>Percentages</li>

      <li>Correlations</li>

      <li>Regression models</li>

      <li>Statistical tests</li>

      <li>Machine learning algorithms</li>

    </ul>

    <p>
      Ignoring missing values may produce misleading conclusions.
    </p>

    <h2>Example: Effect on a Mean</h2>

    <p>
      Consider the following incomes:
    </p>

    <div class="example-box">

      <p>
        3000, 3500, 4000, Missing
      </p>

    </div>

    <p>
      Most software drops the missing value and averages the rest:
    </p>

    <div class="formula-box">
Mean = (3000 + 3500 + 4000) / 3 = 3500
</div>

    <p>
      This is the mean of the three people who answered. Counting the missing income as zero gives
      10500 / 4 = 2625, which is wrong, because the income is unknown and not zero.
    </p>

    <p>
      Whether 3500 also describes all four people depends on <strong>why</strong> the value is missing.
      If the fourth person skipped the question because the income is high, say 10000, the mean of all four is
      20500 / 4 = 5125, and the available mean is far too low. Nothing in the three recorded values reveals this.
    </p>

    <h2>Why the Reason Matters</h2>

    <p>
      Statisticians distinguish three mechanisms:
    </p>

    <ul class="bullets">

      <li><strong>Missing completely at random (MCAR):</strong> missingness is unrelated to any value, for example a lost page. The available mean is correct on average, only less precise.</li>

      <li><strong>Missing at random (MAR):</strong> missingness depends only on values you did record, such as age. The available mean can be biased, but the recorded values can be used to correct it.</li>

      <li><strong>Missing not at random (MNAR):</strong> missingness depends on the unknown value itself, as with high incomes above. The data alone cannot repair the bias.</li>

    </ul>

    <p>
      The data at hand cannot prove which mechanism is at work, so report how many values are missing and what is known about the reason.
      The lesson <a href="/foundations/missing-data/">Missing Data</a> has an interactive laboratory that compares the three.
    </p>

    <h2>Reporting Missing Values</h2>

    <p>
      Good statistical practice requires reporting missing data explicitly.
    </p>

    <p>
      Example:
    </p>

    <div class="table-wrap">

      <table>
<caption>Valid and missing responses for each variable</caption>

        <thead>
          <tr>
            <th scope="col">Variable</th>
            <th scope="col">Valid Responses</th>
            <th scope="col">Missing Responses</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>Age</td>
            <td>195</td>
            <td>5</td>
          </tr>

          <tr>
            <td>Income</td>
            <td>180</td>
            <td>20</td>
          </tr>

          <tr>
            <td>Education</td>
            <td>198</td>
            <td>2</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      Reporting missingness improves transparency.
    </p>

    <p>
  For example, 20 missing income responses out of 200 participants
  corresponds to 10% missing data.
</p>

    <h2>Frequency Tables and Missing Values</h2>

    <p>
      Many statistical software packages provide two options:
    </p>

    <ul class="bullets">

      <li>Exclude missing values from calculations</li>

      <li>Display missing values as a separate category</li>

    </ul>

    <p>
      Example:
    </p>

    <div class="table-wrap">

      <table style="display:table;min-width:0;white-space:normal">
<caption>Percent and valid percent with missing responses</caption>

        <thead>
          <tr>
            <th scope="col">Response</th>
            <th scope="col">Frequency</th>
            <th scope="col">Percent</th>
            <th scope="col">Valid percent</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <th scope="row">Yes</th>
            <td>120</td>
            <td>60.0%</td>
            <td>64.9%</td>
          </tr>

          <tr>
            <th scope="row">No</th>
            <td>65</td>
            <td>32.5%</td>
            <td>35.1%</td>
          </tr>

          <tr>
            <th scope="row">Missing</th>
            <td>15</td>
            <td>7.5%</td>
            <td>—</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      The <strong>percent</strong> divides by all 200 people. The <strong>valid percent</strong> divides by the 185 who answered.
      Always say which one you report.
    </p>

    <p>
      The gap also shows how much is unknown. If all 15 missing people would have said No, the share of Yes is 120 / 200 = 60.0%.
      If all would have said Yes, it is 135 / 200 = 67.5%. Without further assumptions, the share among all 200 people lies between these limits.
    </p>

    <p>
      Including a missing category often helps assess data quality.
    </p>

    <p>
  However, missing values should generally not be treated
  as a meaningful response category unless there is a clear reason to do so.
</p>

    <h2>Missing Data Can Signal Problems</h2>

    <p>
      High levels of missing data may indicate:
    </p>

    <ul class="bullets">

      <li>Poor survey design</li>

      <li>Confusing questions</li>

      <li>Data collection issues</li>

      <li>Technical failures</li>

      <li>Participant reluctance</li>

    </ul>

    <p>
      Missingness itself can sometimes provide useful information.
    </p>

    <h2>Descriptive Statistics Comes First</h2>

    <p>
      Before applying advanced methods,
      analysts should always examine:
    </p>

    <ul class="bullets">

      <li>How much data is missing</li>

      <li>Which variables contain missing values</li>

      <li>Whether missingness appears systematic</li>

    </ul>

    <p>
      This is an important part of exploratory data analysis.
    </p>

    <h2>Modern Software Handles Missing Values Automatically</h2>

    <p>
      Programs such as:
    </p>

    <ul class="bullets">

      <li>SPSS</li>

      <li>R</li>

      <li>Python</li>

      <li>Excel</li>

      <li>SAS</li>

      <li>Stata</li>

    </ul>

    <p>
      include tools for identifying and handling missing data.
    </p>

    <p>
      However,
      understanding the concept remains more important than knowing the software commands.
    </p>

    <p>
      Defaults also differ. <code>mean()</code> in R returns <code>NA</code> when a value is missing, unless you set <code>na.rm = TRUE</code>.
      The <code>mean()</code> method in pandas skips missing values without a message.
      A code such as −99 is worse: until it is declared as missing, every program averages it as a real number.
    </p>

    <h2>Good Statistical Practice</h2>

    <p>
      Missing values should never be ignored blindly.
    </p>

    <p>
      Analysts should:
    </p>

    <ul class="bullets">

      <li>Identify missing values</li>

      <li>Report them clearly</li>

      <li>Understand why they occur</li>

      <li>Assess their potential impact</li>

    </ul>

    <p>
      Transparency about missing data is a hallmark of good statistical reporting.
    </p>

    <div class="concept-box">

  <strong>Key insight:</strong>

  <p>
    Before analyzing a dataset,
    always understand how much information is missing
    and where that missingness occurs.
  </p>

</div>

<h3>Python Example</h3>

<p>
This example counts missing values in a dataset.
</p>

<pre><code>import pandas as pd

data = pd.Series([25, 30, None, 28, None, 35])

data.isna().sum()
</code></pre>

<h3>R Example</h3>

<p>
This example counts missing values in a dataset.
</p>

<pre><code>x <- c(25, 30, NA, 28, NA, 35)

sum(is.na(x))
</code></pre>

    <!-- TAKEAWAYS -->
    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Missing values occur when information is unavailable</li>

        <li>Missing data is not the same as zero</li>

        <li>Missingness can arise from many sources</li>

        <li>Missing values can affect statistical summaries and conclusions</li>

        <li>Good practice requires reporting missing values explicitly</li>

        <li>The mean of the available values can be biased when missingness is related to the value</li>

        <li>Percent and valid percent use different denominators</li>

        <li>Examining missingness is an important part of descriptive analysis</li>

      </ul>

    </div>

    <!-- NAVIGATION -->
    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/descriptive/tabular-summaries/choosing-the-right-percentage/">
         ← Previous: Choosing the Right Percentage
      </a>

      <a class="btn"
         href="/descriptive/tabular-summaries/standard-table-layout-and-reporting/">
         Next: Standard Table Layout and Reporting →
      </a>

    </div>

  </div>

</section>
