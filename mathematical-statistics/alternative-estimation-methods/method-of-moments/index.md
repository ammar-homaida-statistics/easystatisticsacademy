---
layout: default
title: "1. Method of Moments"
seo_title: "Method of Moments Estimation"
description: "Construct estimators by matching theoretical moments to sample moments."
permalink: /mathematical-statistics/alternative-estimation-methods/method-of-moments/
sidebar: false
learning_resource: true
translation_pair: method-of-moments
---

<!-- Continue-reading tracking -->
<script>
  (function () {
    "use strict";
    try {
    localStorage.setItem(
      "esa_continue_ms_methods_last_lesson_v0",
      JSON.stringify({
        url: "/mathematical-statistics/alternative-estimation-methods/method-of-moments/",
        label: "Lesson 1 — Method of Moments",
        ts: Date.now()
      })
    );

    localStorage.setItem(
      "esa_continue_ms_last_block_v0",
      JSON.stringify({
        url: "/mathematical-statistics/alternative-estimation-methods/",
        label: "Block 7 — Alternative Estimation Methods",
        ts: Date.now()
      })
    );

    } catch (_) {
      // Optional storage must never prevent lesson content from loading.
    }
  })();
</script>

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">Block 7</span>
        <span class="badge">Lesson 1</span>
        <span class="badge">Moments</span>
        <span class="badge">Estimation</span>
      </div>

      <h1>1. Method of Moments</h1>
      <p><a href="/ar/mathematical-statistics/alternative-estimation-methods/method-of-moments/" lang="ar" dir="rtl">اقرأ بالعربية: طريقة العزوم</a></p>

      <p class="lead">
        The method of moments constructs estimators by matching
        theoretical moments of a distribution to sample moments.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/alternative-estimation-methods/">Back to Block 7</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Estimation by matching model structure to observed data.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Understand how estimators can be obtained by equating
      sample moments with theoretical moments of a model.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Population and sample moments</h2>
  </div>

  <p>
    The population moment of order k is the expectation of the k-th power, when it exists:
  </p>
  <div class="card">
    \[
    \mu_k = \mathbb{E}[X^k].
    \]
  </div>
  <p>
    The sample moment of order k replaces the expectation by an average:
  </p>
  <div class="card">
    \[
    m_k = \frac{1}{n}\sum_{i=1}^{n} X_i^k.
    \]
  </div>
  <p>
    By the law of large numbers, a sample moment converges to the population moment whenever the population moment is finite.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) The method</h2>
  </div>

  <p>
    Write the population moments as functions of the parameters, set them equal to the sample moments, and solve for the parameters. A model with p parameters usually needs the first p moments.
  </p>
  <p>
    For the mean μ, the first moment gives the sample mean. For the variance, the first two moments give
  </p>
  <div class="card">
    \[
    \hat{\sigma}^2 = m_2 - m_1^2 = \frac{1}{n}\sum_i (X_i-\bar{X})^2.
    \]
  </div>
  <p class="muted-mini">
    The divisor is n, not n − 1. The moment estimator of a variance is biased in small samples.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Worked example with two parameters</h2>
  </div>

  <p>
    A gamma distribution with shape α and scale β has mean αβ and variance αβ². Solving the two equations gives
  </p>
  <div class="card">
    \[
    \hat{\beta} = \frac{\hat{\sigma}^2}{\bar{X}},\quad \hat{\alpha} = \frac{\bar{X}^2}{\hat{\sigma}^2}.
    \]
  </div>
  <p>
    For the data 2, 4, 6, 8 and 10, the mean is 6 and the variance with divisor n is 8. So β̂ = 8/6 = 1.333 and α̂ = 36/8 = 4.5.
  </p>
  <p>
    The maximum likelihood estimator of α has no closed form. This is where the method is most useful: it gives a quick estimate, which can also start a numerical maximization.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) When the answer is impossible</h2>
  </div>

  <p>
    For Uniform(0, θ) the mean is θ/2, so the moment estimator is twice the sample mean.
  </p>
  <div class="card">
    Observe 1, 2 and 9. The mean is 4, so θ̂ = 8. But an observation of 9 is impossible if θ = 8. The method uses only the mean and ignores the information in the largest value.
  </div>
  <p>
    The estimator based on the maximum, (n + 1)/n times the largest observation, is also unbiased and far more precise:
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Variances of two unbiased estimators of the uniform endpoint">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Variance divided by θ²</caption>
      <thead><tr><th scope="col">n</th><th scope="col">Twice the mean, 1/(3n)</th><th scope="col">From the maximum, 1/(n(n + 2))</th></tr></thead>
      <tbody>
        <tr><th scope="row">10</th><td>0.03333</td><td>0.00833</td></tr>
        <tr><th scope="row">50</th><td>0.00667</td><td>0.00038</td></tr>
      </tbody>
    </table>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) Strengths and limits</h2>
  </div>

  <div class="grid grid-2">

    <div class="card">
      <h3>Simple</h3>
      <p style="margin:0;">
        It often gives closed formulas and does not need the full likelihood.
      </p>
    </div>

    <div class="card">
      <h3>Consistent</h3>
      <p style="margin:0;">
        The estimators are consistent if the moments exist and the solution depends continuously on them.
      </p>
    </div>

    <div class="card">
      <h3>Not unique</h3>
      <p style="margin:0;">
        A Poisson rate equals both the mean and the variance, so different moments give different estimators.
      </p>
    </div>

    <div class="card">
      <h3>Not always possible</h3>
      <p style="margin:0;">
        The Cauchy distribution has no mean, so there is no first moment to match.
      </p>
    </div>

  </div>
  <p style="margin-top:.75rem;">
    In large samples from a correct regular model, the MLE is at least as precise as a moment estimator. For the mean of a normal, Poisson or Bernoulli model the two coincide.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Define sample and population moments</li>
        <li>Solve moment equations for one and two parameters</li>
        <li>Recognize estimates that contradict the data</li>
        <li>Compare moment estimators with maximum likelihood</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">

    <div class="callout-copy">
      <h2>Next lesson</h2>
      <p style="margin:0;">
        We now generalize the method of moments
        using estimating equations.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/alternative-estimation-methods/estimating-equations-preview/">
          Continue to Lesson 2 →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous block</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/asymptotic-theory/" style="color:#1a73e8; text-decoration:underline;">
            Block 6: Asymptotic Theory
          </a>
        </div>
      </div>
    </div>

  </div>
</section>