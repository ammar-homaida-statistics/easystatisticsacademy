---
layout: default
title: Chi-Square and Variance
description: Learn the chi-square distribution and how it is used to study population variance and variability.
permalink: /probability/sampling-distributions/chi-square-and-variance/
sidebar: false
learning_resource: true
translation_pair: sd-chi-square-and-variance
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_probability_sampling_distributions_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/probability/sampling-distributions/chi-square-and-variance/",
    label: "Chi-Square Distribution & Variance Inference",
    ts: Date.now()
    }));
  } catch (_) {
    // Browser storage can be blocked or full without preventing reading.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Probability</span>
      <span class="badge">Block 7</span>
      <span class="badge">Sampling Distributions</span>
      <span class="badge">Variance Inference</span>
    </div>

    <h1>Chi-Square and Variance</h1>

    <p><a href="/ar/probability/sampling-distributions/chi-square-and-variance/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">
      Means are important, but variability is equally important.
    </p>

    <p class="lead">
      The chi-square distribution provides the foundation for statistical inference about population variance and standard deviation.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/probability/sampling-distributions/t-distribution-and-t-test/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/probability/sampling-distributions/f-distribution-and-anova-preview/">
         Next: F Distribution and ANOVA Preview →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>Why Study Variance?</h2>

    <p>
      Two datasets can have the same mean while having very different levels of variability.
    </p>

    <div class="example-box">

      <p>
        Exam scores clustered tightly around 80
      </p>

      <p>
        Exam scores ranging from 20 to 100
      </p>

    </div>

    <p>
      Both datasets may share the same average,
      but their variability tells very different stories.
    </p>

    <h2>The Need for a New Distribution</h2>

    <p>
      The normal distribution helps analyze means.
    </p>

    <p>
      The t-distribution helps analyze means when population variability is unknown.
    </p>

    <p>
      To analyze variance itself,
      statisticians use the chi-square distribution.
    </p>

    <h2>What Is the Chi-Square Distribution?</h2>

    <div class="concept-box">

      <strong>Definition:</strong>

      <p>
        The chi-square distribution is a probability distribution that arises from sums of squared standard normal variables.
      </p>

    </div>

    <p>
      It is one of the most important distributions in statistical inference.
    </p>

    <h2>How It Is Constructed</h2>

    <p>
      Suppose:
    </p>

    <div class="example-box">

      <p>
        Z₁, Z₂, ..., Zₖ
      </p>

    </div>

    <p>
      are independent standard normal variables.
    </p>

    <p>
      Then the sum of their squares follows a chi-square distribution with k degrees of freedom:
    </p>

    \[
    \sum_{i=1}^{k}Z_i^2\sim\chi^2_{k}
    \]

    <h2>Key Characteristics</h2>

    <ul class="bullets">

      <li>Takes only nonnegative values</li>

      <li>Right-skewed</li>

      <li>Depends on degrees of freedom</li>

      <li>Used extensively in inference</li>

    </ul>

    <h2>The Shape of the Distribution</h2>

    <p>
      Small degrees of freedom produce strong right skewness.
    </p>

    <p>
      Larger degrees of freedom make the distribution more symmetric.
    </p>

    <div class="concept-box">

      <strong>Observation:</strong>

      <p>
        As degrees of freedom increase, the chi-square distribution becomes less skewed.
      </p>

    </div>

    <h2>Degrees of Freedom</h2>

    <p>
      Degrees of freedom determine the exact shape of the chi-square distribution.
    </p>

    <p>
      For variance estimation:
    </p>

    
    \[
    \nu=n-1
    \]


    <p>
      where:
    </p>

    <ul class="bullets">

      <li>n = sample size</li>

    </ul>

    <h2>Connection to Sample Variance</h2>

    <p>
      One of the most important results in statistics is:
    </p>

    
    \[
    \frac{(n-1)S^2}{\sigma^2}\sim\chi^2_{n-1}
    \]


    <p>
      when the observations are independent and come from a normal population.
    </p>

    <p>
      This result forms the basis of variance inference.
    </p>

    <h2>What This Means</h2>

    <p>
      The sample variance:
    </p>

    
    \[
    S^2
    \]


    <p>
      changes from sample to sample.
    </p>

    <p>
      The chi-square distribution describes exactly how that variability behaves.
    </p>

    <h2>Estimating Population Variance</h2>

    <p>
      Most studies do not know:
    </p>

    
    \[
    \sigma^2
    \]


    <p>
      the true population variance.
    </p>

    <p>
      Instead,
      researchers estimate it using:
    </p>

    
    \[
    S^2=\frac{1}{n-1}\sum_{i=1}^{n}(X_i-\bar X)^2
    \]


    <p>
      from the sample.
    </p>

    <h2>Confidence Intervals for Variance</h2>

    <p>
      Let a and b be the 2.5% and 97.5% quantiles of the chi-square distribution with n − 1 degrees of freedom. For normal data, a 95% confidence interval for σ² is:
    </p>

    \[
    \left[\frac{(n-1)s^2}{b},\ \frac{(n-1)s^2}{a}\right]
    \]

    <p>
      The larger quantile gives the lower limit. Taking square roots of both limits gives an interval for σ.
    </p>

    <div class="example-box">

      <p>
        <strong>Example:</strong> n = 20 and s² = 25, so (n − 1)s² = 475.
      </p>

      <p>
        Quantiles with 19 degrees of freedom: a = 8.907 and b = 32.852.
      </p>

      <p>
        95% interval for σ²: 475/32.852 = 14.46 to 475/8.907 = 53.33.
      </p>

      <p>
        95% interval for σ: 3.80 to 7.30.
      </p>

    </div>

    <p>
      The interval is not symmetric around s² = 25, because the chi-square distribution is skewed.
    </p>

    <h2>The Normality Assumption Is Essential Here</h2>

    <p>
      The t interval for a mean becomes more reliable as the sample grows, even when the data are not normal, provided the population variance is finite. The chi-square interval for a variance does not.
    </p>

    <div class="table-wrap" tabindex="0" role="region" aria-label="Actual coverage of the 95% chi-square interval for the variance">

      <table style="display:table;min-width:0;white-space:normal">
        <caption>Actual coverage of the 95% interval for σ² (simulation, 400,000 samples per cell)</caption>
        <thead>
          <tr>
            <th scope="col">Population</th>
            <th scope="col">n = 20</th>
            <th scope="col">n = 100</th>
            <th scope="col">Very large n</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Normal</td>
            <td>95.0%</td>
            <td>95.0%</td>
            <td>95.0%</td>
          </tr>
          <tr>
            <td>Uniform</td>
            <td>99.6%</td>
            <td>99.8%</td>
            <td>99.8%</td>
          </tr>
          <tr>
            <td>Laplace</td>
            <td>81.8%</td>
            <td>79.3%</td>
            <td>78.5%</td>
          </tr>
          <tr>
            <td>Exponential</td>
            <td>73.1%</td>
            <td>69.1%</td>
            <td>67.3%</td>
          </tr>
        </tbody>
      </table>

    </div>

    <p>
      The reason is that the variance of S² depends on the tails of the population. With heavy tails the interval is too short, and a larger sample does not repair it. Box (1953) showed the same problem for tests that compare variances.
    </p>

    <p>
      If normality is doubtful, use a method that does not rely on it, such as a bootstrap interval, or a robust test such as Levene's test when groups are compared. Bootstrap intervals for a variance can also be too short in small samples from heavy-tailed populations.
    </p>

    <p class="muted-mini">
      Box, G. E. P. (1953). Non-normality and tests on variances. Biometrika, 40(3–4), 318–335.
    </p>

    <h2>Variance Hypothesis Tests</h2>

    <p>
      Researchers may wish to test claims such as:
    </p>

    <div class="example-box">

      <p>
        Process variability equals a target value
      </p>

      <p>
        Manufacturing consistency has changed
      </p>

      <p>
        Measurement systems meet quality standards
      </p>

    </div>

    <p>
      For normal data, the statistic (n − 1)s²/σ₀² is compared with the chi-square distribution with n − 1 degrees of freedom, where σ₀² is the claimed variance. This test depends on normality as strongly as the interval does.
    </p>

    <h2>Applications in Quality Control</h2>

    <p>
      Variability is often more important than the average.
    </p>

    <p>
      Manufacturers frequently monitor variance to ensure consistent product quality.
    </p>

    <div class="example-box">

      <p>
        Bottle filling volumes
      </p>

      <p>
        Component dimensions
      </p>

      <p>
        Production tolerances
      </p>

    </div>

    <h2>Applications in Measurement Systems</h2>

    <p>
      Scientists often evaluate whether measurement procedures produce stable and reliable results.
    </p>

    <p>
      Variance-based methods help assess measurement precision.
    </p>

    <h2>Chi-Square Goodness-of-Fit Tests</h2>

    <p>
      Beyond variance estimation,
      chi-square methods are also used to compare observed counts with expected counts.
    </p>

    <div class="example-box">

      <p>
        Survey categories
      </p>

      <p>
        Genetic inheritance patterns
      </p>

      <p>
        Customer preference distributions
      </p>

    </div>

    <p>
      These applications become important later in statistical inference.
    </p>

    <h2>Comparing Distributions Used in Inference</h2>

    <div class="table-wrap">

      <table>
<caption>Distributions used in inference and their main use</caption>

        <thead>

          <tr>
            <th scope="col">Distribution</th>
            <th scope="col">Main Use</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Normal (Z)</td>
            <td>Inference for means when variability is known</td>
          </tr>

          <tr>
            <td>t</td>
            <td>Inference for means when variability is estimated</td>
          </tr>

          <tr>
            <td>Chi-Square</td>
            <td>Inference for variance and variability</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>Why Variance Matters</h2>

    <p>
      Means describe location.
    </p>

    <p>
      Variances describe spread.
    </p>

    <p>
      Understanding both is necessary for a complete understanding of data.
    </p>

    <h2>The Next Step</h2>

    <p>
      Sometimes researchers want to compare variability across multiple groups simultaneously.
    </p>

    <p>
      This requires another important distribution:
    </p>

    <div class="example-box">

      <p>
        The F distribution
      </p>

    </div>

    <p>
      The F distribution forms the basis of ANOVA, one of the most widely used techniques in statistical analysis.
    </p>

    <h2>Looking Ahead</h2>

    <p>
      The next lesson introduces the F distribution and provides a preview of Analysis of Variance (ANOVA), a method used to compare multiple groups at the same time.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>The chi-square distribution is built from sums of squared standard normal variables</li>

        <li>It is never negative and is right-skewed</li>

        <li>Its shape depends on degrees of freedom</li>

        <li>Chi-square distributions describe the behavior of sample variances</li>

        <li>They are used to estimate and test population variance</li>

        <li>The chi-square interval for a variance requires normal data, even in large samples</li>

        <li>Chi-square procedures are important in quality control and measurement analysis</li>

        <li>The chi-square distribution is one of the core distributions of statistical inference</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/probability/sampling-distributions/t-distribution-and-t-test/">
         ← Previous: t Distribution and t Test
      </a>

      <a class="btn"
         href="/probability/sampling-distributions/f-distribution-and-anova-preview/">
         Next: F Distribution and ANOVA Preview →
      </a>

    </div>

  </div>

</section>