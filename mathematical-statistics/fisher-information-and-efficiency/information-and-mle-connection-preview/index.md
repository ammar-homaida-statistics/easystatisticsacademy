---
layout: default
title: "5. Information and MLE Connection (Preview)"
description: "Preview how Fisher information determines the asymptotic variance of the maximum likelihood estimator."
permalink: /mathematical-statistics/fisher-information-and-efficiency/information-and-mle-connection-preview/
sidebar: false
learning_resource: true
translation_pair: information-and-mle-connection-preview
---

<!-- ✅ Update continue-reading keys -->
<script>
  (function () {

    try {
      localStorage.setItem(
        "esa_continue_ms_information_last_lesson_v0",
        JSON.stringify({
          url: "/mathematical-statistics/fisher-information-and-efficiency/information-and-mle-connection-preview/",
          label: "Lesson 5 — Information and MLE Connection",
          ts: Date.now()
        })
      );

      localStorage.setItem(
        "esa_continue_ms_last_block_v0",
        JSON.stringify({
          url: "/mathematical-statistics/fisher-information-and-efficiency/",
          label: "Block 5 — Fisher Information & Efficiency",
          ts: Date.now()
        })
      );
    } catch (_) {
      // Saving progress is optional; the lesson works without storage.
    }

  })();
</script>

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">Block 5</span>
        <span class="badge">Lesson 5</span>
        <span class="badge">MLE</span>
        <span class="badge">Asymptotics</span>
      </div>

      <h1>5. Information and MLE Connection (Preview)</h1>
      <p><a href="/ar/mathematical-statistics/fisher-information-and-efficiency/information-and-mle-connection-preview/" lang="ar" dir="rtl">اقرأ بالعربية: المعلومات ومقدِّر الإمكان الأعظم (تمهيد)</a></p>

      <p class="lead">
        Under regularity conditions, the maximum likelihood estimator
        is approximately normal with variance determined by Fisher information.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/fisher-information-and-efficiency/">Back to Block 5</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Information determines asymptotic precision.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Understand how Fisher information governs the large-sample
      distribution and variance of the maximum likelihood estimator.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Key asymptotic result (informal statement)</h2>
  </div>

  <div class="card">
    Under regularity conditions and IID sampling,
    \[
    \sqrt{n}(\hat{\theta}_{MLE}-\theta)
    \xrightarrow{d}
    \mathcal{N}\left(0,\frac{1}{I_1(\theta)}\right).
    \]
  </div>

  <div class="card">
    Equivalently,
    \[
    \hat{\theta}_{MLE}
    \approx
    \mathcal{N}\left(
    \theta,
    \frac{1}{n I_1(\theta)}
    \right)
    \quad \text{for large } n.
    \]
  </div>

  <p class="muted-mini">
    The asymptotic variance equals the inverse of total information.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Why information appears</h2>
  </div>

  <div class="card">
    Write δ = θ − θ₀ for the distance from the true value. A second-order expansion of the log-likelihood gives
    \[
    \ell(\theta_0+\delta)
    \approx
    \ell(\theta_0)
    +
    U(\theta_0)\,\delta
    -
    \frac{n I_1(\theta_0)}{2}\,\delta^2.
    \]
  </div>

  <div class="card">
    The slope at the true value is the score U(θ₀). It is random, with mean 0 and variance n I₁(θ₀).
    The parabola has its maximum at
    \[
    \hat{\theta}-\theta_0
    \approx
    \frac{U(\theta_0)}{n I_1(\theta_0)}.
    \]
  </div>

  <p>
    Dividing by the information turns the variance n I₁ of the score into the variance 1/(n I₁) of the estimator.
  </p>

  <p class="muted-mini">
    Sharper peak → smaller variance. The random slope is what makes the estimate vary.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Connection to CRLB</h2>
  </div>

  <div class="card">
    Recall the CRLB for unbiased estimators:
    \[
    \text{Var}(\hat{\theta})
    \ge
    \frac{1}{n I_1(\theta)}.
    \]
  </div>

  <p>
    The variance of the limiting normal distribution equals this lower bound.
    For a finite sample the MLE can be biased, and then this form of the bound does not apply to it.
  </p>

  <p class="muted-mini">
    The MLE is asymptotically efficient.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Interpretation</h2>
  </div>

  <div class="grid grid-2">

    <div class="card">
      <h3>Finite sample</h3>
      <p style="margin:0;">
        MLE may not achieve CRLB exactly.
      </p>
    </div>

    <div class="card">
      <h3>Large sample</h3>
      <p style="margin:0;">
        The limiting distribution has the variance given by the bound.
      </p>
    </div>

    <div class="card">
      <h3>Information controls precision</h3>
      <p style="margin:0;">
        Larger information → a narrower limiting distribution. This does not make the normal approximation more accurate. In 100 Bernoulli trials, p = 0.01 has far more information per trial than p = 0.5 (101 against 4). Yet the interval p̂ ± 1.96 SE covers p in only 63.3% of samples, against 94.3% for p = 0.5.
      </p>
    </div>

    <div class="card">
      <h3>Regularity matters</h3>
      <p style="margin:0;">
        Without assumptions, asymptotic normality can fail.
      </p>
    </div>

  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) Example: Normal mean (known variance)</h2>
  </div>

  <div class="card">
    For \(X_i \sim \mathcal{N}(\mu,\sigma^2)\),
    the MLE is
    \[
    \hat{\mu} = \bar{X}.
    \]
  </div>

  <div class="card">
    Fisher information:
    \[
    I_1(\mu) = \frac{1}{\sigma^2}.
    \]
  </div>

  <div class="card">
    Asymptotic variance:
    \[
    \frac{1}{n I_1(\mu)}
    =
    \frac{\sigma^2}{n}.
    \]
  </div>

  <p class="muted-mini">
    In this model, the result is exact—not only asymptotic.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>See the asymptotic normality of MLE (informally)</li>
        <li>Understand variance ≈ 1/(nI₁)</li>
        <li>Connect Fisher information to precision</li>
        <li>Prepare for formal asymptotic theory</li>
      </ul>
    </div>
  </div>
</section>

<!-- ✅ Transition to next block -->
<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next block</h2>
      <p style="margin:0;">
        We now formalize large-sample theory:
        convergence concepts, consistency, and asymptotic normality.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/asymptotic-theory/">
          Continue to Block 6 — Asymptotic Theory →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/fisher-information-and-efficiency/information-additivity-and-iid/" style="color:#1a73e8; text-decoration:underline;">
            Lesson 4: Information Additivity and IID
          </a>
        </div>
      </div>
    </div>

  </div>
</section>