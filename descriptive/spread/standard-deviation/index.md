---
layout: default
title: Standard Deviation
seo_title: "Standard Deviation: Formula and Meaning"
description: Learn what standard deviation is, how it relates to variance, and why it is the most widely used measure of variability in statistics.
permalink: /descriptive/spread/standard-deviation/
sidebar: false
learning_resource: true
translation_pair: standard-deviation
math: true
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_descriptive_spread_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/descriptive/spread/standard-deviation/",
      label: "Standard Deviation",
      ts: Date.now()
    }));
  } catch (_) {
    // Progress storage is optional; the lesson remains readable when blocked.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Descriptive Statistics</span>
      <span class="badge">Block 5</span>
      <span class="badge">Spread</span>
      <span class="badge">Standard Deviation</span>
    </div>

    <h1>Standard Deviation</h1>
{% include lab-noscript.html %}
    <p><a href="/ar/descriptive/spread/standard-deviation/" lang="ar" dir="rtl">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">
      Variance is one of the most important measures of variability,
      but it has a practical drawback:
      its units are squared.
    </p>

    <p class="lead">
      Standard deviation solves this problem by expressing variability in the same units as the original data,
      making it the most widely reported measure of spread in statistics.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/descriptive/spread/variance/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/descriptive/spread/coefficient-of-variation/">
         Next: Coefficient of Variation →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section class="section">

  <div class="content-narrow">

    <h2>What Is Standard Deviation?</h2>

    <p>
      The <strong>standard deviation</strong>
      summarizes how far observations lie from the mean.
    </p>

    <p>
      It is the square root of the variance, in the units of the data.
    </p>

    <div class="concept-box">

      <strong>Key idea:</strong>

      <p>
        Standard deviation is a root-mean-square distance from the mean. Large deviations get extra weight, so it is not the average distance.
      </p>

    </div>

    <h2>Why Was Standard Deviation Created?</h2>

    <p>
      Variance measures average squared deviations from the mean.
    </p>

    <p>
      While mathematically useful,
      squared units are difficult to interpret.
    </p>

    <p>
      Standard deviation fixes this problem by taking the square root of the variance.
    </p>

    <h2>The Formula</h2>

    <p>
      For a sample:
    </p>

    \[
s=\sqrt{\frac{\sum_{i=1}^{n}(x_i-\bar{x})^2}{n-1}},\qquad n\ge 2
\]

    <p>
      For a population:
    </p>

    \[
\sigma=\sqrt{\frac{\sum_{i=1}^{N}(x_i-\mu)^2}{N}},\qquad N\ge 1
\]

    <p>
      Here, <strong>s</strong> uses the sample mean and the sample variance
      denominator n − 1 (so n must be at least 2), whereas
      <strong>σ</strong> uses the population mean and denominator N.
      Standard deviation is the nonnegative square root of variance.
    </p>

    
    <!-- Interactive SD laboratory: shared numerics with Arabic -->
    <section class="concept-box" id="esa-sd-lab" aria-labelledby="esa-sd-title" style="min-width:0;overflow-wrap:anywhere">
      <h2 id="esa-sd-title">Interactive Standard Deviation Laboratory</h2>
      <p>Edit the observations and calculate their mean, deviations, squared deviations, variance,
      and standard deviation. Compare describing a <strong>complete population</strong> with using
      <strong>n − 1</strong> for the sample variance when estimating population variance from independent,
      identically distributed observations. The sample standard deviation is the square root of this
      variance; it is not itself an unbiased estimator of the population standard deviation.</p>
      <label for="esa-sd-values">Observations (2–20 numbers, comma or space separated; one value is allowed to demonstrate the edge case)</label>
      <textarea id="esa-sd-values" rows="2" dir="ltr" style="display:block;width:100%;max-width:100%;box-sizing:border-box">2, 4, 4, 4, 5, 5, 7, 9</textarea>
      <div style="display:flex;flex-wrap:wrap;gap:.5rem;margin:1rem 0">
        <button id="esa-sd-run" type="button" class="btn">Calculate</button>
        <button id="esa-sd-outlier" type="button" class="btn btn-outline">Add an extreme observation</button>
        <button id="esa-sd-identical" type="button" class="btn btn-outline">Identical values</button>
        <button id="esa-sd-single" type="button" class="btn btn-outline">One observation</button>
        <button id="esa-sd-reset" type="button" class="btn btn-outline">Reset</button>
      </div>
      <p id="esa-sd-status" role="status" aria-live="polite"></p>
      <dl style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,155px),1fr));gap:.8rem">
        <div><dt>Observations (n)</dt><dd id="esa-sd-count">—</dd></div>
        <div><dt>Mean</dt><dd id="esa-sd-mean">—</dd></div>
        <div><dt>Sum of squared deviations</dt><dd id="esa-sd-ss">—</dd></div>
        <div><dt>Population variance (divide by n)</dt><dd id="esa-sd-pop-var">—</dd></div>
        <div><dt>Population SD (σ)</dt><dd id="esa-sd-pop-sd">—</dd></div>
        <div><dt>Sample variance (divide by n − 1)</dt><dd id="esa-sd-samp-var">—</dd></div>
        <div><dt>Sample SD (s)</dt><dd id="esa-sd-samp-sd">—</dd></div>
      </dl>
      <div role="region" tabindex="0" aria-label="Scrollable deviations table" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
        <table style="width:100%;min-width:480px"><caption>Individual contributions to the sum of squared deviations</caption>
          <thead><tr><th scope="col">i</th><th scope="col">Observation</th><th scope="col">Deviation from mean</th><th scope="col">Squared deviation</th></tr></thead>
          <tbody id="esa-sd-table"></tbody>
        </table>
      </div>
      <p><strong>Units:</strong> If the data are measured in centimeters, both SDs are in centimeters
      but both variances are in square centimeters. Both SDs are zero for identical data.
      With one observation, population SD is zero but sample variance and sample SD are undefined.</p>
      <p id="esa-sd-note"></p>
    </section>
    <script src="/js/standard-deviation-lab.js" defer></script>

    <h2>Connecting Variance and Standard Deviation</h2>

    <div class="table-wrap">

      <table>
<caption>Symbols for variance and standard deviation</caption>

        <thead>
          <tr>
            <th scope="col">Measure</th>
            <th scope="col">Symbol</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>Sample Variance</td>
            <td>s²</td>
          </tr>

          <tr>
            <td>Sample Standard Deviation</td>
            <td>s</td>
          </tr>

          <tr>
            <td>Population Variance</td>
            <td>σ²</td>
          </tr>

          <tr>
            <td>Population Standard Deviation</td>
            <td>σ</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>A Simple Example</h2>

    <p>
      Suppose a dataset has:
    </p>

    <div class="example-box">

      <p>
        Variance = 25
      </p>

    </div>

    <p>
      Then:
    </p>

    \[
\text{Standard deviation}=\sqrt{\text{variance}}=\sqrt{25}=5
\]

    <p>
      The standard deviation equals 5.
    </p>

    <p>
      Notice how the result is now expressed in the original measurement units.
    </p>

    <h2>What Does Standard Deviation Tell Us?</h2>

    <p>
      Standard deviation describes how widely observations are spread around the mean.
    </p>

    <p>
      It is not the average distance from the mean.
      For 2, 4, 4, 4, 5, 5, 7, 9 the mean is 5 and the average distance from it is 1.5, but the population standard deviation is 2.
      For the same data, the population standard deviation is never smaller than the average distance.
    </p>

    <p>
      Small standard deviations indicate observations are clustered closely around the mean.
    </p>

    <p>
      Large standard deviations indicate observations are more widely dispersed.
    </p>

    <h2>Low Standard Deviation</h2>

    <p>
      Consider:
    </p>

    <div class="example-box">

      <p>
        98, 99, 100, 101, 102
      </p>

    </div>

    <p>
      These values are tightly concentrated around the center.
    </p>

    <p>
      Their standard deviation is small.
    </p>

    <p>
      The observations are highly consistent.
    </p>

    <h2>High Standard Deviation</h2>

    <p>
      Consider:
    </p>

    <div class="example-box">

      <p>
        20, 40, 60, 80, 100
      </p>

    </div>

    <p>
      These values are spread much farther apart.
    </p>

    <p>
      Their standard deviation is larger.
    </p>

    <p>
      The observations are less consistent.
    </p>

    <h2>Standard Deviation Equals Zero</h2>

    <p>
      If every observation is identical,
      there is no variability.
    </p>

    <div class="example-box">

      <p>
        10, 10, 10, 10, 10
      </p>

    </div>

    <p>
      Every observation equals the mean.
    </p>

    <p>
      Therefore:
    </p>

    \[
s=\sqrt{\frac{\sum_{i=1}^{5}(10-10)^2}{5-1}}=0
\]

    <p>
      Standard deviation equals zero.
    </p>

    <h2>Interpreting the Units</h2>

    <p>
      One major advantage of standard deviation is that it uses the same units as the original variable.
    </p>

    <p>
      For example:
    </p>

    <ul class="bullets">

      <li>Height measured in centimeters produces standard deviation in centimeters</li>

      <li>Weight measured in kilograms produces standard deviation in kilograms</li>

      <li>Income measured in dollars produces standard deviation in dollars</li>

    </ul>

    <p>
      This makes interpretation much easier than variance.
    </p>

    <h2>Standard Deviation and the Mean</h2>

    <p>
      Standard deviation is calculated relative to the mean.
    </p>

    <p>
      Because of this,
      it is most informative when used together with the mean.
    </p>

    <p>
      The pair:
    </p>

    <div class="example-box">

      <p>
        Mean ± Standard Deviation
      </p>

    </div>

    <p>
      is one of the most common summaries in statistics.
    </p>

    <p>
      The sign ± is ambiguous, because it is also used for the standard error and for the margin of error.
      Write "mean 72.4 (SD 8.1)" and the reader cannot confuse them.
    </p>

    <h2>Mean and Standard Deviation as a Pair</h2>

    <p>
      For roughly symmetric numerical distributions,
      statisticians often report:
    </p>

    <div class="example-box">

      <p>
        Mean = 72.4<br>
        Standard Deviation = 8.1
      </p>

    </div>

    <p>
      Together,
      these values describe both center and spread.
    </p>

    <h2>The Effect of Outliers</h2>

    <p>
      Standard deviation is based on variance.
    </p>

    <p>
      Since variance squares deviations,
      large deviations receive extra weight.
    </p>

    <p>
      Consequently,
      standard deviation is sensitive to outliers.
    </p>

    <div class="example-box">

      <strong>Important:</strong>

      <p>
        Standard deviation is not resistant to outliers.
      </p>

    </div>

    <h2>Standard Deviation and Distribution Shape</h2>

    <p>
      Standard deviation describes spread,
      but it does not describe skewness,
      modality,
      or other aspects of shape.
    </p>

    <p>
      Graphs and additional statistics are often needed to obtain a complete picture of a distribution.
    </p>

    <h2>The Empirical Rule</h2>

    <p>
      For a <strong>normal distribution</strong>, which is symmetric and bell-shaped,
      the <strong>68–95–99.7 rule</strong> describes the approximate proportion of
      individual observations within one, two, or three population standard
      deviations of the population mean.
    </p>

    <div class="table-wrap">
      <table>
<caption>Share of normal data around the mean</caption>
        <thead>
          <tr><th scope="col">Interval around the population mean</th><th scope="col">Approximate percentage</th></tr>
        </thead>
        <tbody>
          <tr><td>Mean ± 1 standard deviation</td><td>68% (about 68.27%)</td></tr>
          <tr><td>Mean ± 2 standard deviations</td><td>95% (about 95.45%)</td></tr>
          <tr><td>Mean ± 3 standard deviations</td><td>99.7% (about 99.73%)</td></tr>
        </tbody>
      </table>
    </div>

    <div class="example-box">
      <p><strong>Numerical example (hypothetical):</strong>
        Suppose individual measurements follow a normal distribution with
        population mean 100 and population standard deviation 15.
      </p>
      <ul class="bullets">
        <li>About 68% fall between <strong>85 and 115</strong> (100 ± 15).</li>
        <li>About 95% fall between <strong>70 and 130</strong> (100 ± 30).</li>
        <li>About 99.7% fall between <strong>55 and 145</strong> (100 ± 45).</li>
      </ul>
    </div>

    <p>
      These percentages are exact only to the stated approximations for a
      normal distribution. They can be useful approximations when the data
      distribution is close to normal, but they are <strong>not guaranteed</strong>
      for skewed, heavy-tailed, or other nonnormal distributions.
      They describe the spread of <strong>individual values</strong>, not a
      confidence interval for an unknown population mean.
    </p>

    <p>
      For more detail about this assumption, continue to the
      <a href="/probability/distributions/normal-distribution/">Normal Distribution lesson</a>.
    </p>

    <h2>Applications of Standard Deviation</h2>

    <p>
      Standard deviation is used extensively in:
    </p>

    <ul class="bullets">

      <li>Research studies</li>

      <li>Business analytics</li>

      <li>Economics</li>

      <li>Finance</li>

      <li>Engineering</li>

      <li>Machine learning</li>

      <li>Quality control</li>

    </ul>

    <p>
      It is one of the most frequently reported statistics in scientific publications.
    </p>

    <h2>Why Standard Deviation Matters</h2>

    <p>
      Standard deviation provides a balance between mathematical rigor and practical interpretation.
    </p>

    <p>
      It uses information from every observation,
      yet remains understandable because it shares the same units as the original data.
    </p>

    <p>
      For this reason,
      it has become the standard measure of spread in many fields.
    </p>

    <h2>Looking Ahead</h2>

    <p>
      Standard deviation measures absolute variability.
    </p>

    <p>
      However,
      comparing variability across variables with different units or different scales can be difficult.
    </p>

    <p>
      The next lesson introduces the
      <strong>Coefficient of Variation (CV)</strong>,
      which measures variability relative to the size of the mean.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Standard deviation is the square root of variance</li>

        <li>It is a root-mean-square distance from the mean, not the average distance</li>

        <li>Standard deviation uses the same units as the original data</li>

        <li>Small standard deviations indicate less variability</li>

        <li>Large standard deviations indicate greater variability</li>

        <li>Standard deviation is sensitive to outliers</li>

        <li>Standard deviation is one of the most widely used measures of spread</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/descriptive/spread/variance/">
         ← Previous: Variance
      </a>

      <a class="btn"
         href="/descriptive/spread/coefficient-of-variation/">
         Next: Coefficient of Variation →
      </a>

    </div>

  </div>

</section>