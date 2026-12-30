---
layout: default
title: Confidence Interval for a Mean (σ Unknown) — t Interval
description: Learn how to construct and interpret a confidence interval for a population mean when the population standard deviation is unknown.
permalink: /inference/confidence-intervals/ci-for-mean-sigma-unknown-t/
sidebar: false
learning_resource: true
translation_pair: ci-for-mean-sigma-unknown-t
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_inference_confidence_intervals_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/inference/confidence-intervals/ci-for-mean-sigma-unknown-t/",
    label: "Confidence Interval for a Mean (σ Unknown) — t Interval",
    ts: Date.now()
  }));
  } catch (_) {
    // Gracefully continue when the browser denies persistent storage.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Inference</span>
      <span class="badge">Block 2</span>
      <span class="badge">Confidence Intervals</span>
      <span class="badge">Most Common CI</span>
    </div>

    <h1>Confidence Interval for a Mean (σ Unknown) — t Interval</h1>

    <p><a href="/ar/inference/confidence-intervals/ci-for-mean-sigma-unknown-t/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: فترة t للمتوسط</a></p>

    <p class="lead">
      In real statistical work, the population standard deviation is almost never known.
    </p>

    <p class="lead">
      Instead, we estimate it from the sample. This introduces additional uncertainty, which is why the t distribution is used instead of the normal distribution.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/inference/confidence-intervals/ci-for-mean-sigma-known-z/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/inference/confidence-intervals/conditions-normality-clt-independence/">
         Next: Conditions — Normality, CLT, Independence →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>Why the z Interval Is Usually Unrealistic</h2>

    <p>
      The z interval assumes the population standard deviation:
    </p>

    
    \[
    \sigma
    \]


    <p>
      is known.
    </p>

    <p>
      In practice, this is rarely true.
    </p>

    <p>
      Most of the time we only have sample data, so population variability must be estimated.
    </p>

    <h2>Replacing σ with s</h2>

    <p>
      Since σ is unknown, we replace it with the sample standard deviation:
    </p>

    
    \[
    s
    \]


    <p>
      This estimate introduces additional uncertainty because:
    </p>

    <ul class="bullets">

      <li>The sample mean varies from sample to sample.</li>

      <li>The sample standard deviation varies from sample to sample.</li>

    </ul>

    <p>
      Both sources of uncertainty must now be considered.
    </p>

    <h2>Why the t Distribution Appears</h2>

    <p>
      When σ is replaced by s,
      the standardized statistic no longer follows the standard normal distribution.
    </p>

    <p>
      If the observations are independent and come from a normal population, it follows a t distribution with n − 1 degrees of freedom exactly. For other populations with finite variance the t distribution is an approximation, which usually improves as n grows.
    </p>

    <div class="concept-box">

      <strong>Key idea:</strong>

      <p>
        The t distribution accounts for uncertainty introduced by estimating population variability.
      </p>

    </div>

    <h2>The t Distribution Revisited</h2>

    <p>
      The t distribution resembles the normal distribution but has heavier tails.
    </p>

    <p>
      Heavier tails allow more probability for extreme values.
    </p>

    <p>
      This extra probability reflects the added uncertainty from estimating σ.
    </p>

    <h2>The Standard Error</h2>

    <p>
      When σ is unknown, the estimated standard error becomes:
    </p>

    
    \[
    \widehat{\operatorname{SE}}(\bar X)=\frac{s}{\sqrt n}
    \]


    <p>
      This is the estimated variability of the sample mean.
    </p>

    <h2>The t Confidence Interval Formula</h2>

    <p>
      Applying the confidence interval blueprint gives:
    </p>

    
    \[
    \bar x\pm t_{n-1,\,1-\alpha/2}\frac{s}{\sqrt n}
    \]


    <p>
      This is the one-sample t confidence interval for a population mean.
    </p>

    <h2>Understanding the Components</h2>

    <div class="table-wrap">

      <table>
        <caption>Symbols in the formula of the t interval</caption>

        <thead>
          <tr>
            <th scope="col">Symbol</th>
            <th scope="col">Meaning</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>x̄</td>
            <td>Sample mean</td>
          </tr>

          <tr>
            <td>t*</td>
            <td>t critical value</td>
          </tr>

          <tr>
            <td>s</td>
            <td>Sample standard deviation</td>
          </tr>

          <tr>
            <td>n</td>
            <td>Sample size</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>Degrees of Freedom</h2>

    <p>
      Unlike z critical values,
      t critical values depend on degrees of freedom.
    </p>

    <p>
      For a one-sample mean interval:
    </p>

    
    \[
    \operatorname{df}=n-1
    \]


    <p>
      The degrees of freedom determine the exact shape of the t distribution.
    </p>

    <h2>Why Degrees of Freedom Matter</h2>

    <p>
      Small samples provide less information about population variability.
    </p>

    <p>
      Therefore:
    </p>

    <ul class="bullets">

      <li>Small df → larger t critical values</li>

      <li>Large df → t approaches z</li>

    </ul>

    <p>
      This automatically adjusts interval width based on sample size.
    </p>

    <h2>Example Setup</h2>

    <p>
      Suppose:
    </p>

    <div class="example-box">

      <p>
        Sample mean = 80
      </p>

      <p>
        Sample standard deviation = 15
      </p>

      <p>
        Sample size = 25
      </p>

      <p>
        Confidence level = 95%
      </p>

    </div>

    <h2>Step 1: Compute the Standard Error</h2>

    <p>
      Using:
    </p>

    
    \[
    \widehat{\operatorname{SE}}(\bar X)=\frac{s}{\sqrt n}
    \]


    <p>
      gives:
    </p>

    
    \[
    \widehat{\operatorname{SE}}(\bar X)=\frac{15}{\sqrt{25}}=3
    \]


    <h2>Step 2: Determine Degrees of Freedom</h2>

    <p>
      Since:
    </p>

    
    \[
    \operatorname{df}=25-1=24
    \]


    <p>
      we use a t critical value based on 24 degrees of freedom.
    </p>

    <h2>Step 3: Find the Critical Value</h2>

    <p>
      For:
    </p>

    <div class="example-box">

      <p>
        95% confidence
      </p>

      <p>
        df = 24
      </p>

    </div>

    <p>
      the critical value is approximately:
    </p>

    <div class="example-box">

      <p>
        t* ≈ 2.064
      </p>

    </div>

    <h2>Step 4: Compute the Margin of Error</h2>

    <p>
      Margin of error:
    </p>

    
    \[
    \operatorname{ME}\approx2.064(3)=6.192\approx6.19
    \]


    <h2>Step 5: Construct the Interval</h2>

    <p>
      Therefore:
    </p>

    
    \[
    80\pm6.192\approx[\,73.81,\ 86.19\,]
    \]


    <p>
      giving:
    </p>

    <div class="example-box">

      <p>
        (73.81, 86.19)
      </p>

    </div>

    <h2>Comparing z and t Intervals</h2>

    <p>
      For the same standard error, a t interval is wider than a z interval, because the t critical value is larger. In the example, z* = 1.96 would give a margin of 5.88 instead of 6.19.
    </p>

    <p>
      This reflects the additional uncertainty from estimating σ.
    </p>

    <p>
      In a single sample the t interval can still be the narrower one, because s varies and may fall below σ. For normal data and n = 25, the 95% t interval is 4% wider on average than the z interval that uses the true σ, but it is narrower in 40% of samples.
    </p>

    <div class="table-wrap">

      <table>
        <caption>z interval and t interval compared</caption>

        <thead>

          <tr>
            <th scope="col">Feature</th>
            <th scope="col">z Interval</th>
            <th scope="col">t Interval</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Population SD known?</td>
            <td>Yes</td>
            <td>No</td>
          </tr>

          <tr>
            <td>Critical values</td>
            <td>z</td>
            <td>t</td>
          </tr>

          <tr>
            <td>Depends on df?</td>
            <td>No</td>
            <td>Yes</td>
          </tr>

          <tr>
            <td>Larger critical value?</td>
            <td>No</td>
            <td>Yes</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>What Happens as Sample Size Grows?</h2>

    <p>
      Larger samples estimate population variability more accurately.
    </p>

    <p>
      As sample size increases:
    </p>

    <ul class="bullets">

      <li>Degrees of freedom increase</li>

      <li>t critical values decrease</li>

      <li>t approaches the normal distribution</li>

    </ul>

    <p>
      Eventually the distinction between z and t becomes very small.
    </p>

    <h2>Why This Is the Most Important Mean Interval</h2>

    <p>
      Because σ is rarely known,
      the t interval is the standard method for estimating population means.
    </p>

    <p>
      It is one of the most widely used confidence intervals in statistics.
    </p>

    <h2>When Is the t Interval Appropriate?</h2>

    <p>
      The method is appropriate when:
    </p>

    <ul class="bullets">

      <li>Data come from a random sample</li>

      <li>Observations are independent</li>

      <li>The sampling distribution is approximately normal</li>

    </ul>

    <p>
      The next lesson focuses entirely on these conditions.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        When population variability is unknown, confidence intervals for means use the sample standard deviation, a t critical value, and the estimated standard error s/√n.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      Every confidence interval formula relies on assumptions.
    </p>

    <p>
      For mean intervals, the most important involve independence, normality, and the Central Limit Theorem.
    </p>

    <p>
      The next lesson examines when mean confidence intervals are trustworthy and when caution is needed.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>The t interval is used when the population standard deviation is unknown</li>

        <li>The standard error is estimated using s/√n</li>

        <li>The interval formula is x̄ ± t*SE</li>

        <li>t critical values depend on degrees of freedom</li>

        <li>Degrees of freedom equal n − 1 for one-sample mean intervals</li>

        <li>For the same standard error, t intervals are wider than z intervals</li>

        <li>As sample size increases, t approaches the normal distribution</li>

        <li>The t interval is the most commonly used confidence interval for means</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/inference/confidence-intervals/ci-for-mean-sigma-known-z/">
         ← Previous: CI for Mean (σ Known)
      </a>

      <a class="btn"
         href="/inference/confidence-intervals/conditions-normality-clt-independence/">
         Next: Conditions — Normality, CLT, Independence →
      </a>

    </div>

  </div>

</section>