---
layout: default
title: "4. Efficiency and Comparing Estimators"
description: "Compare estimators using variance and MSE and introduce the idea of efficiency."
permalink: /mathematical-statistics/estimator-properties/efficiency-and-comparing-estimators/
sidebar: false
learning_resource: true
translation_pair: efficiency-and-comparing-estimators
---

<!-- ✅ Update continue-reading keys -->
<script>
  (function () {
    "use strict";
    try {
    localStorage.setItem(
      "esa_continue_ms_properties_last_lesson_v0",
      JSON.stringify({
        url: "/mathematical-statistics/estimator-properties/efficiency-and-comparing-estimators/",
        label: "Lesson 4 — Efficiency and Comparing Estimators",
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
        <span class="badge">Lesson 4</span>
        <span class="badge">Efficiency</span>
        <span class="badge">Comparison</span>
      </div>

      <h1>4. Efficiency and Comparing Estimators</h1>
      <p><a href="/ar/mathematical-statistics/estimator-properties/efficiency-and-comparing-estimators/" lang="ar" dir="rtl">اقرأ بالعربية: الكفاءة ومقارنة المقدِّرات</a></p>

      <p class="lead">
        When multiple estimators exist for the same parameter,
        we need principled criteria to decide which one is better.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/estimator-properties/">Back to Block 4</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Smaller variance means greater precision. A smaller MSE means a smaller average squared error, bias included.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Compare estimators using variance and MSE,
      and define the concept of relative efficiency.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Comparing unbiased estimators</h2>
  </div>

  <div class="card">
    Suppose \(\hat{\theta}_1\) and \(\hat{\theta}_2\) are unbiased.
  </div>

  <div class="card">
    We prefer the estimator with smaller variance:
    \[
    \text{Var}(\hat{\theta}_1) < \text{Var}(\hat{\theta}_2).
    \]
  </div>

  <p class="muted-mini">
    Among unbiased estimators, lower variance means greater precision.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Comparing general estimators</h2>
  </div>

  <div class="card">
    In general, we compare mean squared error:
    \[
    \text{MSE}(\hat{\theta})
    =
    \text{Var}(\hat{\theta})
    +
    \text{Bias}(\hat{\theta})^2.
    \]
  </div>

  <p>
    The MSE usually depends on the unknown parameter, so there is often no overall winner. Compare the sample mean X̄ with the shrunken estimator 0.8 X̄ for normal data with σ = 1 and n = 10:
  </p>

  <div class="table-wrap" tabindex="0" role="region" aria-label="Mean squared error of the sample mean and a shrunken mean for four true means">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>MSE = 0.064 + 0.04 μ² for 0.8 X̄</caption>
      <thead><tr><th scope="col">True μ</th><th scope="col">MSE of X̄</th><th scope="col">MSE of 0.8 X̄</th></tr></thead>
      <tbody>
        <tr><td>0</td><td>0.100</td><td>0.064</td></tr>
        <tr><td>0.5</td><td>0.100</td><td>0.074</td></tr>
        <tr><td>1</td><td>0.100</td><td>0.104</td></tr>
        <tr><td>2</td><td>0.100</td><td>0.224</td></tr>
      </tbody>
    </table>
  </div>

  <p>
    Shrinking toward 0 helps when |μ| is below 0.95 and hurts above that.
  </p>

  <p class="muted-mini">
    This is the idea behind shrinkage estimators: they pay off when the target is a good guess.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Relative efficiency</h2>
  </div>

  <div class="card">
    The relative efficiency of \(\hat{\theta}_1\) to \(\hat{\theta}_2\) is
    \[
    \text{Eff}(\hat{\theta}_1, \hat{\theta}_2)
    =
    \frac{\text{Var}(\hat{\theta}_2)}{\text{Var}(\hat{\theta}_1)}.
    \]
  </div>

  <p class="muted-mini">
    If this ratio is greater than 1, the first estimator is more efficient.
    The definition is meant for unbiased estimators. For biased ones, compare the MSE.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Example: Mean vs single observation</h2>
  </div>

  <div class="card">
    For IID data with variance \(\sigma^2\):
    \[
    \text{Var}(\bar{X})
    =
    \frac{\sigma^2}{n}.
    \]
  </div>

  <div class="card">
    For a single observation:
    \[
    \text{Var}(X_1) = \sigma^2.
    \]
  </div>

  <p class="muted-mini">
    The relative efficiency is n: one observation wastes the information in the other n − 1.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) Finite-sample vs asymptotic efficiency</h2>
  </div>

  <div class="grid grid-2">
    <div class="card"><h3>Finite-sample</h3><p style="margin:0;">Compare the exact variances at the given n.</p></div>
    <div class="card"><h3>Asymptotic</h3><p style="margin:0;">Compare the variances of the limiting distributions of √n (estimator − θ).</p></div>
  </div>

  <p>
    The scaling by √n is essential. The unscaled variances of two consistent estimators usually both go to 0, and comparing 0 with 0 says nothing.
  </p>

  <div class="card">
    For the sample median, with f the density at the center θ,
    \[
    \sqrt{n}(\text{median}-\theta)
    \xrightarrow{d}
    N\left(0,\frac{1}{4f(\theta)^2}\right).
    \]
  </div>

  <div class="table-wrap" tabindex="0" role="region" aria-label="Asymptotic variance of mean and median for two distributions with variance 1">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>Asymptotic variances after scaling by √n</caption>
      <thead><tr><th scope="col">Data (σ² = 1)</th><th scope="col">Mean</th><th scope="col">Median</th><th scope="col">Efficiency of the median</th></tr></thead>
      <tbody>
        <tr><td>Normal</td><td>1</td><td>1.571</td><td>0.637</td></tr>
        <tr><td>Laplace</td><td>1</td><td>0.5</td><td>2</td></tr>
      </tbody>
    </table>
  </div>

  <p>
    For normal data the median needs about 57% more observations than the mean for the same precision. For Laplace data it needs only half as many.
  </p>

  <p class="muted-mini">
    Efficiency is a property of an estimator and a model together.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) Is there a best possible value?</h2>
  </div>

  <div class="card">
    For unbiased estimators in a regular model, no variance can be below the Cramér–Rao bound:
    \[
    \text{Var}(\hat{\theta})
    \ge
    \frac{1}{n I_1(\theta)}.
    \]
  </div>

  <p>
    For the mean of normal data the bound is σ²/n. The sample mean reaches it, so no unbiased estimator is better.
    The proof is in <a href="/mathematical-statistics/fisher-information-and-efficiency/cramer-rao-lower-bound/">Block 5: Cramér–Rao Lower Bound</a>.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Compare unbiased estimators via variance</li>
        <li>Compare general estimators via MSE</li>
        <li>Define relative efficiency</li>
        <li>Prepare for information-based efficiency bounds</li>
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
        We now preview sufficiency and how some statistics
        preserve all information about the parameter.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/estimator-properties/sufficiency-preview/">
          Continue to Lesson 5 →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/estimator-properties/consistency-basic-idea/" style="color:#1a73e8; text-decoration:underline;">
            Lesson 3: Consistency
          </a>
        </div>
      </div>
    </div>

  </div>
</section>