---
layout: default
title: "3. Consistency (Basic Idea)"
description: "Define consistency and understand why convergence to the true parameter is essential in large samples."
permalink: /mathematical-statistics/estimator-properties/consistency-basic-idea/
sidebar: false
learning_resource: true
translation_pair: consistency-basic-idea
---

<!-- ✅ Update continue-reading keys -->
<script>
  (function () {
    "use strict";
    try {
    localStorage.setItem(
      "esa_continue_ms_properties_last_lesson_v0",
      JSON.stringify({
        url: "/mathematical-statistics/estimator-properties/consistency-basic-idea/",
        label: "Lesson 3 — Consistency (Basic Idea)",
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
        <span class="badge">Lesson 3</span>
        <span class="badge">Consistency</span>
        <span class="badge">Large Sample</span>
      </div>

      <h1>3. Consistency (Basic Idea)</h1>
      <p><a href="/ar/mathematical-statistics/estimator-properties/consistency-basic-idea/" lang="ar" dir="rtl">اقرأ بالعربية: الاتساق (الفكرة الأساسية)</a></p>

      <p class="lead">
        An estimator is consistent if it converges to the true parameter
        as sample size increases.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/estimator-properties/">Back to Block 4</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Consistency is about long-run correctness.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Define consistency formally and understand its intuitive meaning
      in terms of large-sample behavior.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Informal definition</h2>
  </div>

  <div class="card">
    As sample size \(n\) increases,
    the estimator \(\hat{\theta}_n\) should get closer
    to the true parameter \(\theta\).
  </div>

  <p class="muted-mini">
    “Closer” is meant in probability. A single larger sample can still give a worse estimate.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Formal definition (convergence in probability)</h2>
  </div>

  <div class="card">
    An estimator \(\hat{\theta}_n\) is consistent if
    \[
    \hat{\theta}_n \xrightarrow{P} \theta.
    \]
  </div>

  <div class="card">
    That is,
    \[
    \forall \varepsilon > 0,
    \quad
    \Pr\left(|\hat{\theta}_n - \theta| > \varepsilon\right)
    \to 0
    \quad \text{as } n \to \infty.
    \]
  </div>

  <p class="muted-mini">
    The probability of large error vanishes as the sample grows.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Example: Sample mean</h2>
  </div>

  <div class="card">
    By the Law of Large Numbers,
    \[
    \bar{X} \xrightarrow{P} \mu.
    \]
  </div>

  <p class="muted-mini">
    For IID data a finite mean is enough. For Cauchy data, which have no mean, the sample mean is not consistent for anything.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Bias and consistency are different properties</h2>
  </div>

  <div class="grid grid-2">
    <div class="card"><h3>Unbiased but inconsistent</h3><p style="margin:0;">Use only the first observation to estimate μ. It is unbiased, but its variance is σ² for every n.</p></div>
    <div class="card"><h3>Biased but consistent</h3><p style="margin:0;">The variance estimator with divisor n has bias −σ²/n, which vanishes as n grows.</p></div>
  </div>

  <p class="muted-mini">
    Unbiasedness is a statement about one fixed n. Consistency is a statement about the limit.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) A sufficient condition</h2>
  </div>

  <div class="card">
    By Markov’s inequality applied to the squared error,
    \[
    \Pr(|\hat{\theta}_n-\theta|>\varepsilon)
    \le
    \frac{\text{MSE}(\hat{\theta}_n)}{\varepsilon^2}.
    \]
  </div>

  <p>
    So if the bias and the variance both go to 0, the estimator is consistent.
  </p>

  <p>
    Example: normal data with σ = 1, n = 1,000 and ε = 0.1. The MSE of the sample mean is 0.001, so the bound is 0.1.
    The exact probability is 0.0016. The bound is crude, but it goes to 0.
  </p>

  <p class="muted-mini">
    Vanishing bias and variance are sufficient. The next section shows that they are not necessary.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) The condition is not necessary</h2>
  </div>

  <div class="card">
    Suppose an estimator equals the true value θ with probability 1 − 1/n, and θ + n with probability 1/n.
  </div>

  <div class="card">
    <ul class="bullets">
      <li>The probability of any error is 1/n, which goes to 0. The estimator is <strong>consistent</strong>.</li>
      <li>Its bias is n · (1/n) = 1 for every n.</li>
      <li>Its variance is n − 1, which grows without limit.</li>
    </ul>
  </div>

  <p>
    Consistency says that large errors become rare. It does not say that they become small. Mean squared error reacts to rare huge errors, and consistency does not.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Define consistency formally</li>
        <li>Understand convergence in probability</li>
        <li>Recognize difference between unbiasedness and consistency</li>
        <li>Prepare for efficiency comparison</li>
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
        We now compare estimators using variance and MSE,
        and introduce the concept of efficiency.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/estimator-properties/efficiency-and-comparing-estimators/">
          Continue to Lesson 4 →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/estimator-properties/unbiasedness-and-bias-correction/" style="color:#1a73e8; text-decoration:underline;">
            Lesson 2: Unbiasedness and Bias Correction
          </a>
        </div>
      </div>
    </div>

  </div>
</section>