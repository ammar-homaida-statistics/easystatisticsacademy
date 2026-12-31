---
layout: default
title: Symmetry and Skewness
description: Learn how statisticians describe the balance of a distribution and how skewness helps reveal important patterns in data.
permalink: /descriptive/shape/symmetry-and-skewness/
sidebar: false
math: true
learning_resource: true
translation_pair: symmetry-and-skewness
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_descriptive_shape_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/descriptive/shape/symmetry-and-skewness/",
    label: "Symmetry and Skewness",
    ts: Date.now()
  }));
  } catch (_) {
    // Storage may be disabled; lesson content remains accessible.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Descriptive Statistics</span>
      <span class="badge">Block 6</span>
      <span class="badge">Shape</span>
      <span class="badge">Core Concept</span>
    </div>

    <h1>Symmetry and Skewness</h1>
{% include lab-noscript.html %}
    <p><a href="/ar/descriptive/shape/symmetry-and-skewness/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: التماثل والالتواء</a></p>

    <p class="lead">
      One of the first questions statisticians ask about a distribution is whether it is balanced around its center.
    </p>

    <p class="lead">
      Symmetry and skewness describe how observations are distributed on either side of the center and provide some of the most important clues about the shape of data.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/descriptive/shape/why-shape-matters/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/descriptive/shape/skewness-and-center-choice/">
         Next: Skewness and Center Choice →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section class="section">

  <div class="content-narrow">

    <h2>What Is Symmetry?</h2>

    <p>
      A distribution is said to be
      <strong>symmetric</strong>
      when its left and right sides are approximately mirror images of one another.
    </p>

    <p>
      Observations are distributed similarly on both sides of the center.
    </p>

    <p>
      The overall shape appears balanced.
    </p>

    <div class="concept-box">

      <strong>Key idea:</strong>

      <p>
        A symmetric distribution has approximately equal shape on both sides of its center.
      </p>

    </div>

    <h2>Visualizing Symmetry</h2>

    <p>
      Imagine folding a histogram down the middle.
    </p>

    <p>
      If the left and right sides line up reasonably well,
      the distribution is approximately symmetric.
    </p>

    <p>
      Perfect symmetry is uncommon in real-world data,
      but many distributions are approximately symmetric.
    </p>

    <h2>Examples of Symmetric Data</h2>

    <p>
      Distributions that are often approximately symmetric include:
    </p>

    <ul class="bullets">

      <li>Adult heights</li>

      <li>Many measurement errors</li>

      <li>Some examination scores</li>

      <li>Certain biological measurements</li>

    </ul>

    <p>
      Symmetry matters because several common summaries and methods behave best when distributions are reasonably balanced: the mean is a good summary of center, and normal-based methods for small samples are more accurate.
    </p>

    <h2>What Is Skewness?</h2>

    <p>
      Not all distributions are balanced.
    </p>

    <p>
      Some distributions have one side that stretches farther than the other.
    </p>

    <p>
      This lack of symmetry is called
      <strong>skewness</strong>.
    </p>

    <div class="concept-box">

      <strong>Key idea:</strong>

      <p>
        Skewness describes the direction and degree of asymmetry in a distribution.
      </p>

    </div>

    <h2>Understanding Tails</h2>

    <p>
      When discussing skewness,
      statisticians focus on the tails of a distribution.
    </p>

    <p>
      Tails are the regions where relatively few observations occur.
    </p>

    <p>
      The direction of the longer tail determines the direction of skewness.
    </p>

    <h2>Right-Skewed Distributions</h2>

    <p>
      A distribution is
      <strong>right-skewed</strong>
      when the tail extends farther to the right.
    </p>

    <p>
      Most observations cluster on the lower end,
      while a smaller number of unusually large observations stretch the distribution toward larger values.
    </p>

    <div class="example-box">

      <p>
        Typical examples:
      </p>

      <ul>
        <li>Household income</li>
        <li>Personal wealth</li>
        <li>Property values</li>
        <li>Hospital stay durations</li>
      </ul>

    </div>

    <p>
      A few very large values create the long right tail.
    </p>

    <h2>Why Income Is Often Right-Skewed</h2>

    <p>
      Most people earn moderate incomes.
    </p>

    <p>
      A relatively small number earn extremely large incomes.
    </p>

    <p>
      Those large values stretch the distribution to the right,
      producing positive skewness.
    </p>

    <h2>Left-Skewed Distributions</h2>

    <p>
      A distribution is
      <strong>left-skewed</strong>
      when the tail extends farther to the left.
    </p>

    <p>
      Most observations cluster near higher values,
      while a smaller number of unusually low observations create a long left tail.
    </p>

    <div class="example-box">

      <p>
        Typical examples:
      </p>

      <ul>
        <li>Very easy exam scores</li>
        <li>Retirement ages in some populations</li>
        <li>Product quality ratings near the maximum score</li>
      </ul>

    </div>

    <h2>A Common Source of Confusion</h2>

    <p>
      Students often identify skewness by looking at where most observations are located.
    </p>

    <p>
      This approach can be misleading.
    </p>

    <div class="example-box">

      <strong>Important Rule:</strong>

      <p>
        The direction of skewness is determined by the direction of the longer tail, not by where most observations are located.
      </p>

    </div>

    <h2>Symmetric vs Skewed Distributions</h2>

    <div class="table-wrap">

      <table>
<caption>Symmetric and skewed distributions compared</caption>

        <thead>

          <tr>
            <th scope="col">Characteristic</th>
            <th scope="col">Symmetric</th>
            <th scope="col">Skewed</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Balance</td>
            <td>Approximately equal</td>
            <td>Unequal</td>
          </tr>

          <tr>
            <td>Tails</td>
            <td>Similar length</td>
            <td>One tail longer</td>
          </tr>

          <tr>
            <td>Mean and Median</td>
            <td>Often similar</td>
            <td>Often different</td>
          </tr>

          <tr>
            <td>Shape</td>
            <td>Balanced</td>
            <td>Asymmetric</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>Degrees of Skewness</h2>

    <p>
      Skewness is not simply present or absent.
    </p>

    <p>
      A distribution may be:
    </p>

    <ul class="bullets">

      <li>Approximately symmetric</li>

      <li>Slightly skewed</li>

      <li>Moderately skewed</li>

      <li>Highly skewed</li>

    </ul>

    <p>
      The strength of the asymmetry determines the degree of skewness.
    </p>

    <h2>Measuring Skewness with a Number</h2>

    <p>
      A histogram shows skewness; a <strong>skewness coefficient</strong> measures it. The most common coefficients are based on the third power of the deviations from the mean. Cubing keeps the sign of each deviation, so large deviations in the right tail make the coefficient positive and large deviations in the left tail make it negative. A symmetric distribution has skewness 0.
    </p>

    <p>
      With \(\bar x\) the sample mean, \(s\) the sample standard deviation (divisor \(n-1\)) and the moments
    </p>

\[
m_r=\frac{1}{n}\sum_{i=1}^{n}(x_i-\bar x)^r ,
\]

    <p>
      software reports one of three closely related coefficients:
    </p>

\[
g_1=\frac{m_3}{m_2^{3/2}}
\]

\[
G_1=g_1\,\frac{\sqrt{n(n-1)}}{n-2}
\]

\[
b_1=\frac{m_3}{s^{3}}=g_1\left(\frac{n-1}{n}\right)^{3/2}
\]

    <p>
      For a sample of size n, the three always have the same sign and are ordered \(b_1&lt;g_1&lt;G_1\) in absolute value (unless they are all 0). They differ noticeably only in small samples; for n = 100 the factors relating them are within about 2% of 1.
    </p>

    <div class="table-wrap">
      <table>
        <caption>Which coefficient common software reports</caption>
        <thead>
          <tr><th scope="col">Coefficient</th><th scope="col">Software (default unless noted)</th></tr>
        </thead>
        <tbody>
          <tr><td>g₁</td><td>Python SciPy <code>scipy.stats.skew(x)</code> (default <code>bias=True</code>); R <code>e1071::skewness(x, type = 1)</code></td></tr>
          <tr><td>G₁</td><td>SciPy <code>skew(x, bias=False)</code>; pandas <code>Series.skew()</code>; R <code>e1071::skewness(x, type = 2)</code></td></tr>
          <tr><td>b₁</td><td>R <code>e1071::skewness(x)</code> (default <code>type = 3</code>)</td></tr>
        </tbody>
      </table>
    </div>

    <p>
      Always state which coefficient you report, because two programs can give different values for the same data. For the data 2, 3, 3, 4, 4, 5, 6, 7, 9, 15 (n = 10): g₁ = 1.438, G₁ = 1.705 and b₁ = 1.228.
    </p>

    <h3>Sample skewness is unstable in small samples</h3>

    <p>
      Skewness depends on cubed deviations, so one or two extreme values can change it a lot, and it varies widely from sample to sample. For normal data the standard error of G₁ is
    </p>

\[
\operatorname{SE}(G_1)=\sqrt{\frac{6n(n-1)}{(n-2)(n+1)(n+3)}}
\]

    <p>
      which is 0.687 for n = 10, 0.512 for n = 20 and 0.337 for n = 50. A coefficient of 0.8 from 10 observations is therefore weak evidence of skewness. As a rough guide, a value of G₁ more than about twice its standard error is unusual for normal data (about 5% of samples). It does not prove skewness, because this standard error assumes a normal population. For a symmetric population with heavy tails (t with 5 degrees of freedom), it happened in 31% of simulated samples with n = 50 and in 47% with n = 200. For the example data above, G₁ = 1.705 is 2.5 times its standard error of 0.687.
    </p>

    <p>
      For skewed populations all three coefficients also tend to <em>underestimate</em> the size of the skewness in small samples. G₁ is the least biased of the three, but it is not unbiased. The explorer below shows both effects.
    </p>

    <div class="concept-box" id="esa-sk-lab" aria-labelledby="esa-sk-title" style="min-width:0;overflow-wrap:anywhere">
      <h3 id="esa-sk-title">Interactive Explorer: Three Skewness Coefficients</h3>
      <p>Enter your own data to see g₁, G₁ and b₁ side by side, with the normal-theory standard error of G₁ and Pearson's median coefficient 3(x̄ − median)/s, which compares the mean with the median.</p>
      <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
        <label style="flex:1 1 240px">Data (3–500 values)
          <textarea id="esa-sk-data" rows="2" dir="ltr" style="width:100%" aria-describedby="esa-sk-help">2, 3, 3, 4, 4, 5, 6, 7, 9, 15</textarea></label>
        <button type="button" class="btn" id="esa-sk-run">Calculate</button>
        <button type="button" class="btn btn-outline" id="esa-sk-reset">Reset</button>
      </div>
      <p id="esa-sk-help"><small>Separate values with commas, spaces or semicolons and use a period as the decimal separator. Values must be finite, with absolute value at most one billion, and not all equal.</small></p>
      <p id="esa-sk-status" role="status" aria-live="polite"></p>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Skewness coefficients for your data">
        <table style="width:100%">
          <caption>Summary and skewness coefficients for your data</caption>
          <thead><tr><th scope="col">Quantity</th><th scope="col">Value</th></tr></thead>
          <tbody id="esa-sk-table" dir="ltr"></tbody>
        </table>
      </div>
      <p id="esa-sk-dir"></p>
      <h4>How much does sample skewness vary?</h4>
      <p>The second part draws 2,000 samples of size n from a population with known skewness: a normal distribution (skewness 0), a lognormal distribution with log-scale standard deviation 0.5 (skewness 1.750) or an exponential distribution (skewness 2). For each coefficient it reports the average over the samples, the standard deviation, the middle 95% of the values, and how often the sample gets the direction wrong.</p>
      <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
        <label style="flex:1 1 100px">Sample size n
          <input id="esa-sk-n" type="number" min="5" max="200" step="1" value="20" dir="ltr" style="width:100%;max-width:120px"></label>
        <label style="flex:1 1 160px">Population
          <select id="esa-sk-dist" style="width:100%;max-width:220px"><option value="normal">Normal (skewness 0)</option><option value="lognormal">Lognormal (skewness 1.750)</option><option value="exponential" selected>Exponential (skewness 2)</option></select></label>
        <label style="flex:1 1 100px">Seed
          <input id="esa-sk-seed" type="number" min="1" max="999999" step="1" value="116" dir="ltr" style="width:100%;max-width:120px"></label>
        <button type="button" class="btn" id="esa-sk-simrun">Simulate</button>
      </div>
      <p id="esa-sk-simstatus" role="status" aria-live="polite"></p>
      <p id="esa-sk-truth"></p>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Sampling variability of the skewness coefficients">
        <table style="min-width:min(360px, 100%);width:100%">
          <caption>2,000 simulated samples: average, standard deviation, middle 95% and direction errors</caption>
          <thead><tr><th scope="col">Coefficient</th><th scope="col">Average</th><th scope="col">SD</th><th scope="col">Middle 95%</th><th scope="col" id="esa-sk-wronghead">Share of samples with the wrong sign (≤ 0)</th></tr></thead>
          <tbody id="esa-sk-simtable" dir="ltr"></tbody>
        </table>
      </div>
      <p>With the default settings (exponential population, skewness 2, n = 20, seed 116), the averages are 1.297 for g₁, 1.405 for G₁ and 1.201 for b₁. All three fall well short of 2, and G₁ comes closest. The standard deviation of G₁ is 0.700, and the middle 95% of its values runs from 0.31 to 3.05. Even with strongly skewed data, a sample of 20 can give a skewness anywhere from mild to extreme. For normal data and n = 20, the standard deviation of G₁ in the simulation is 0.515, close to the formula value 0.512. These results were checked against an independent NumPy simulation with 200,000 samples (averages within 0.03), and the three coefficients were checked against SciPy and pandas.</p>
    </div>
    <script src="/js/skewness-lab.js" defer></script>

    <p>
      Skewness coefficients are summaries, not substitutes for a graph. Two distributions can have the same skewness coefficient and very different shapes, a coefficient of 0 does not guarantee symmetry, and a single extreme value can produce a large coefficient. Look at a histogram or boxplot as well.
    </p>

    <h2>How Skewness Affects Interpretation</h2>

    <p>
      Skewness influences many aspects of statistical analysis.
    </p>

    <p>
      It affects:
    </p>

    <ul class="bullets">

      <li>Choice of center</li>

      <li>Choice of spread measure</li>

      <li>Interpretation of averages</li>

      <li>Detection of outliers</li>

      <li>Model selection</li>

    </ul>

    <p>
      Understanding skewness often leads to better analytical decisions.
    </p>

    <h2>Skewness and Outliers</h2>

    <p>
      Extreme observations frequently contribute to skewness.
    </p>

    <p>
      A small number of unusually large or unusually small values can stretch one tail and create asymmetry.
    </p>

    <p>
      For this reason,
      skewness and outliers are often discussed together.
    </p>

    <h2>Symmetry Is an Approximation</h2>

    <p>
      Real-world data rarely exhibit perfect symmetry.
    </p>

    <p>
      Analysts usually evaluate whether a distribution is reasonably symmetric rather than perfectly balanced.
    </p>

    <p>
      Statistical judgment is often more important than exact perfection.
    </p>

    <h2>Why Symmetry Matters</h2>

    <p>
      Many classical methods, such as t procedures, are derived for normally distributed data, and a normal distribution is symmetric.
    </p>

    <p>
      With large samples these methods often tolerate moderate skewness, but with small samples strong skewness can make their results inaccurate. Checking symmetry helps decide whether they are appropriate.
    </p>

    <p>
      It also improves interpretation of summary statistics.
    </p>

    <h2>The Connection to Center</h2>

    <p>
      One of the most important consequences of skewness involves measures of center.
    </p>

    <p>
      In symmetric distributions,
      the mean and median are often similar.
    </p>

    <p>
      In skewed distributions,
      they can differ substantially.
    </p>

    <p>
      This difference affects which measure provides the most representative summary.
    </p>

    <h2>Looking Ahead</h2>

    <p>
      Understanding whether a distribution is symmetric or skewed is only the first step.
    </p>

    <p>
      The next lesson explores how skewness influences the choice between the mean and the median when describing the center of a distribution.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Symmetry means a distribution is approximately balanced around its center</li>

        <li>Skewness describes asymmetry in a distribution</li>

        <li>Right-skewed distributions have longer right tails</li>

        <li>Left-skewed distributions have longer left tails</li>

        <li>The direction of skewness is determined by the longer tail</li>

        <li>Skewness affects interpretation and statistical decision-making</li>

        <li>Understanding skewness helps determine appropriate summary measures</li>

        <li>Skewness coefficients (g₁, G₁, b₁) differ by software; say which one you report</li>

        <li>Sample skewness is very unstable in small samples</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/descriptive/shape/why-shape-matters/">
         ← Previous: Why Shape Matters
      </a>

      <a class="btn"
         href="/descriptive/shape/skewness-and-center-choice/">
         Next: Skewness and Center Choice →
      </a>

    </div>

  </div>

</section>