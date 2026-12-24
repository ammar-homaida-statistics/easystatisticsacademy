---
layout: default
title: "1. Bias, Variance, and Mean Squared Error"
description: "Define bias, variance, and mean squared error and understand how they decompose estimation error."
permalink: /mathematical-statistics/estimator-properties/bias-variance-and-mse/
sidebar: false
learning_resource: true
translation_pair: bias-variance-and-mse
---

<!-- ✅ Update continue-reading keys -->
<script>
  (function () {
    "use strict";
    try {
    localStorage.setItem(
      "esa_continue_ms_properties_last_lesson_v0",
      JSON.stringify({
        url: "/mathematical-statistics/estimator-properties/bias-variance-and-mse/",
        label: "Lesson 1 — Bias, Variance, and MSE",
        ts: Date.now()
      })
    );

    localStorage.setItem(
      "esa_continue_ms_last_block_v0",
      JSON.stringify({
        url: "/mathematical-statistics/estimator-properties/",
        label: "Block 4 — Estimator Properties",
        ts: Date.now()
      })
    );
    } catch (_) {
      // Denied or unavailable localStorage must not interrupt the lesson.
    }
  })();
</script>

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">Block 4</span>
        <span class="badge">Lesson 1</span>
        <span class="badge">Bias</span>
        <span class="badge">Variance</span>
      </div>

      <h1>1. Bias, Variance, and Mean Squared Error</h1>
      <p><a href="/ar/mathematical-statistics/estimator-properties/bias-variance-and-mse/" lang="ar" dir="rtl">اقرأ بالعربية: التحيز والتباين ومتوسط مربع الخطأ</a></p>

      <p class="lead">
        Estimator quality is measured by how far it deviates from the true parameter —
        systematically and randomly.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/estimator-properties/">Back to Block 4</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Error has two components: bias and variability.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Define bias, variance, and mean squared error (MSE),
      and derive the bias–variance decomposition.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Bias</h2>
  </div>

  <div class="card">
    Let \(\hat{\theta}\) be an estimator of \(\theta\).
  </div>

  <div class="card">
    The bias is defined as
    \[
    \text{Bias}(\hat{\theta})
    =
    \mathbb{E}[\hat{\theta}] - \theta.
    \]
  </div>

  <p class="muted-mini">
    Bias measures systematic deviation from the true parameter.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Variance</h2>
  </div>

  <div class="card">
    The variance of the estimator is
    \[
    \text{Var}(\hat{\theta})
    =
    \mathbb{E}\left[(\hat{\theta} - \mathbb{E}[\hat{\theta}])^2\right].
    \]
  </div>

  <p class="muted-mini">
    Variance measures random fluctuation due to sampling variability.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Mean Squared Error (MSE)</h2>
  </div>

  <div class="card">
    The mean squared error is defined as
    \[
    \text{MSE}(\hat{\theta})
    =
    \mathbb{E}\left[(\hat{\theta} - \theta)^2\right].
    \]
  </div>

  <p style="margin-top:.75rem;">
    MSE measures total estimation error.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Bias–Variance Decomposition</h2>
  </div>

  <div class="card">
    Expand:
    \[
    \hat{\theta} - \theta
    =
    (\hat{\theta} - \mathbb{E}[\hat{\theta}])
    +
    (\mathbb{E}[\hat{\theta}] - \theta).
    \]
  </div>

  <div class="card">
    Square both sides and take expectations. The cross term is zero, because the second bracket is a constant
    and the first bracket has expectation 0. This leaves:
    \[
    \text{MSE}(\hat{\theta})
    =
    \text{Var}(\hat{\theta})
    +
    \text{Bias}(\hat{\theta})^2.
    \]
  </div>

  <p class="muted-mini">
    Total error equals variance plus squared bias.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) Example: Normal variance estimator</h2>
  </div>

  <div class="card">
    The MLE of the variance is
    \[
    \hat{\sigma}^2_{\text{MLE}}
    =
    \frac{1}{n}\sum (X_i-\bar{X})^2.
    \]
  </div>

  <div class="card">
    It is biased:
    \[
    \mathbb{E}[\hat{\sigma}^2_{\text{MLE}}]
    =
    \frac{n-1}{n}\sigma^2.
    \]
    Dividing by n − 1 instead of n removes the bias and gives S².
  </div>

  <p>
    Removing the bias has a price. For normal data with n = 10 (all values in units of σ² and σ⁴):
  </p>

  <div class="table-wrap" tabindex="0" role="region" aria-label="Bias, variance and mean squared error of two variance estimators for n = 10">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>Two variance estimators</caption>
      <thead><tr><th scope="col">Divisor</th><th scope="col">Bias</th><th scope="col">Variance</th><th scope="col">MSE</th></tr></thead>
      <tbody>
        <tr><td>n − 1 = 9</td><td>0</td><td>0.222</td><td>0.222</td></tr>
        <tr><td>n = 10</td><td>−0.100</td><td>0.180</td><td>0.190</td></tr>
      </tbody>
    </table>
  </div>

  <p>
    The biased estimator has the smaller mean squared error: 0.180 + 0.100² = 0.190.
    <a href="/mathematical-statistics/estimator-properties/unbiasedness-and-bias-correction/">Lesson 2</a> has an interactive explorer for this trade-off.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) How to read an MSE</h2>
  </div>

  <div class="card">
    <strong>Units.</strong> The MSE is in squared units. Its square root, the RMSE, is in the units of the parameter. Above, √0.190 = 0.436, so the typical error is about 44% of σ².
  </div>

  <div class="card">
    <strong>It depends on the unknown parameter.</strong> Bias, variance and MSE are functions of θ. One estimator can be better for some values of θ and worse for others.
  </div>

  <div class="card">
    <strong>It is an average over samples.</strong> The MSE describes the method, not the error of the one estimate you have.
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Define bias formally</li>
        <li>Define variance formally</li>
        <li>Define mean squared error</li>
        <li>Derive the bias–variance decomposition</li>
      </ul>
    </div>
  </div>
</section>

<!-- ✅ Next + Previous navigation -->
<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next lesson</h2>
      <p style="margin:0;">
        We now examine unbiasedness more closely
        and study bias correction techniques.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/estimator-properties/unbiasedness-and-bias-correction/">
          Continue to Lesson 2 →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous block</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/maximum-likelihood-estimation/" style="color:#1a73e8; text-decoration:underline;">
            Block 3: Maximum Likelihood Estimation
          </a>
        </div>
      </div>
    </div>

  </div>
</section>