---
layout: default
title: Test Statistic and Standardization
description: Learn what a test statistic is, why standardization is essential in hypothesis testing, and how observed results are converted into evidence.
permalink: /inference/hypothesis-testing/test-statistic-standardization/
sidebar: false
learning_resource: true
translation_pair: test-statistic-standardization
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_inference_hypothesis_testing_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/inference/hypothesis-testing/test-statistic-standardization/",
    label: "Test Statistics and Standardization",
    ts: Date.now()
  }));
  } catch (_) {
    // Lesson remains usable if persistent storage is denied.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Inference</span>
      <span class="badge">Block 3</span>
      <span class="badge">Hypothesis Testing</span>
      <span class="badge">Core Mechanics</span>
    </div>

    <h1>Test Statistic and Standard<wbr>ization</h1>

    <p><a href="/ar/inference/hypothesis-testing/test-statistic-standardization/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: إحصائية الاختبار والمعايرة</a></p>

    <p class="lead">
      Once hypotheses are defined, we need a way to measure how far the observed data depart from the null hypothesis.
    </p>

    <p class="lead">
      Test statistics provide that measurement by converting observed differences into standardized units that can be evaluated using probability models.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/inference/hypothesis-testing/null-and-alternative/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/inference/hypothesis-testing/p-value-meaning/">
         Next: p-Value Meaning →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>The Problem We Need to Solve</h2>

    <p>
      Suppose a manufacturer claims:
    </p>

    
    \[
    \mu_0=500
    \]


    <p>
      and a sample produces:
    </p>

    
    \[
    \bar x=492
    \]


    <p>
      The sample mean differs from the claimed value by:
    </p>

    
    \[
    \bar x-\mu_0=492-500=-8
    \]


    <p>
      Is a difference of 8 large?
    </p>

    <p>
      The answer depends on the amount of natural variability in the sampling process.
    </p>

    <h2>Why Raw Differences Are Not Enough</h2>

    <p>
      A difference of 8 units may be:
    </p>

    <ul class="bullets">

      <li>Huge in one situation</li>

      <li>Tiny in another</li>

    </ul>

    <p>
      The interpretation depends on how much random variation is expected.
    </p>

    <div class="concept-box">

      <strong>Key idea:</strong>

      <p>
        Evidence is determined not by the size of a difference alone, but by its size relative to expected sampling variability.
      </p>

    </div>

    <h2>The Need for Standardization</h2>

    <p>
      To evaluate evidence fairly,
      we compare the observed difference to the amount of variation expected under the null hypothesis.
    </p>

    <p>
      This process is called standardization.
    </p>

    <h2>The General Formula</h2>

    <p>
      Test statistics for one parameter, such as z and t, usually have the form:
    </p>

    
    \[
    \text{test statistic}=\frac{\text{estimate}-\text{null value}}{\text{standard error}}
    \]


    <p>
      where:
    </p>

    <ul class="bullets">

      <li>Estimate = value computed from the sample</li>

      <li>Null value = value specified by the null hypothesis</li>

      <li>Standard error = standard deviation of the estimate’s sampling distribution</li>

    </ul>

    <h2>Interpreting the Formula</h2>

    <p>
      The numerator measures departure from the null hypothesis.
    </p>

    <p>
      The denominator measures expected random variability.
    </p>

    <p>
      Together they tell us:
    </p>

    <div class="example-box">

      <p>
        How many standard errors away from the null expectation the observation lies.
      </p>

    </div>

    <h2>The z Statistic</h2>

    <p>
      When population variability is known,
      a common test statistic is:
    </p>

    
    \[
    Z=\frac{\bar X-\mu_0}{\sigma/\sqrt n}
    \]


    <p>
      where:
    </p>

    <ul class="bullets">

      <li>x̄ = observed sample mean</li>

      <li>μ₀ = null-hypothesis value</li>

      <li>σ/√n = standard error of the sample mean when σ is known</li>

    </ul>

    <h2>An Example</h2>

    <p>
      Suppose:
    </p>

    <div class="example-box">

      <p>
        Sample mean = 492
      </p>

      <p>
        Null value = 500
      </p>

      <p>
        Standard error = 2
      </p>

    </div>

    <p>
      Then:
    </p>

    
    \[
    Z=\frac{492-500}{2}=-4
    \]


    <p>
      The observed mean is four standard errors below the null expectation.
    </p>

    <h2>Why Standard Errors Matter</h2>

    <p>
      Consider the same observed difference:
    </p>

    
    \[
    \bar x-\mu_0=-8
    \]


    <p>
      but now suppose:
    </p>

    <div class="example-box">

      <p>
        SE = 20
      </p>

    </div>

    <p>
      Then:
    </p>

    
    \[
    Z=\frac{-8}{20}=-0.4
    \]


    <p>
      Suddenly the same difference appears quite ordinary.
    </p>

    <p>
      The evidence changes because the expected variability changed.
    </p>

    <h2>Large vs Small Test Statistics</h2>

    <div class="table-wrap">

      <table>
        <caption>Reading the size of a test statistic</caption>

        <thead>
          <tr>
            <th scope="col">Statistic Magnitude</th>
            <th scope="col">Interpretation</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>z or t near 0</td>
            <td>Data consistent with H₀</td>
          </tr>

          <tr>
            <td>Moderate z or t</td>
            <td>Some departure from H₀</td>
          </tr>

          <tr>
            <td>Large absolute value of z or t</td>
            <td>Strong departure from H₀</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>The Direction Matters Too</h2>

    <p>
      Test statistics contain information about direction.
    </p>

    <div class="table-wrap">

      <table>
        <caption>Reading the sign of a test statistic</caption>

        <thead>
          <tr>
            <th scope="col">Value</th>
            <th scope="col">Meaning</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>Positive</td>
            <td>Observed value exceeds null expectation</td>
          </tr>

          <tr>
            <td>Negative</td>
            <td>Observed value falls below null expectation</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      The sign becomes especially important for one-sided tests.
    </p>

    <h2>The t Statistic</h2>

    <p>
      When population variability is unknown,
      statisticians replace σ with the sample standard deviation.
    </p>

    <p>
      This produces the t statistic:
    </p>

    
    \[
    T=\frac{\bar X-\mu_0}{s/\sqrt n}
    \]


    <p>
      The logic remains identical.
    </p>

    <p>
      Only the probability distribution changes.
    </p>

    <h2>A Universal Idea</h2>

    <p>
      z and t statistics follow the same blueprint:
    </p>

    
    \[
    \text{standardized discrepancy}=\frac{\text{observed}-\text{expected under }H_0}{\text{standard error}}
    \]


    <p>
      This pattern appears throughout statistics, but not every test statistic has this form. Chi-square and F statistics combine several squared differences, or compare two variances. They cannot be negative, and a typical value when the null hypothesis is true is not 0: it is near the degrees of freedom for chi-square, and near 1 for F.
    </p>

    <h2>Why Standardization Is Powerful</h2>

    <p>
      Raw measurements may use different units:
    </p>

    <ul class="bullets">

      <li>Points</li>

      <li>Dollars</li>

      <li>Milliliters</li>

      <li>Percentages</li>

    </ul>

    <p>
      Standardization converts them into a common scale measured in standard errors.
    </p>

    <p>
      This allows probability calculations to be performed consistently.
    </p>

    <h2>The Sampling Distribution Connection</h2>

    <p>
      Under the null hypothesis and the assumptions of the test, the test statistic has a known sampling distribution, exactly or approximately.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">

      <li>Standard normal distribution</li>

      <li>t distribution</li>

      <li>Chi-square distribution</li>

      <li>F distribution</li>

    </ul>

    <p>
      These distributions determine how unusual the observed statistic is.
    </p>

    <h2>What Counts as Unusual?</h2>

    <p>
      A test statistic near the center of its distribution is unsurprising.
    </p>

    <p>
      A statistic far into the tails is unusual under the null hypothesis.
    </p>

    <p>
      The more unusual the statistic,
      the stronger the evidence against the null.
    </p>

    <p>
      Compare sizes only within the same distribution. With 3 degrees of freedom, t = 2.5 has a two-sided p-value of 0.088, while the smaller value z = 2.2 has a p-value of 0.028.
    </p>

    <h2>The Missing Piece</h2>

    <p>
      We now know how to quantify departure from the null hypothesis.
    </p>

    <p>
      But we still need a way to convert that departure into a probability statement.
    </p>

    <p>
      That probability is called the p-value.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        A z or t statistic expresses the difference between the observed data and the null hypothesis in units of standard error. Within the same null distribution, a larger absolute value means stronger evidence against the null hypothesis.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      Once a test statistic is computed,
      statisticians evaluate how unusual it would be if the null hypothesis were true.
    </p>

    <p>
      The probability of observing evidence at least this extreme is called the p-value.
    </p>

    <p>
      The next lesson introduces p-values, one of the most important—and most misunderstood—concepts in statistics.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Raw differences must be evaluated relative to expected variability</li>

        <li>Standardization converts differences into standard-error units</li>

        <li>z and t statistics follow (Observed − Expected)/SE; chi-square and F statistics do not</li>

        <li>Within one null distribution, larger absolute z or t values indicate stronger departures from H₀</li>

        <li>The sign indicates the direction of departure</li>

        <li>z and t statistics are common examples</li>

        <li>Standardization allows probability calculations across different scales</li>

        <li>Test statistics are the bridge between data and p-values</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/inference/hypothesis-testing/null-and-alternative/">
         ← Previous: Null and Alternative Hypotheses
      </a>

      <a class="btn"
         href="/inference/hypothesis-testing/p-value-meaning/">
         Next: p-Value Meaning →
      </a>

    </div>

  </div>

</section>