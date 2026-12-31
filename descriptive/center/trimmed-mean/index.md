---
layout: default
title: Trimmed Mean
seo_title: "Trimmed Mean: Calculation and Use"
description: Learn what a trimmed mean is, how it reduces the influence of extreme values, and why it provides a compromise between the mean and median.
permalink: /descriptive/center/trimmed-mean/
sidebar: false
learning_resource: true
translation_pair: trimmed-mean
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_descriptive_center_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/descriptive/center/trimmed-mean/",
    label: "Trimmed Mean",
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

    <h1>Trimmed Mean</h1>

    <p><a href="/ar/descriptive/center/trimmed-mean/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: المتوسط المشذَّب</a></p>

    {% include lab-noscript.html %}

    <p class="lead">
      The arithmetic mean uses all observations,
      which makes it sensitive to outliers.
    </p>

    <p class="lead">
      The median is resistant to outliers,
      but it ignores much of the information contained in the dataset.
      The trimmed mean provides a compromise by removing extreme observations before calculating the mean.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/descriptive/center/weighted-mean/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/descriptive/center/winsorized-mean/">
         Next: Winsorized Mean →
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

        <li>Explain why trimmed means are used.</li>

        <li>Calculate a trimmed mean for a simple dataset.</li>

        <li>Describe how trimming reduces the influence of outliers.</li>

        <li>Compare the trimmed mean with the arithmetic mean and the median.</li>

        <li>Recognize situations where a trimmed mean is appropriate.</li>

      </ul>

    </div>

  </div>

</section>

  <div class="content-narrow">

    <h2>Why Was the Trimmed Mean Created?</h2>

    <p>
      The ordinary mean is strongly affected by unusually large or unusually small observations.
    </p>

    <p>
      In some datasets,
      a few extreme values can pull the mean away from where most observations are located.
    </p>

    <p>
      Statisticians developed the trimmed mean to reduce this problem.
    </p>

    <div class="concept-box">

      <strong>Key idea:</strong>

      <p>
        A trimmed mean removes a small percentage of the smallest and largest observations before calculating the mean.
      </p>

    </div>

    <h2>What Is a Trimmed Mean?</h2>

    <p>
      A <strong>trimmed mean</strong>
      is calculated by:
    </p>

    <ol>

      <li>Ordering the data.</li>

      <li>Removing a specified percentage of the smallest values.</li>

      <li>Removing the same percentage of the largest values.</li>

      <li>Computing the arithmetic mean of the remaining observations.</li>

    </ol>

    <p>
      The result is less sensitive to outliers than the ordinary mean.
    </p>

    <h2>A Simple Example</h2>

    <p>
      Consider the dataset:
    </p>

    <div class="example-box">

      <p>
        10, 11, 12, 13, 14, 15, 100
      </p>

    </div>

    <p>
      The value 100 is an extreme observation.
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
      The mean of 25 is much larger than most observations.
    </p>

    <h2>Applying a Trim</h2>

    <p>
      Suppose we remove:
    </p>

    <ul class="bullets">

      <li>The smallest observation (10)</li>

      <li>The largest observation (100)</li>

    </ul>

    <p>
      The remaining data become:
    </p>

    <div class="example-box">

      <p>
        11, 12, 13, 14, 15
      </p>

    </div>

    <p>
      The five remaining values add up to 11 + 12 + 13 + 14 + 15 = 65, so the trimmed mean is:
    </p>

    <div class="formula-box">

\[
\bar{x}_{\text{trimmed}}=\frac{65}{5}=13
\]

</div>

    <p>
      This value better reflects where most observations are located.
    </p>

    <img src="{{ 'descriptive/images/trimmed-mean-example.png' | relative_url }}" width="1000" height="450"
     alt="Dataset before and after trimming"
     style="margin-top:15px; max-width:100%; height:auto;">

<p>
The smallest and largest observations are removed before calculating the trimmed mean.
</p>

    <h2>How Much Data Should Be Trimmed?</h2>

    <img src="{{ 'descriptive/images/trimming-percentages.png' | relative_url }}" width="1000" height="300"
     alt="Illustration of common trimming percentages"
     style="margin-top:15px; max-width:100%; height:auto;">

<p>
Common trimming levels remove equal percentages from both ends of the ordered data.
</p>

    <p>
      There is no single rule.
    </p>

    <p>
      Common choices include:
    </p>

    <ul class="bullets">

      <li>5% trimmed mean</li>

      <li>10% trimmed mean</li>

      <li>20% trimmed mean</li>

    </ul>

    <p>
      The percentage refers to each tail of the distribution.
    </p>

    <h2>What Does a 10% Trim Mean?</h2>

    <p>
      A 10% trimmed mean removes:
    </p>

    <ul class="bullets">

      <li>10% of observations from the lower end</li>

      <li>10% of observations from the upper end</li>

    </ul>

    <p>
      The mean is then computed using the remaining 80% of observations.
    </p>

    <h2>A Compromise Between Mean and Median</h2>

    <p>
      The trimmed mean is often viewed as a compromise in how strongly it resists outliers.
    </p>

    <p>
      Its value does not have to lie between the other two.
      For 0, 1, 3, 4, 6 the mean is 2.8 and the median is 3, but removing the smallest and the largest value gives a trimmed mean of 2.67.
    </p>

    <div class="table-wrap">

      <table>
<caption>Use of the data and resistance to outliers</caption>

        <thead>

          <tr>
            <th scope="col">Measure</th>
            <th scope="col">Uses All Data?</th>
            <th scope="col">Resistant to Outliers?</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Mean</td>
            <td>Yes</td>
            <td>No</td>
          </tr>

          <tr>
            <td>Trimmed Mean</td>
            <td>Mostly</td>
            <td>Partially</td>
          </tr>

          <tr>
            <td>Median</td>
            <td>No</td>
            <td>Yes</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>Why Not Always Use the Median?</h2>

    <p>
      The median is extremely resistant to outliers,
      but it ignores the actual magnitudes of many observations.
    </p>

    <p>
      The trimmed mean still uses most of the data.
    </p>

    <p>
      This often allows it to estimate center more efficiently than the median.
    </p>

    <h2>Robust Statistics</h2>

    <p>
      The trimmed mean belongs to a family of methods known as
      <strong>robust statistics</strong>.
    </p>

    <p>
      Robust methods are designed to perform well even when unusual observations are present.
    </p>

    <p>
      Modern data analysis frequently relies on robust techniques.
    </p>

    <div class="concept-box">

<strong>Remember:</strong>

<p>

A statistic is considered <strong>robust</strong> if it continues to provide reliable results even when the data contain outliers or deviate from ideal assumptions.

</p>

</div>

    <h2>Advantages of the Trimmed Mean</h2>

    <ul class="bullets">

      <li>Less affected by outliers</li>

      <li>Uses most observations</li>

      <li>Varies less from sample to sample than the ordinary mean when the tails are heavy (for normal data it varies more)</li>

      <li>Often gives a stable summary of skewed data</li>

      <li>Widely used in robust statistics</li>

    </ul>

    <h2>Limitations of the Trimmed Mean</h2>

    <ul class="bullets">

      <li>Requires selecting a trimming percentage</li>

      <li>Some information is discarded</li>

      <li>Different trim levels may produce different results</li>

      <li>Less familiar than the ordinary mean</li>

    </ul>

    <h2>Trimmed Mean and Skewed Data</h2>

    <img src="{{ 'descriptive/images/trimmed-mean-robustness.png' | relative_url }}" width="900" height="500"
     alt="Trimmed mean is less affected by an outlier"
     style="margin-top:15px; max-width:100%; height:auto;">

<p>
The trimmed mean is less influenced by extreme values than the arithmetic mean.
</p>

    <p>
      In highly skewed distributions,
      a trimmed mean can provide a more representative summary than the arithmetic mean.
    </p>

    <p>
      It reduces the influence of extreme tails while retaining most observations.
    </p>

    <div class="warning-box">

      <strong>Different target:</strong>

      <p>
        In a skewed distribution, the trimmed mean, the mean and the median describe different quantities.
        A trimmed mean is not an estimate of the population mean in that case.
        Report which measure you used and the trimming percentage.
      </p>

    </div>

    <h2>Applications of Trimmed Means</h2>

    <p>
      Trimmed means are used in:
    </p>

    <ul class="bullets">

      <li>Research studies</li>

      <li>Psychology</li>

      <li>Economics</li>

      <li>Quality control</li>

      <li>Sports judging systems</li>

      <li>Robust statistical analysis</li>

    </ul>

    <p>
      In some judged competitions,
      unusually high and low scores may be removed before averaging.
    </p>

    <p>
      This is essentially a trimmed mean.
    </p>

    <h2>Mean, Median, and Trimmed Mean</h2>

    <img src="{{ 'descriptive/images/mean-trimmed-median-comparison.png' | relative_url }}" width="900" height="500"
     alt="Comparison of mean, trimmed mean, and median"
     style="margin-top:15px; max-width:100%; height:auto;">

<p>
The trimmed mean usually falls between the arithmetic mean and the median when outliers are present.
</p>

    <p>
      These three measures form a useful progression:
    </p>

    <ul class="bullets">

      <li>Mean → uses all observations</li>

      <li>Trimmed Mean → removes a few extremes</li>

      <li>Median → relies only on position</li>

    </ul>

    <p>
      As resistance increases,
      sensitivity to outliers decreases.
    </p>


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

    <h2>Trimmed Mean vs Winsorized Mean</h2>

    <p>
      The trimmed mean removes extreme observations entirely.
    </p>

    <p>
      The next lesson introduces the
      <strong>winsorized mean</strong>,
      which takes a different approach.
    </p>

    <p>
      Instead of removing extreme values,
      it replaces them with less extreme values before averaging.
    </p>

    <h2>Common Mistakes</h2>

<div class="warning-box">

  <ul class="bullets">

    <li>Removing observations without first sorting the data.</li>

    <li>Using different trimming percentages for the lower and upper tails unless there is a justified reason.</li>

    <li>Trimming too many observations, which may discard valuable information.</li>

    <li>Confusing a trimmed mean with a winsorized mean.</li>

    <li>Assuming a trimmed mean completely eliminates the effect of unusual observations.</li>

  </ul>

</div>

<h2>Calculating a Trimmed Mean in SPSS</h2>

<p>
SPSS can compute trimmed means automatically as part of several descriptive procedures.
A common choice is the 5% trimmed mean, which removes the lowest and highest 5% of observations before calculating the average.
When 5% of the sample size is not a whole number, programs may treat the partial observation differently
(R and SciPy round the number removed down), so small-sample results can differ slightly between programs.
</p>

<div class="step-box">

  <h3>Using Explore</h3>

  <ol>

    <li>Select <strong>Analyze → Descriptive Statistics → Explore...</strong>.</li>

    <li>Move the numerical variable into the <strong>Dependent List</strong>.</li>

    <li>Click <strong>Statistics...</strong> if needed and ensure descriptive statistics are selected.</li>

    <li>Click <strong>OK</strong>.</li>

  </ol>

</div>

<div class="tip-box">

<strong>Interpretation Tip:</strong>

<p>

Compare the trimmed mean with the arithmetic mean. A noticeable difference suggests that extreme observations are pulling the ordinary mean to one side. Similar values do not show that outliers are harmless, because outliers on both sides can cancel. For −100, 10, 11, 12, 13, 14, 124 the mean and the 20% trimmed mean are both 12, but the standard deviation is 64.7, compared with 1.6 for the five middle values. The mean is then very imprecise, so always look at a plot as well.

</p>

</div>

<h3>Python Example</h3>

<p>
This example compares the arithmetic mean with a 20% trimmed mean.
With n = 7, a 20% trim removes 7 × 0.20 = 1.4 observations from each end,
which SciPy rounds down to 1, so the result is 13.
</p>

<pre><code>from scipy.stats import trim_mean
import numpy as np

scores = [10,11,12,13,14,15,100]

print("Mean =", np.mean(scores))                         # 25.0
print("20% Trimmed Mean =", trim_mean(scores, 0.20))     # 13.0
print("10% Trimmed Mean =", trim_mean(scores, 0.10))     # 25.0 (0.7 rounds down to 0)
</code></pre>

<p>
The last line shows why small samples need care:
with only seven observations, a 10% trim removes nothing.
</p>

<h3>R Example</h3>

<p>
This example compares the arithmetic mean with a 20% trimmed mean.
R also removes the rounded-down number of observations, floor(7 × 0.20) = 1, from each end.
</p>

<pre><code>scores <- c(10,11,12,13,14,15,100)

mean(scores)               # 25

mean(scores, trim = 0.20)  # 13
</code></pre>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>A trimmed mean removes extreme observations before averaging</li>

        <li>It reduces the influence of outliers</li>

        <li>Common trim levels include 5%, 10%, and 20%</li>

        <li>The trimmed mean balances efficiency and robustness</li>

        <li>It uses more information than the median</li>

        <li>It is less sensitive to outliers than the ordinary mean</li>

        <li>The trimmed mean is an important tool in robust statistics</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/descriptive/center/weighted-mean/">
         ← Previous: Weighted Mean
      </a>

      <a class="btn"
         href="/descriptive/center/winsorized-mean/">
         Next: Winsorized Mean →
      </a>

    </div>

  </div>

</section>
