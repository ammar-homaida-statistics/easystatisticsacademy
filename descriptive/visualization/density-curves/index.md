---
layout: default
title: Density Curves
seo_title: "Density Curves in Descriptive Statistics"
description: Learn what density curves are, how they represent distributions, and how they help statisticians think beyond individual observations.
permalink: /descriptive/visualization/density-curves/
sidebar: false
learning_resource: true
translation_pair: vis-density-curves
---

<script>
(function () {

  const KEY =
    "esa_continue_descriptive_visualization_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/descriptive/visualization/density-curves/",
    label: "Density Curves",
    ts: Date.now()
    }));
  } catch (_) {
    // Browser storage may be blocked or full; reading must still work.
  }

})();
</script>

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Descriptive Statistics</span>
      <span class="badge">Block 3</span>
      <span class="badge">Visualization</span>
      <span class="badge">Distributions</span>
    </div>

    <h1>Density Curves</h1>
{% include lab-noscript.html %}
    <p><a href="/ar/descriptive/visualization/density-curves/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">
      Histograms show how data are distributed using bars.
    </p>

    <p class="lead">
      Density curves take the next step by representing distributions
      as smooth continuous shapes.
      They help statisticians focus on the overall structure of a distribution
      rather than individual observations.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/descriptive/visualization/histograms/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/descriptive/visualization/boxplots/">
         Next: Boxplots →
      </a>

    </div>

  </div>

</section>

<section class="section">

  <div class="content-narrow">

    <h2>Why Move Beyond Histograms?</h2>

    <p>
      Histograms are excellent tools for exploring numerical data,
      but they depend on choices such as:
    </p>

    <ul class="bullets">

      <li>Bin width</li>

      <li>Number of bins</li>

      <li>Bin boundaries</li>

    </ul>

    <p>
      Different choices can make the same dataset appear somewhat different.
    </p>

    <p>
      Density curves provide a smoother representation
      of the underlying distribution.
    </p>

    <div class="concept-box">

      <strong>Key idea:</strong>

      <p>
        Density curves describe the overall shape of a distribution
        using a smooth continuous curve.
      </p>

    </div>

    <h2>What Is a Density Curve?</h2>

    <p>
      A <strong>density curve</strong>
      is a smooth curve that represents how observations
      are distributed across values.
    </p>

    <p>
      Areas under the curve represent proportions of observations.
    </p>

    <p>
      The probability of an interval is found from the area under the curve
      over that interval, not from the height at a single point.
    </p>

    <p>
      Unlike histograms,
      density curves do not display frequencies directly.
    </p>

    <p>
      Instead,
      they emphasize the distribution's shape.
    </p>

    <h2>A Conceptual Example</h2>

    <p>
      Imagine measuring the heights of thousands of adults.
    </p>

    <p>
      A histogram might show many bars.
    </p>

    <p>
      A density curve would smooth those bars into a single continuous shape,
      revealing the overall pattern more clearly.
    </p>

    <div class="example-box">

      <p>
        Think of a density curve as a smoothed histogram.
      </p>

    </div>

    <img src="{{ 'descriptive/images/histogram-vs-density-curve.png' | relative_url }}" width="900" height="500"
     alt="Histogram compared with density curve"
     style="margin-top:15px; max-width:100%; height:auto;">

    <p>
      The histogram shows grouped observed data,
      while the density curve shows the overall distribution pattern.
    </p>

    <div class="concept-box">

      <strong>Important insight:</strong>

      <p>
        A density curve is not a picture of individual observations.
        It is a model of how observations are distributed across values.
      </p>

    </div>

    <h2>Two Kinds of Density Curve</h2>

    <p>
      The same name is used for two different things:
    </p>

    <ul class="bullets">

      <li>A <strong>model</strong>, such as the normal curve. It is a formula for a population and does not change from sample to sample.</li>

      <li>A <strong>density estimate</strong>, computed from the data. It changes with the sample and with a smoothing setting.</li>

    </ul>

    <p>
      Areas under a model are exact probabilities if the model is right. Areas under an estimate only approximate them.
    </p>

    <h2>The Bandwidth Plays the Role of the Bin Width</h2>

    <p>
      The usual estimate places a small bell curve, called a kernel, on every observation and averages them.
      The <strong>bandwidth</strong> h is the standard deviation of each small bell:
    </p>

    \[
    \hat f(x) = \frac{1}{nh}\sum_{i=1}^{n} K\!\left(\frac{x-x_i}{h}\right)
    \]

    <p>
      Here K is the standard normal curve. A small h follows every accident of the sample and shows false peaks.
      A large h blurs real features. A density estimate has no bins, but it is not free of choices.
    </p>

    <p>
      Software picks h by a rule of thumb. R's <code>density()</code> uses 0.9 × min(SD, IQR/1.34) × n<sup>−1/5</sup> by default
      (Silverman's rule). SciPy's <code>gaussian_kde</code> uses SD × n<sup>−1/5</sup>, which is always larger, so
      the two programs draw different curves for the same data.
    </p>

    <p>
      The table shows samples of 200 values from a population with two equal groups centered at 55 and 80, each with SD 6.
      The multiplier is applied to Silverman's rule. The <strong>misplaced area</strong> is half the total area between
      the estimate and the true curve, so 0% is perfect.
    </p>

    <div class="table-wrap" tabindex="0" role="region" aria-label="Average number of peaks and misplaced area for five bandwidth multipliers">
      <table style="display:table;min-width:0;white-space:normal">
        <caption>Averages over 4,000 simulated samples</caption>
        <thead><tr><th scope="col">Multiplier</th><th scope="col">Peaks</th><th scope="col">Misplaced area</th></tr></thead>
        <tbody>
          <tr><th scope="row">0.2</th><td>11.6</td><td>11%</td></tr>
          <tr><th scope="row">0.5</th><td>2.5</td><td>7%</td></tr>
          <tr><th scope="row">1</th><td>2.0</td><td>10%</td></tr>
          <tr><th scope="row">2</th><td>1.9</td><td>23%</td></tr>
          <tr><th scope="row">4</th><td>1.0</td><td>34%</td></tr>
        </tbody>
      </table>
    </div>

    <p>
      The population has two peaks. At 0.2 the curve shows almost 12, and at 4 the two groups disappear.
      Here half the rule of thumb has the smallest error, because the rule is tuned to a single normal curve and smooths two groups too much.
      Try several bandwidths before you trust or dismiss a peak.
    </p>

    <div class="concept-box" id="esa-kde-lab" aria-labelledby="esa-kde-title" style="min-width:0;overflow-wrap:anywhere">
      <h3 id="esa-kde-title">Interactive Explorer: Choose the Bandwidth</h3>
      <p>The explorer draws a sample from a known population, so you can compare the estimate with the truth.</p>
      <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
        <label style="flex:1 1 200px">Population
          <select id="esa-kde-shape" style="width:100%;max-width:240px">
            <option value="normal">Normal scores</option>
            <option value="groups" selected>Two groups</option>
            <option value="waiting">Waiting times</option>
          </select></label>
        <label style="flex:1 1 130px">Bandwidth multiplier
          <input id="esa-kde-mult" type="number" min="0.1" max="5" step="0.1" value="1" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 130px">Sample size n
          <input id="esa-kde-n" type="number" min="20" max="1000" step="1" value="200" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 130px">Seed
          <input id="esa-kde-seed" type="number" min="1" max="999999" step="1" value="125" style="width:100%;max-width:130px"></label>
        <button type="button" class="btn" id="esa-kde-new">New seed</button>
        <button type="button" class="btn btn-outline" id="esa-kde-reset">Reset</button>
      </div>
      <p id="esa-kde-status" role="status" aria-live="polite"></p>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Results of the density estimate">
        <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
          <caption>Results for this sample</caption>
          <thead><tr><th scope="col">Result</th><th scope="col">Value</th></tr></thead>
          <tbody id="esa-kde-table"></tbody>
        </table>
      </div>
      <figure style="margin:0;max-width:420px">
        <svg id="esa-kde-chart" viewBox="0 0 360 230" role="img" aria-label="Density estimate and true density" style="width:100%;height:auto"></svg>
        <figcaption>Solid blue curve: estimate. Dashed orange curve: true density. The small ticks are the observations.</figcaption>
      </figure>
      <p><strong>Try this:</strong></p>
      <ul class="bullets">
        <li>Set the multiplier to 0.2, then to 4. The first invents peaks, the second hides a group. The total area stays 1.</li>
        <li>Choose the waiting times. They cannot be negative, yet the estimate puts part of its area below zero. A larger bandwidth makes this worse.</li>
        <li>Choose the normal scores and compare n = 20 with n = 1000 for several seeds. The misplaced area is usually much smaller in the large samples.</li>
      </ul>
    </div>
    <script src="/js/density-bandwidth-lab.js" defer></script>

    <h2>The Area Under a Density Curve</h2>

    <p>
      One of the most important properties of a density curve
      is that the total area underneath it equals 1.
    </p>

    <div class="formula-box">
      Total Area Under the Density Curve = 1
    </div>

    <img src="{{ 'descriptive/images/area-under-density-curve.png' | relative_url }}" width="900" height="500"
         alt="Area under a density curve"
         style="margin-top:15px; max-width:100%; height:auto;">

    <p>
      This represents 100% of the distribution. The height is not a proportion and can even be larger than 1,
      for example when all values lie in an interval shorter than 1.
    </p>

    <h2>Area Represents Proportion</h2>

    <p>
      In a density curve,
      probabilities and proportions correspond to areas.
    </p>

    <p>
      Example:
    </p>

    <ul class="bullets">

      <li>Area = 0.25 means 25% of observations</li>

      <li>Area = 0.50 means 50% of observations</li>

      <li>Area = 0.75 means 75% of observations</li>

    </ul>

    <p>
      This idea becomes extremely important in probability and inference.
    </p>

    <h2>Density Does Not Mean Frequency</h2>

    <p>
      Beginners often interpret curve height as frequency.
    </p>

    <p>
      This is not entirely correct.
    </p>

    <p>
      The important quantity is area,
      not height alone.
    </p>

    <p>
      Taller sections indicate greater concentration of observations,
      but proportions are determined by area.
    </p>

    <h2>Common Shapes of Density Curves</h2>

    <p>
      Density curves can take many forms.
    </p>

    <div class="grid grid-2">

      <div class="card">

        <h3>Symmetric</h3>

        <p>
          Left and right sides mirror one another.
        </p>

      </div>

      <div class="card">

        <h3>Right-Skewed</h3>

        <p>
          Long tail extends toward larger values.
        </p>

      </div>

      <div class="card">

        <h3>Left-Skewed</h3>

        <p>
          Long tail extends toward smaller values.
        </p>

      </div>

      <div class="card">

        <h3>Multimodal</h3>

        <p>
          Multiple peaks appear.
        </p>

      </div>

    </div>

    <img src="{{ 'descriptive/images/common-density-shapes.png' | relative_url }}" width="1200" height="500"
     alt="Common density curve shapes"
     style="margin-top:15px; max-width:100%; height:auto;">

    <h2>Symmetric Density Curves</h2>

    <p>
      A symmetric density curve has similar shapes on both sides of its center.
    </p>

    <p>
      Many natural phenomena approximately follow symmetric distributions.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">

      <li>Some measurement errors</li>

      <li>Certain biological characteristics</li>

      <li>Standardized test scores</li>

    </ul>

    <h2>Skewed Density Curves</h2>

    <p>
      Many real-world datasets are not symmetric.
    </p>

    <p>
      Income is a classic example.
    </p>

    <p>
      Most people earn moderate incomes,
      while a small number earn extremely large incomes.
    </p>

    <p>
      This produces a long right tail.
    </p>

    <h2>Multiple Peaks</h2>

    <p>
      Some density curves show multiple peaks.
    </p>

    <p>
      This may indicate:
    </p>

    <ul class="bullets">

      <li>Several groups in the data</li>

      <li>Different populations combined together</li>

      <li>Important underlying structure</li>

    </ul>

    <p>
      Multiple peaks often deserve further investigation.
    </p>

    <h2>Density Curves and Histograms</h2>

    <p>
      Histograms and density curves are closely related.
    </p>

    <div class="table-wrap">

      <table>
<caption>Histograms and density curves compared</caption>

        <thead>

          <tr>
            <th scope="col">Histogram</th>
            <th scope="col">Density Curve</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Uses bars</td>
            <td>Uses a smooth curve</td>
          </tr>

          <tr>
            <td>Depends on bins</td>
            <td>Depends on the bandwidth</td>
          </tr>

          <tr>
            <td>Shows frequencies or density</td>
            <td>Shows density</td>
          </tr>

          <tr>
            <td>Observed counts</td>
            <td>Underlying shape</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      Both tools help us understand distributions,
      but from slightly different perspectives.
    </p>

    <p>
      Because density curves smooth the data,
      they may hide small gaps, spikes, or unusual observations
      that are visible in a histogram.
    </p>

    <h2>Density Curves and Probability</h2>

    <p>
      Density curves provide a bridge between
      descriptive statistics and probability theory.
    </p>

    <p>
      Later courses will use density curves to calculate:
    </p>

    <ul class="bullets">

      <li>Probabilities</li>

      <li>Percentiles</li>

      <li>Confidence intervals</li>

      <li>Statistical significance</li>

    </ul>

    <p>
      Understanding the basic concept now
      makes those topics much easier later.
    </p>

    <h2>The Normal Curve</h2>

    <p>
      The most famous density curve in statistics
      is the normal curve.
    </p>

    <p>
      It is:
    </p>

    <ul class="bullets">

      <li>Symmetric</li>

      <li>Bell-shaped</li>

      <li>Centered around a mean</li>

    </ul>

    <img src="{{ 'descriptive/images/normal-density-curve.png' | relative_url }}" width="900" height="500"
         alt="Histogram with normal curve"
         style="margin-top:15px; max-width:100%; height:auto;">

    <p>
      Entire fields of statistics rely on properties of this distribution.
    </p>

    <p>
      You will study it in detail later.
    </p>

    <h2>Why Density Curves Matter</h2>

    <p>
      Density curves encourage statistical thinking.
    </p>

    <p>
      Rather than focusing on individual observations,
      they emphasize:
    </p>

    <ul class="bullets">

      <li>Patterns</li>

      <li>Shapes</li>

      <li>Concentrations</li>

      <li>Variability</li>

      <li>Probabilistic behavior</li>

    </ul>

    <p>
      This perspective is central to modern statistics.
    </p>

    <div class="concept-box">

      <strong>Key insight:</strong>

      <p>
        Density curves help connect visual descriptions of data
        to probability, where areas represent proportions and probabilities.
      </p>

    </div>

    <h2>Density Curves in Software</h2>

    <p>
      Some statistical software can overlay a smooth curve on a histogram.
      Check which curve it is. A fitted normal curve is a model: it uses only the mean and SD
      and stays bell-shaped even when the data are not. A density estimate follows the data.
    </p>

    <p>
      In SPSS, histograms can often be displayed with a normal curve overlay.
    </p>

    <div style="display:flex; gap:20px; align-items:flex-start; flex-wrap:wrap; margin-bottom: 20px;">
      <div style="flex:1; min-width:min(300px, 100%);">
        <img src="{{ 'descriptive/images/spss_histogram_normal_curve.png' | relative_url }}" width="1085" height="637"
             alt="Histogram with normal curve"
             style="width:100%; height:auto;">
        <p style="text-align:center;">
          Histogram with normal curve overlay
        </p>
      </div>
    </div>

    <h3>Python Example</h3>

    <p>
      This example creates a histogram and overlays a density curve.
    </p>

<pre><code>import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import gaussian_kde

x = np.random.normal(size=500)

plt.hist(x, density=True)

density = gaussian_kde(x)

xs = np.linspace(min(x), max(x), 200)

plt.plot(xs, density(xs))

plt.show()
</code></pre>

    <h3>R Example</h3>

    <p>
      This example creates a histogram and overlays a density curve.
    </p>

<pre><code>x <- rnorm(500)

hist(x,
     probability = TRUE)

lines(density(x),
      lwd = 2)
</code></pre>

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Density curves are smooth representations of distributions</li>

        <li>They help reveal the overall shape of data</li>

        <li>The total area under a density curve equals 1</li>

        <li>A density estimate depends on its bandwidth, as a histogram depends on its bins</li>

        <li>Areas correspond to proportions and probabilities</li>

        <li>Density curves may be symmetric, skewed, or multimodal</li>

        <li>They complement histograms rather than replace them</li>

        <li>Density curves form a bridge between descriptive statistics and probability</li>

      </ul>

    </div>

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/descriptive/visualization/histograms/">
         ← Previous: Histograms
      </a>

      <a class="btn"
         href="/descriptive/visualization/boxplots/">
         Next: Boxplots →
      </a>

    </div>

  </div>

</section>
