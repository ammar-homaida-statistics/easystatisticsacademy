---
layout: default
title: "2. Estimating Equations (Preview)"
description: "Generalize estimation using equations; connect method of moments to modern estimation frameworks."
permalink: /mathematical-statistics/alternative-estimation-methods/estimating-equations-preview/
sidebar: false
learning_resource: true
translation_pair: estimating-equations-preview
---

<!-- Continue-reading tracking -->
<script>
  (function () {
    "use strict";
    try {
    localStorage.setItem(
      "esa_continue_ms_methods_last_lesson_v0",
      JSON.stringify({
        url: "/mathematical-statistics/alternative-estimation-methods/estimating-equations-preview/",
        label: "Lesson 2 — Estimating Equations",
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
        <span class="badge">Lesson 2</span>
        <span class="badge">Equations</span>
        <span class="badge">Generalization</span>
      </div>

      <h1>2. Estimating Equations (Preview)</h1>
      <p><a href="/ar/mathematical-statistics/alternative-estimation-methods/estimating-equations-preview/" lang="ar" dir="rtl">اقرأ بالعربية: معادلات التقدير (تمهيد)</a></p>

      <p class="lead">
        Many estimators are defined as solutions to equations.
        This perspective unifies method of moments, likelihood,
        and modern estimation techniques.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/alternative-estimation-methods/">Back to Block 7</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Estimation as solving equations, not just maximizing functions.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Understand how estimators can be defined as solutions to equations,
      and how this generalizes the method of moments and likelihood methods.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) General idea</h2>
  </div>

  <p>
    Many estimators are defined as the solution θ̂ of an equation of the form
  </p>
  <div class="card">
    \[
    \sum_{i=1}^{n} \psi(X_i,\hat{\theta}) = 0.
    \]
  </div>
  <p>
    The function ψ decides what is estimated and how strongly each observation counts. For the equation to point at the true value θ₀, it must be <strong>unbiased</strong>:
  </p>
  <div class="card">
    \[
    \mathbb{E}[\psi(X,\theta_0)] = 0.
    \]
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Familiar estimators as special cases</h2>
  </div>

  <div class="grid grid-2">

    <div class="card">
      <h3>Method of moments</h3>
      <p style="margin:0;">
        ψ is the difference between a power of X and its expectation. For the mean, ψ = x − θ.
      </p>
    </div>

    <div class="card">
      <h3>Maximum likelihood</h3>
      <p style="margin:0;">
        ψ is the score of one observation. This holds when the maximum is inside the parameter space.
      </p>
    </div>

    <div class="card">
      <h3>Median</h3>
      <p style="margin:0;">
        ψ is the sign of x − θ. As many observations lie above the solution as below it.
      </p>
    </div>

    <div class="card">
      <h3>Huber estimator</h3>
      <p style="margin:0;">
        ψ is x − θ, cut off at −c and c. It is a compromise between the mean and the median.
      </p>
    </div>

  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Worked example: three equations, one data set</h2>
  </div>

  <p>
    Take the data 1, 2, 3, 4 and 20. For the Huber estimator use c = 4.
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Mean, median and Huber estimates of the same five observations">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Data: 1, 2, 3, 4, 20</caption>
      <thead><tr><th scope="col">ψ(x, θ)</th><th scope="col">Estimate</th><th scope="col">Value counted for 20</th></tr></thead>
      <tbody>
        <tr><th scope="row">x − θ</th><td>6.0</td><td>14</td></tr>
        <tr><th scope="row">sign of x − θ</th><td>3.0</td><td>1</td></tr>
        <tr><th scope="row">x − θ cut at ±4</th><td>3.5</td><td>4</td></tr>
      </tbody>
    </table>
  </div>
  <div class="card">
    <strong>Check for Huber.</strong> At θ = 3.5 the differences are −2.5, −1.5, −0.5, 0.5 and 16.5. The last one is cut to 4, and the sum is −4 + 4 = 0.
  </div>
  <p>
    The value 20 pulls the mean far from the other data. A bounded ψ limits the pull of any single observation. The next lessons return to this idea.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Standard errors without the full model</h2>
  </div>

  <p>
    Under regularity conditions the solution is asymptotically normal, with a variance of the <strong>sandwich</strong> form:
  </p>
  <div class="card">
    \[
    \sqrt{n}(\hat{\theta}-\theta_0) \xrightarrow{d} N(0,\,B/A^2),
    \]
  </div>
  <div class="card">
    \[
    A = -\frac{d}{d\theta}\,\mathbb{E}[\psi(X,\theta)]
    \]
  </div>
  <div class="card">
    \[
    B = \mathbb{E}[\psi^2]
    \]
  </div>
  <p>
    both evaluated at θ₀. If ψ is the score of a correct model, then A = B = I₁(θ₀), and the variance reduces to 1/I₁(θ₀).
  </p>
  <p>
    <strong>Take the expectation first, then the derivative.</strong> For a smooth ψ the order does not matter. For the median it does: ψ is a sign, so its own derivative is 0 wherever it exists, and this would give A = 0. The expectation is smooth: it is 1 − 2F(θ), where F is the distribution function of the data. With the density f this gives A = 2f(θ₀) and B = 1, so the variance is 1/(4f(θ₀)²). For normal data with σ = 1 it is 1.571, against 1 for the mean.
  </p>
  <div class="card">
    <strong>Example.</strong> The counts 0, 1, 2, 5 and 12 have mean 4. The Poisson score equation gives θ̂ = 4, and the Poisson standard error is √(4/5) = 0.894. The variance of the data with divisor n is 18.8, not 4, so the sandwich standard error is √(18.8/5) = 1.939. The estimate is the same; the model-based standard error is too small.
  </div>
  <p class="muted-mini">
    With only five observations the sandwich value is itself imprecise. The example shows the calculation, not a recommended sample size.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) Where the idea leads</h2>
  </div>

  <div class="card">
    <ul class="bullets">
      <li><strong>M-estimators:</strong> the general class studied here, including robust estimators.</li>
      <li><strong>Generalized method of moments (GMM):</strong> more equations than parameters. They cannot all be zero, so a weighted distance from zero is minimized.</li>
      <li><strong>Generalized estimating equations (GEE):</strong> regression for repeated measurements on the same units.</li>
    </ul>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Define an unbiased estimating equation</li>
        <li>See moments, likelihood, median and Huber as special cases</li>
        <li>Compute the sandwich standard error in a simple case</li>
        <li>Prepare for robust estimation</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">

    <div class="callout-copy">
      <h2>Next lesson</h2>
      <p style="margin:0;">
        We now explore a different paradigm:
        Bayesian estimation based on posterior distributions.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/alternative-estimation-methods/bayesian-point-estimation-preview/">
          Continue to Lesson 3 →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/alternative-estimation-methods/method-of-moments/" style="color:#1a73e8; text-decoration:underline;">
            Lesson 1: Method of Moments
          </a>
        </div>
      </div>
    </div>

  </div>
</section>