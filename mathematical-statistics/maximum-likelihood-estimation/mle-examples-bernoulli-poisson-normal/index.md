---
layout: default
title: "5. MLE Examples: Bernoulli, Poisson, Normal"
description: "Maximum likelihood estimators in the Bernoulli, Poisson, normal and exponential models, with derivations, numbers, bias and samples that have no MLE."
permalink: /mathematical-statistics/maximum-likelihood-estimation/mle-examples-bernoulli-poisson-normal/
sidebar: false
learning_resource: true
translation_pair: mle-examples-bernoulli-poisson-normal
---

<!-- ✅ Update continue-reading keys -->
<script>
  (function () {
    "use strict";
    // Saving progress is optional; blocked storage never hides this lesson.
    try {
    localStorage.setItem(
      "esa_continue_ms_mle_last_lesson_v0",
      JSON.stringify({
        url: "/mathematical-statistics/maximum-likelihood-estimation/mle-examples-bernoulli-poisson-normal/",
        label: "Lesson 5 — MLE Examples",
        ts: Date.now()
      })
    );

    localStorage.setItem(
      "esa_continue_ms_last_block_v0",
      JSON.stringify({
        url: "/mathematical-statistics/maximum-likelihood-estimation/",
        label: "Block 3 — Maximum Likelihood Estimation",
        ts: Date.now()
      })
    );
    } catch (_) {
      // The lesson remains readable when localStorage is unavailable.
    }
  })();
</script>

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">Block 3</span>
        <span class="badge">Lesson 5</span>
        <span class="badge">Examples</span>
        <span class="badge">Core Models</span>
      </div>

      <h1>5. MLE Examples: Bernoulli, Poisson, Normal</h1>
      <p><a href="/ar/mathematical-statistics/maximum-likelihood-estimation/mle-examples-bernoulli-poisson-normal/" lang="ar" dir="rtl">اقرأ بالعربية: أمثلة على تقدير الإمكان الأعظم</a></p>

      <p class="lead">
        We derive the MLE in the Bernoulli, Poisson, normal and exponential models and look at the samples for which it does not exist.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/maximum-likelihood-estimation/">Back to Block 3</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        The sample mean appears often, but not always.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Derive the MLE in four standard models, check the boundary cases, and see what the results have in common.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Bernoulli model</h2>
  </div>

  <p>
    With s successes in n trials, ℓ(p) = s log p + (n − s) log(1 − p). For 0 &lt; s &lt; n the likelihood equation gives
  </p>
  <div class="card">
    \[
    \hat{p}=\frac{s}{n}=\bar{x}.
    \]
  </div>
  <p>
    For 7 successes in 10 trials the MLE is 0.7. If all trials have the same result, the MLE is 0 or 1. It exists only if Θ contains that end point.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Poisson model</h2>
  </div>

  <p>
    For independent counts x₁, …, x<sub>n</sub>, up to a constant,
  </p>
  <div class="card">
    \[
    \ell(\lambda)=-n\lambda+\Big(\sum_i x_i\Big)\log\lambda.
    \]
  </div>
  <p>
    The equation −n + (Σx)/λ = 0 gives
  </p>
  <div class="card">
    \[
    \hat{\lambda}=\bar{x},
    \]
  </div>
  <p>
    and the second derivative −(Σx)/λ² is negative, so this is the maximum. For the counts 2, 0, 3, 1, 4 the MLE is 2.
  </p>
  <div class="card">
    <strong>All counts zero.</strong> Then ℓ(λ) = −nλ, which rises as λ approaches 0. With Θ = (0, ∞) there is no MLE. For small λ this is not rare: with λ = 0.1 and n = 10 it happens in 36.8% of samples.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Normal model with unknown mean and variance</h2>
  </div>

  <p>
    Up to a constant,
  </p>
  <div class="card">
    \[
    \ell(\mu,\sigma^2)=-\frac{n}{2}\log\sigma^2-\frac{\sum_i(x_i-\mu)^2}{2\sigma^2}.
    \]
  </div>
  <p>
    For every σ² the best μ is the sample mean. Put it into ℓ and maximize over σ²:
  </p>
  <div class="card">
    \[
    \hat{\mu}=\bar{x},\quad \hat{\sigma}^2=\frac{1}{n}\sum_i(x_i-\bar{x})^2.
    \]
  </div>
  <p>
    For the data 4, 6, 8, 10, 12 the mean is 8 and the squared deviations add up to 40. The MLE of the variance is 40/5 = 8, while the usual sample variance is 40/4 = 10.
  </p>
  <div class="card">
    <ul class="bullets">
      <li>The divisor is n, so the estimator is biased: its expected value is (n − 1)σ²/n. The bias disappears as n grows.</li>
      <li>If all observations are equal, the sum of squares is 0 and the likelihood grows without limit as σ² goes to 0. There is no MLE.</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Exponential model</h2>
  </div>

  <p>
    With rate λ and positive data, ℓ(λ) = n log λ − λΣx. The likelihood equation gives
  </p>
  <div class="card">
    \[
    \hat{\lambda}=\frac{1}{\bar{x}}.
    \]
  </div>
  <p>
    For the waiting times 1, 2, 3, 6 the mean is 3, so the MLE of the rate is 0.333 per unit of time. By <a href="/mathematical-statistics/maximum-likelihood-estimation/invariance-property-of-mle/">invariance</a>, the MLE of the mean 1/λ is 3.
  </p>
  <p>
    The rate estimator is biased upward: for n &gt; 1 its expected value is nλ/(n − 1). The MLE of the mean is unbiased.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) Summary</h2>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Maximum likelihood estimators in four standard models">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">Model</th><th scope="col">MLE</th><th scope="col">Unbiased?</th><th scope="col">No MLE when</th></tr></thead>
      <tbody>
        <tr><th scope="row">Bernoulli(p), 0 &lt; p &lt; 1</th><td>x̄</td><td>yes</td><td>all 0 or all 1</td></tr>
        <tr><th scope="row">Poisson(λ), λ &gt; 0</th><td>x̄</td><td>yes</td><td>all counts 0</td></tr>
        <tr><th scope="row">Normal(μ, σ²)</th><td>x̄ and Σ(x − x̄)²/n</td><td>mean yes, variance no</td><td>all values equal</td></tr>
        <tr><th scope="row">Exponential(λ)</th><td>1/x̄</td><td>no</td><td>never</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    “Unbiased” refers to the formula in the table, used for every sample.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) What the examples have in common</h2>
  </div>

  <p>
    All four are <a href="/mathematical-statistics/statistical-models/examples-of-parametric-models/">exponential families</a>. For them an interior MLE matches the observed mean of a statistic to its expected value: the mean of x, and in the normal model also the mean of x². This is why the sample mean appears so often.
  </p>
  <p>
    The pattern is not a general law. For Uniform(0, θ) the MLE is the largest observation, and for the center of a Laplace distribution it is the median.
  </p>
  <p>
    The estimators of p, of the Poisson λ and of μ reach the <a href="/mathematical-statistics/fisher-information-and-efficiency/cramer-rao-lower-bound/">Cramér–Rao lower bound</a> for every n. The variance estimator is biased, so the bound for unbiased estimators does not apply to it directly.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Derive the MLE in four models</li>
        <li>Name the samples for which no MLE exists</li>
        <li>Explain why the MLE of the variance is biased</li>
        <li>See why the sample mean appears so often</li>
      </ul>
    </div>
  </div>
</section>

<!-- ✅ Next + Previous navigation -->
<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next block</h2>
      <p style="margin:0;">
        We now evaluate estimators using bias,
        variance, consistency, and efficiency.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/estimator-properties/">
          Continue to Block 4 — Estimator Properties →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/maximum-likelihood-estimation/existence-and-uniqueness/" style="color:#1a73e8; text-decoration:underline;">
            Lesson 4: Existence and Uniqueness
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
