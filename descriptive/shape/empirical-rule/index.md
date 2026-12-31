---
layout: default
title: Empirical Rule
seo_title: "The Empirical Rule (68–95–99.7)"
description: Learn the Empirical Rule, the 68-95-99.7 rule for bell-shaped distributions, and how it helps interpret standard deviations and probabilities.
permalink: /descriptive/shape/empirical-rule/
sidebar: false
learning_resource: true
translation_pair: empirical-rule
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_descriptive_shape_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/descriptive/shape/empirical-rule/",
    label: "Empirical Rule",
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
      <span class="badge">Bell-Shaped Distributions</span>
    </div>

    <h1>Empirical Rule</h1>

    <p><a href="/ar/descriptive/shape/empirical-rule/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: القاعدة التجريبية</a></p>

    <p class="lead">
      Some distributions are approximately symmetric and bell-shaped.
    </p>

    <p class="lead">
      For these distributions,
      standard deviation becomes especially meaningful.
      The Empirical Rule provides a simple way to understand where most observations tend to fall relative to the mean.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/descriptive/shape/normal-distribution-concept/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/descriptive/shape/z-scores/">
         Next: Z-Scores →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section class="section">

  <div class="content-narrow">

    <h2>What Is the Empirical Rule?</h2>

    <p>
      The <strong>Empirical Rule</strong> is a guideline that describes how observations are distributed in many bell-shaped distributions.
    </p>

    <p>
      It explains how much of the data tends to fall within one,
      two,
      and three standard deviations of the mean.
    </p>

    <div class="concept-box">

      <strong>Key idea:</strong>

      <p>
        For many bell-shaped distributions, most observations lie close to the mean and become increasingly rare as distance from the mean increases.
      </p>

    </div>

    <h2>The 68–95–99.7 Rule</h2>

    <p>
      The Empirical Rule is often called the
      <strong>68–95–99.7 Rule</strong>.
    </p>

    <p>
      It states that approximately:
    </p>

    <ul class="bullets">

      <li>68% of observations fall within 1 standard deviation of the mean</li>

      <li>95% of observations fall within 2 standard deviations of the mean</li>

      <li>99.7% of observations fall within 3 standard deviations of the mean</li>

    </ul>

    <div class="example-box">

      <strong>Empirical Rule</strong>

      <p>
        68% → ±1 SD
      </p>

      <p>
        95% → ±2 SD
      </p>

      <p>
        99.7% → ±3 SD
      </p>

    </div>

    <h2>Why Does This Matter?</h2>

    <p>
      The rule provides an immediate sense of how unusual an observation may be.
    </p>

    <p>
      It allows us to judge whether a value is:
    </p>

    <ul class="bullets">

      <li>Typical</li>

      <li>Somewhat unusual</li>

      <li>Very unusual</li>

      <li>Extremely rare</li>

    </ul>

    <p>
      without performing complex calculations.
    </p>

    <h2>A Bell-Shaped Distribution</h2>

    <p>
      The Empirical Rule applies to distributions that are approximately:
    </p>

    <ul class="bullets">

      <li>Symmetric</li>

      <li>Unimodal</li>

      <li>Bell-shaped</li>

    </ul>

    <p>
      These distributions have a single central peak and gradually decreasing frequencies as observations move away from the center.
    </p>

    <h2>Visualizing the Rule</h2>

    <p>
      Imagine a bell-shaped distribution centered at the mean.
    </p>

    <p>
      Starting from the mean:
    </p>

    <ul class="bullets">

      <li>Most observations lie nearby</li>

      <li>Fewer observations lie farther away</li>

      <li>Very few observations lie extremely far away</li>

    </ul>

    <p>
      This pattern creates the familiar bell shape.
    </p>

    <h2>An Example Using Exam Scores</h2>

    <p>
      Suppose exam scores are approximately normally distributed and have:
    </p>

    <div class="example-box">

      <p>
        Mean = 70
      </p>

      <p>
        Standard Deviation = 10
      </p>

    </div>

    <p>
      Using the Empirical Rule:
    </p>

    <h3>Within One Standard Deviation</h3>

    <p>
      Scores between:
    </p>

    \[
[\mu-\sigma,\ \mu+\sigma]=[70-10,\ 70+10]=[60,\ 80]
\]

    <p>
      or:
    </p>

    <div class="example-box">

      <p>
        60 to 80
      </p>

    </div>

    <p>
      would be expected to contain approximately 68% of individual scores.
    </p>

    <h3>Within Two Standard Deviations</h3>

    <p>
      Scores between:
    </p>

    \[
[\mu-2\sigma,\ \mu+2\sigma]=[70-20,\ 70+20]=[50,\ 90]
\]

    <div class="example-box">

      <p>
        50 to 90
      </p>

    </div>

    <p>
      would be expected to contain approximately 95% of individual scores.
    </p>

    <h3>Within Three Standard Deviations</h3>

    <p>
      Scores between:
    </p>

    \[
[\mu-3\sigma,\ \mu+3\sigma]=[70-30,\ 70+30]=[40,\ 100]
\]

    <div class="example-box">

      <p>
        40 to 100
      </p>

    </div>

    <p>
      would be expected to contain approximately 99.7% of individual scores.
    </p>

    <p>
      These percentages describe a normal-distribution model for individual scores.
      Actual sample proportions can differ, and the 68–95–99.7 percentages
      are not guaranteed for nonnormal distributions.
    </p>

    <h2>Interpreting Unusual Values</h2>

    <p>
      Observations far from the mean are uncommon.
    </p>

    <p>
      For approximately normal data, the Empirical Rule implies:
    </p>

    <ul class="bullets">

      <li>About 32% lie beyond ±1 SD</li>

      <li>About 5% lie beyond ±2 SD</li>

      <li>About 0.3% lie beyond ±3 SD</li>

    </ul>

    <p>
      In approximately normal data, values beyond three standard deviations are therefore extremely unusual. In heavy-tailed or strongly skewed data they are more common, so a value beyond ±3 SD is a reason to look closer, not proof of an error.
    </p>

    <p>
      The sample size matters too. Each single value is unlikely to lie beyond ±3 SD, but a large sample has many chances. In normal data, at least one value beyond ±3 SD appears in 24% of samples with n = 100 and in 93% of samples with n = 1000.
    </p>

    <h2>Why Three Standard Deviations Are Important</h2>

    <p>
      Observations beyond three standard deviations often attract special attention.
    </p>

    <p>
      They may indicate:
    </p>

    <ul class="bullets">

      <li>Rare events</li>

      <li>Potential outliers</li>

      <li>Measurement errors</li>

      <li>Exceptional performance</li>

    </ul>

    <p>
      Analysts frequently investigate such observations more carefully.
    </p>

    <h2>The Empirical Rule and Shape</h2>

    <p>
      The three percentages come from the <strong>normal distribution</strong> specifically, not from symmetry alone. For an exactly normal distribution they are 68.27%, 95.45% and 99.73%. (The value that captures exactly 95% is 1.96 standard deviations.)
    </p>

    <p>
      Symmetry splits each percentage evenly between the two sides of the mean, but other symmetric shapes give different percentages:
    </p>

    <div class="table-wrap">
      <table>
        <caption>Percentage within k standard deviations of the mean</caption>
        <thead>
          <tr><th scope="col">Distribution</th><th scope="col">±1 SD</th><th scope="col">±2 SD</th><th scope="col">±3 SD</th></tr>
        </thead>
        <tbody>
          <tr><td>Normal</td><td>68.3%</td><td>95.4%</td><td>99.7%</td></tr>
          <tr><td>Uniform (flat, no tails)</td><td>57.7%</td><td>100%</td><td>100%</td></tr>
          <tr><td>t with 3 degrees of freedom (bell-shaped, heavy tails)</td><td>81.8%</td><td>95.9%</td><td>98.6%</td></tr>
        </tbody>
      </table>
    </div>

    <p>
      Both the uniform and the t distribution are symmetric, and the t distribution is also single-peaked and bell-shaped. Yet with heavy tails it puts 1.4% of its values beyond ±3 SD, about five times the normal 0.27%. Looking bell-shaped is not enough: the rule describes data that are approximately <em>normal</em>.
    </p>

    <h2>When the Rule Does Not Apply</h2>

    <p>
      The Empirical Rule is not universal.
    </p>

    <p>
      It may perform poorly when distributions are:
    </p>

    <ul class="bullets">

      <li>Strongly skewed</li>

      <li>Multimodal</li>

      <li>Highly irregular</li>

      <li>Dominated by outliers</li>

    </ul>

    <p>
      Before applying the rule,
      analysts should examine the shape of the distribution.
    </p>

    <h2>A Guarantee for Any Distribution: Chebyshev's Inequality</h2>

    <p>
      When the data are clearly not normal, a weaker but universal statement still holds. For any distribution with a finite standard deviation, and for any k greater than 1, the proportion of values within k standard deviations of the mean is <strong>at least 1 − 1/k²</strong>.
    </p>

    <p>
      So at least 75% of values lie within 2 standard deviations of the mean, and at least 88.9% lie within 3, whatever the shape. The same bounds hold for the observations in any data set, using its mean and standard deviation (with divisor n or n − 1). For k = 1 the inequality says nothing.
    </p>

    <div class="table-wrap">
      <table>
        <caption>Empirical Rule (normal data) versus Chebyshev's guarantee (any data)</caption>
        <thead>
          <tr><th scope="col">Within</th><th scope="col">Normal distribution</th><th scope="col">Any distribution (at least)</th></tr>
        </thead>
        <tbody>
          <tr><td>±1 SD</td><td>about 68%</td><td>no guarantee</td></tr>
          <tr><td>±2 SD</td><td>about 95%</td><td>75%</td></tr>
          <tr><td>±3 SD</td><td>about 99.7%</td><td>88.9%</td></tr>
        </tbody>
      </table>
    </div>

    <h2>Relationship to Standard Deviation</h2>

    <p>
      The Empirical Rule gives practical meaning to standard deviation.
    </p>

    <p>
      Instead of viewing standard deviation as merely a formula,
      we can interpret it as a measure of how observations are distributed around the mean.
    </p>

    <p>
      This makes standard deviation much more intuitive.
    </p>

    <h2>Applications of the Empirical Rule</h2>

    <p>
      The rule is widely used in:
    </p>

    <ul class="bullets">

      <li>Education</li>

      <li>Quality control</li>

      <li>Psychology</li>

      <li>Healthcare</li>

      <li>Manufacturing</li>

      <li>Research studies</li>

    </ul>

    <p>
      It provides a quick approximation for understanding data distributions.
    </p>

    <h2>From Standard Deviations to Standardized Scores</h2>

    <p>
      The Empirical Rule relies on measuring distance from the mean in units of standard deviation.
    </p>

    <p>
      This idea leads naturally to one of the most important concepts in statistics:
      standardized scores.
    </p>

    <p>
      Standardized scores allow us to determine exactly how far an observation lies from the mean.
    </p>

    <h2>Why the Empirical Rule Matters</h2>

    <p>
      The Empirical Rule connects:
    </p>

    <ul class="bullets">

      <li>Shape</li>

      <li>Center</li>

      <li>Spread</li>

    </ul>

    <p>
      into a single framework.
    </p>

    <p>
      It transforms standard deviation from a mathematical quantity into a practical tool for interpreting observations.
    </p>

    <h2>Looking Ahead</h2>

    <p>
      The Empirical Rule tells us how many observations tend to fall within certain distances of the mean.
    </p>

    <p>
      The next lesson introduces
      <strong>Z-scores</strong>,
      which provide a precise way to measure an individual observation's distance from the mean in standard deviation units.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>The Empirical Rule applies to data that are approximately normal</li>

        <li>Approximately 68% of observations fall within 1 standard deviation of the mean</li>

        <li>Approximately 95% fall within 2 standard deviations</li>

        <li>Approximately 99.7% fall within 3 standard deviations</li>

        <li>In approximately normal data, values beyond 3 standard deviations are extremely unusual</li>

        <li>The rule helps interpret standard deviation and identify unusual observations</li>

        <li>The Empirical Rule forms a bridge to standardized scores and probability</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/descriptive/shape/normal-distribution-concept/">
         ← Previous: The Normal Distribution
      </a>

      <a class="btn"
         href="/descriptive/shape/z-scores/">
         Next: Z-Scores →
      </a>

    </div>

  </div>

</section>