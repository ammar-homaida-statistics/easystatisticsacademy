---
layout: default
title: Winsorized Mean
seo_title: "Winsorized Mean: Calculation and Use"
description: Learn what the winsorized mean is, how it reduces the influence of extreme values, and how it differs from the trimmed mean.
permalink: /descriptive/center/winsorized-mean/
sidebar: false
learning_resource: true
translation_pair: winsorized-mean
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_descriptive_center_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/descriptive/center/winsorized-mean/",
    label: "Winsorized Mean",
    ts: Date.now()
  }));
  } catch (_) {
    // Browsers may disable persistence; lesson content must still work.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Descriptive Statistics</span>
      <span class="badge">Block 4</span>
      <span class="badge">Center</span>
      <span class="badge">Robust Statistics</span>
    </div>

    <h1>Winsorized Mean</h1>

    <p><a href="/ar/descriptive/center/winsorized-mean/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: المتوسط المُونْسَر</a></p>

    {% include lab-noscript.html %}

    <p class="lead">
      The trimmed mean reduces the impact of extreme observations by removing them.
    </p>

    <p class="lead">
      The winsorized mean takes a different approach.
      Instead of discarding extreme values,
      it replaces them with less extreme values before calculating the mean.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/descriptive/center/trimmed-mean/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/descriptive/center/center-for-ordinal-data/">
         Next: Center for Ordinal Data →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section class="section">

<!-- LEARNING OBJECTIVES -->

<section class="section section-slim">

  <div class="content-narrow">

    <div class="objectives-box">

      <h2>Learning Objectives</h2>

      <p>By the end of this lesson, you should be able to:</p>

      <ul class="bullets">

        <li>Explain the purpose of a winsorized mean.</li>

        <li>Describe how winsorization modifies extreme values.</li>

        <li>Calculate a winsorized mean for a simple dataset.</li>

        <li>Compare winsorized and trimmed means.</li>

        <li>Identify situations where winsorization is appropriate.</li>

      </ul>

    </div>

  </div>

</section>

  <div class="content-narrow">

    <h2>Why Was the Winsorized Mean Developed?</h2>

    <p>
      Extreme values can strongly influence the arithmetic mean.
    </p>

    <p>
      The trimmed mean addresses this problem by removing observations from both tails of the distribution.
    </p>

    <p>
      However,
      some analysts prefer not to discard data completely.
    </p>

    <p>
      The winsorized mean was developed as an alternative that retains all observations while limiting the influence of extreme values.
    </p>

    <div class="concept-box">

      <strong>Key idea:</strong>

      <p>
        A winsorized mean replaces extreme observations with less extreme values before computing the mean.
      </p>

    </div>

    <h2>What Does "Winsorized" Mean?</h2>

    <p>
      Winsorization is a process that modifies extreme observations.
    </p>

    <p>
      Rather than deleting observations,
      values beyond a chosen cutoff are replaced by the nearest remaining value.
    </p>

    <p>
      The dataset keeps the same number of observations,
      but extreme values become less influential.
    </p>

    <p>
Unlike trimming, no observations are discarded; only their values are modified at the chosen cutoffs.
</p>

    <h2>A Simple Example</h2>

    <p>
      Consider the ordered dataset:
    </p>

    <div class="example-box">

      <p>
        10, 11, 12, 13, 14, 15, 100
      </p>

    </div>

    <p>
      The value 100 is much larger than the rest of the observations.
    </p>

    <p>
      The seven values add up to 10 + 11 + 12 + 13 + 14 + 15 + 100 = 175, so the ordinary mean is:
    </p>

    <div class="formula-box">

\[
\bar{x}=\frac{175}{7}=25
\]

</div>

    <p>
      The mean of 25 is strongly influenced by the outlier.
    </p>

    <h2>Applying Winsorization</h2>

    <p>
      Suppose we winsorize one observation from each tail.
    </p>

    <p>
      The smallest value:
    </p>

    <div class="example-box">

      <p>
        10
      </p>

    </div>

    <p>
      is replaced by the next smallest value:
    </p>

    <div class="example-box">

      <p>
        11
      </p>

    </div>

    <p>
      The largest value:
    </p>

    <div class="example-box">

      <p>
        100
      </p>

    </div>

    <p>
      is replaced by the next largest value:
    </p>

    <div class="example-box">

      <p>
        15
      </p>

    </div>

    <p>
      The winsorized dataset becomes:
    </p>

    <div class="example-box">

      <p>
        11, 11, 12, 13, 14, 15, 15
      </p>

    </div>

    <p>
      The winsorized values add up to 11 + 11 + 12 + 13 + 14 + 15 + 15 = 91, so the winsorized mean is:
    </p>

    <div class="formula-box">

\[
\bar{x}_{\text{winsorized}}=\frac{91}{7}=13
\]

</div>

    <p>
      This result is much closer to the center of the majority of observations.
    </p>

    <img src="{{ 'descriptive/images/winsorization-example.png' | relative_url }}" width="1000" height="450"
     alt="Dataset before and after winsorization"
     style="margin-top:15px; max-width:100%; height:auto;">

<p>
Winsorization keeps all observations but replaces extreme values with the nearest remaining values.
</p>

    <h2>Trimmed Mean vs Winsorized Mean</h2>

    <img src="{{ 'descriptive/images/trimmed-vs-winsorized.png' | relative_url }}" width="1200" height="350"
     alt="Comparison of trimmed and winsorized means"
     style="margin-top:15px; max-width:100%; height:auto;">

<p>
Trimmed means remove observations, whereas winsorized means replace them while keeping the sample size unchanged.
</p>

    <p>
      These two methods are closely related,
      but they are not identical.
    </p>

    <div class="table-wrap">

      <table>
<caption>Trimmed mean and winsorized mean compared</caption>

        <thead>

          <tr>
            <th scope="col">Trimmed Mean</th>
            <th scope="col">Winsorized Mean</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Removes extreme observations</td>
            <td>Replaces extreme observations</td>
          </tr>

          <tr>
            <td>Reduces sample size</td>
            <td>Keeps sample size unchanged</td>
          </tr>

          <tr>
            <td>Discards some data</td>
            <td>Retains all observations</td>
          </tr>

          <tr>
            <td>Robust</td>
            <td>Robust</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>Why Keep All Observations?</h2>

    <p>
      In some analyses,
      retaining the original sample size is desirable.
    </p>

    <p>
      Winsorization allows every observation to remain in the dataset,
      while reducing the influence of unusual values.
    </p>

    <p>
      This can improve stability without removing information completely.
    </p>

    <h2>Common Winsorization Levels</h2>

    <p>
      As with trimming,
      common levels include:
    </p>

    <ul class="bullets">

      <li>5% winsorization</li>

      <li>10% winsorization</li>

      <li>20% winsorization</li>

    </ul>

    <p>
      The percentage indicates how much of each tail is modified.
    </p>

    <h2>Robustness</h2>

    <p>
      The winsorized mean is considered a
      <strong>robust measure of center</strong>.
    </p>

    <p>
      Robust statistics are designed to perform well when unusual observations are present.
    </p>

    <p>
      Winsorization reduces sensitivity to extreme values while preserving most of the information in the dataset.
    </p>

    <h2>Advantages of the Winsorized Mean</h2>

    <ul class="bullets">

      <li>Reduces the influence of outliers</li>

      <li>Retains all observations</li>

      <li>Maintains sample size</li>

      <li>Provides a more stable average</li>

      <li>Useful in robust statistical methods</li>

    </ul>

    <h2>Limitations of the Winsorized Mean</h2>

    <ul class="bullets">

      <li>Requires choosing a winsorization level</li>

      <li>Modifies original observations</li>

      <li>Less familiar than the arithmetic mean</li>

      <li>Different cutoff choices can produce different results</li>

    </ul>

    <h2>When Is Winsorization Useful?</h2>

    <p>
      Winsorization is often useful when:
    </p>

    <ul class="bullets">

      <li>Extreme values exist</li>

      <li>Data quality is uncertain</li>

      <li>Outliers may dominate the mean</li>

      <li>A robust summary is needed</li>

    </ul>

    <p>
      It is particularly common in finance,
      economics,
      and applied research.
    </p>

    <h2>Winsorization in Financial Data</h2>

    <img src="{{ 'descriptive/images/winsorized-finance.png' | relative_url }}" width="900" height="500"
     alt="Financial returns before and after winsorization"
     style="margin-top:15px; max-width:100%; height:auto;">

<p>
Winsorization reduces the influence of unusually large gains and losses while preserving the number of observations.
</p>

    <p>
      Financial returns sometimes contain unusually large gains or losses.
    </p>

    <p>
      Analysts may winsorize returns before computing averages to prevent a small number of extreme observations from dominating results.
    </p>

    <p>
      This often produces more stable summaries.
    </p>

    <h2>Mean, Trimmed Mean, and Winsorized Mean</h2>

    <img src="{{ 'descriptive/images/mean-vs-winsorized.png' | relative_url }}" width="900" height="500"
     alt="Mean and winsorized mean comparison"
     style="margin-top:15px; max-width:100%; height:auto;">

<p>
Replacing extreme observations reduces their influence while retaining all data points.
</p>

    <div class="table-wrap">

      <table>
<caption>How each mean treats outliers</caption>

        <thead>

          <tr>
            <th scope="col">Measure</th>
            <th scope="col">Treatment of Outliers</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Mean</td>
            <td>Uses all observations unchanged</td>
          </tr>

          <tr>
            <td>Trimmed Mean</td>
            <td>Removes extreme observations</td>
          </tr>

          <tr>
            <td>Winsorized Mean</td>
            <td>Replaces extreme observations</td>
          </tr>

        </tbody>

      </table>

    </div>

    <!-- ROBUST CENTER EXPLORER -->
    <div class="concept-box" id="esa-rc-lab" aria-labelledby="esa-rc-title" style="min-width:0;overflow-wrap:anywhere">
      <h3 id="esa-rc-title">Interactive Explorer: Mean, Median, Trimmed Mean and Winsorized Mean</h3>
      <p>Enter your own data and choose a trimming proportion. With n observations and proportion γ, the explorer handles k = ⌊nγ⌋ observations in each tail, the same rule used by R (<code>mean(x, trim = γ)</code>) and SciPy (<code>trim_mean</code>, <code>mstats.winsorize</code>). The <strong>trimmed mean</strong> drops those 2k values; the <strong>winsorized mean</strong> replaces them with the nearest remaining values and keeps all n.</p>
      <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
        <label style="flex:1 1 240px">Data (3–200 values)
          <textarea id="esa-rc-data" rows="2" dir="ltr" style="width:100%" aria-describedby="esa-rc-help">10, 11, 12, 13, 14, 15, 100</textarea></label>
        <label style="flex:0 1 150px">Trimming proportion γ (each tail)
          <select id="esa-rc-trim" dir="ltr" style="width:100%">
            <option value="0">0%</option><option value="0.05">5%</option><option value="0.1">10%</option><option value="0.15">15%</option>
            <option value="0.2" selected>20%</option><option value="0.25">25%</option><option value="0.3">30%</option><option value="0.4">40%</option>
          </select></label>
        <button type="button" class="btn" id="esa-rc-run">Calculate</button>
        <button type="button" class="btn btn-outline" id="esa-rc-reset">Reset</button>
      </div>
      <p id="esa-rc-help"><small>Separate values with commas, spaces or semicolons and use a period as the decimal separator. Values must be finite, with absolute value at most one billion.</small></p>
      <p id="esa-rc-status" role="status" aria-live="polite"></p>
      <p id="esa-rc-k"></p>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Four measures of center for your data">
        <table style="width:100%">
          <caption>Measures of center for your data</caption>
          <thead><tr><th scope="col">Measure</th><th scope="col">Value</th></tr></thead>
          <tbody id="esa-rc-table" dir="ltr"></tbody>
        </table>
      </div>
      <figure style="margin:0;max-width:420px">
        <svg id="esa-rc-chart" viewBox="0 0 360 200" role="img" aria-label="Sorted values with the positions of the four measures" dir="ltr" style="width:100%;height:auto"></svg>
        <figcaption>Filled dots: values used by the trimmed mean. Open dots: values removed by trimming (and replaced by winsorizing). Vertical lines: mean (solid), median (dashed), trimmed mean (dotted) and winsorized mean (dash-dot). Repeated values are stacked.</figcaption>
      </figure>
      <h4>How much do the estimates vary from sample to sample?</h4>
      <p>The second part draws 2,000 samples of size n from a normal distribution in which a proportion ε of the observations come from a much wider normal distribution (a <strong>contaminated normal</strong>). The distribution is symmetric about 0, so all four measures estimate the same centre, 0, and their standard deviations can be compared fairly. Efficiency compares each measure with the mean: Var(mean) ÷ Var(measure). Values above 1 mean a more precise estimate than the mean. The trimming proportion above is used here too.</p>
      <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
        <label style="flex:1 1 100px">Sample size n
          <input id="esa-rc-n" type="number" min="5" max="100" step="1" value="20" dir="ltr" style="width:100%;max-width:120px"></label>
        <label style="flex:1 1 130px">Contamination ε
          <select id="esa-rc-eps" dir="ltr" style="width:100%;max-width:140px"><option value="0">0 (pure normal)</option><option value="0.05">0.05</option><option value="0.1" selected>0.10</option><option value="0.2">0.20</option></select></label>
        <label style="flex:1 1 130px">SD of contaminating values
          <select id="esa-rc-outsd" dir="ltr" style="width:100%;max-width:140px"><option value="3">3</option><option value="10" selected>10</option></select></label>
        <label style="flex:1 1 100px">Seed
          <input id="esa-rc-seed" type="number" min="1" max="999999" step="1" value="114" dir="ltr" style="width:100%;max-width:120px"></label>
        <button type="button" class="btn" id="esa-rc-simrun">Simulate</button>
      </div>
      <p id="esa-rc-simstatus" role="status" aria-live="polite"></p>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Sampling variability of the four measures">
        <table style="min-width:360px;width:100%">
          <caption>2,000 simulated samples: average estimate, standard deviation and efficiency relative to the mean</caption>
          <thead><tr><th scope="col">Measure</th><th scope="col">Average</th><th scope="col">SD</th><th scope="col">Efficiency</th></tr></thead>
          <tbody id="esa-rc-simtable" dir="ltr"></tbody>
        </table>
      </div>
      <p>With the default settings (n = 20, γ = 20%, seed 114) and pure normal data (ε = 0), the mean is the most precise: the SDs are 0.224 for the mean, 0.240 for the 20% trimmed mean, 0.236 for the 20% winsorized mean and 0.275 for the median (efficiencies 0.87, 0.90 and 0.67). With 10% contamination from a normal with SD 10, the mean's SD rises to 0.739, while the trimmed mean (0.277), winsorized mean (0.285) and median (0.305) are about six to seven times as efficient. Robust measures give up a little precision when the data are clean in exchange for large gains when they are not. These results were checked against an independent NumPy simulation with 100,000 samples (SDs within 3%), and the four measures were checked against NumPy and SciPy on 400 random data sets at every trimming level.</p>
    </div>
    <script src="/js/robust-center-lab.js" defer></script>

    <h2>Common Mistakes</h2>

<div class="warning-box">

  <ul class="bullets">

    <li>Confusing winsorization with trimming.</li>

    <li>Replacing extreme values before sorting the data.</li>

    <li>Choosing a winsorization level without justification.</li>

    <li>Assuming winsorization removes outliers from the dataset.</li>

    <li>Believing winsorization completely eliminates the influence of unusual observations.</li>

  </ul>

</div>

    <h2>Choosing Among Them</h2>

    <p>
      There is no universally best measure.
    </p>

    <p>
      The choice depends on:
    </p>

    <ul class="bullets">

      <li>The purpose of the analysis</li>

      <li>The amount of skewness</li>

      <li>The presence of outliers</li>

      <li>The need for robustness</li>

    </ul>

    <p>
      Skilled analysts often examine multiple summaries before drawing conclusions.
    </p>

    <h2>Looking Ahead</h2>

    <p>
      So far,
      the measures of center in this block have focused primarily on numerical data.
    </p>

    <p>
      The next lesson examines how center should be described when data are ordinal rather than numerical.
    </p>

    <p>
      This highlights the important connection between measurement scales and statistical summaries.
    </p>

    <h2>Winsorization in SPSS</h2>

<p>
Unlike the trimmed mean, SPSS does not provide a built-in procedure for calculating a winsorized mean.
Winsorization is typically performed by creating a new variable in which extreme values are replaced before calculating descriptive statistics.
</p>

<div class="step-box">

  <h3>General Procedure</h3>

  <ol>

    <li>Identify the lower and upper cutoff values (for example, the 5th and 95th percentiles).</li>

    <li>Create a new variable using <strong>Transform → Compute Variable...</strong>.</li>

    <li>Replace values below the lower cutoff with the lower cutoff value.</li>

    <li>Replace values above the upper cutoff with the upper cutoff value.</li>

    <li>Calculate the arithmetic mean of the new winsorized variable using <strong>Analyze → Descriptive Statistics → Descriptives</strong>.</li>

  </ol>

    <div class="warning-box">
      <strong>Two kinds of winsorizing:</strong>
      <p>
        This procedure clips values at percentiles. The explorer above, R code that replaces a fixed number of values, and SciPy's <code>mstats.winsorize</code> instead replace the ⌊nγ⌋ most extreme values in each tail with the nearest remaining observed value. In small samples the two approaches can disagree. For the seven scores, clipping at the 5th and 95th percentiles (10.3 and 74.5 with NumPy's default percentile definition) gives a mean of 21.4, whereas count-based 5% winsorizing changes nothing, because ⌊7 × 0.05⌋ = 0, and the mean stays 25. Percentile values also depend on the software's percentile definition. Report which method and which level you used.
      </p>
    </div>

</div>

<div class="tip-box">

<strong>Interpretation Tip:</strong>

<p>

Compare the winsorized mean with the ordinary mean. A substantial difference suggests that extreme observations have an important influence on the original average.

</p>

</div>

<h3>Python Example</h3>

<p>
This example manually winsorizes the smallest and largest observations before calculating the mean.
</p>

<pre><code>import numpy as np

scores = np.array([10,11,12,13,14,15,100])

winsorized = np.array([11,11,12,13,14,15,15])

print("Mean =", np.mean(scores))
print("Winsorized Mean =", np.mean(winsorized))

# The same result with SciPy: 20% of 7 is 1.4, rounded down to 1 value per tail
from scipy.stats.mstats import winsorize
print(winsorize(scores, limits=(0.2, 0.2)).mean())   # 13.0
</code></pre>

<h3>R Example</h3>

<p>
This example manually creates a winsorized dataset and compares the resulting mean.
</p>

<pre><code>scores <- c(10,11,12,13,14,15,100)

winsorized <- c(11,11,12,13,14,15,15)

mean(scores)

mean(winsorized)
</code></pre>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>The winsorized mean reduces the influence of extreme observations</li>

        <li>Extreme values are replaced rather than removed</li>

        <li>The sample size remains unchanged</li>

        <li>Winsorized means are robust measures of center</li>

        <li>Winsorization is common in applied statistical analysis</li>

        <li>The winsorized mean differs from the trimmed mean in how it handles outliers</li>

        <li>Robust methods help produce more stable summaries when unusual observations are present</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/descriptive/center/trimmed-mean/">
         ← Previous: Trimmed Mean
      </a>

      <a class="btn"
         href="/descriptive/center/center-for-ordinal-data/">
         Next: Center for Ordinal Data →
      </a>

    </div>

  </div>

</section>
