---
layout: default
title: "3. Invariance Property of MLE"
description: "Understand the invariance property of maximum likelihood estimators under transformations."
permalink: /mathematical-statistics/maximum-likelihood-estimation/invariance-property-of-mle/
sidebar: false
learning_resource: true
translation_pair: invariance-property-of-mle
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
        url: "/mathematical-statistics/maximum-likelihood-estimation/invariance-property-of-mle/",
        label: "Lesson 3 — Invariance Property of MLE",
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
        <span class="badge">Lesson 3</span>
        <span class="badge">Transformation</span>
        <span class="badge">Structure</span>
      </div>

      <h1>3. Invariance Property of MLE</h1>
      <p><a href="/ar/mathematical-statistics/maximum-likelihood-estimation/invariance-property-of-mle/" lang="ar" dir="rtl">اقرأ بالعربية: خاصية الثبات لتقدير الإمكان الأعظم</a></p>

      <p class="lead">
        If \(\hat{\theta}\) is the MLE of \(\theta\),
        then the MLE of a function \(g(\theta)\) is
        simply \(g(\hat{\theta})\).
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/maximum-likelihood-estimation/">Back to Block 3</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        MLE transforms naturally.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Understand and prove the invariance property of maximum likelihood estimators,
      and interpret why it holds.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Statement of the invariance property</h2>
  </div>

  <div class="card">
    Suppose \(\hat{\theta}\) maximizes \(L(\theta)\).
    For a function \(g(\theta)\), define
    \[
    \psi = g(\theta).
    \]
  </div>

  <div class="card">
    Then the MLE of \(\psi\) is
    \[
    \hat{\psi}
    =
    g(\hat{\theta}).
    \]
  </div>

  <p class="muted-mini">
    We do not need to re-maximize the likelihood in terms of \(\psi\).
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Why this works</h2>
  </div>

  <div class="card">
    <strong>One-to-one functions.</strong> If g is one-to-one, ψ is only a new name for θ. The likelihood of ψ = g(θ) is the likelihood of that θ,
    so the highest point is reached at the same place: ψ̂ = g(θ̂).
  </div>

  <div class="card">
    <strong>General functions.</strong> If several values of θ give the same ψ, “the likelihood of ψ” must first be defined.
    The induced likelihood takes the best of them:
    \[
    L^*(\psi) = \sup_{\theta:\, g(\theta)=\psi} L(\theta).
    \]
  </div>

  <div class="card">
    No value of the induced likelihood can exceed the overall maximum, and ψ̂ = g(θ̂) reaches it:
    \[
    L^*(\psi) \le L(\hat{\theta}) = L^*(g(\hat{\theta})).
    \]
    So g(θ̂) maximizes the induced likelihood.
  </div>

  <p class="muted-mini">
    Reference: Zehna, P. W. (1966). Invariance of maximum likelihood estimators. <em>Annals of Mathematical Statistics</em>, 37, 744.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Example: Bernoulli model</h2>
  </div>

  <div class="card">
    If \(X_i \sim \text{Bernoulli}(p)\),
    \[
    \hat{p} = \bar{X}.
    \]
  </div>

  <div class="card">
    Suppose we want the MLE of
    \[
    \psi = p(1-p).
    \]
  </div>

  <div class="card">
    By invariance:
    \[
    \hat{\psi}
    =
    \hat{p}(1-\hat{p})
    =
    \bar{X}(1-\bar{X}).
    \]
  </div>

  <p>
    This function is not one-to-one: p = 0.3 and p = 0.7 both give ψ = 0.21. With 7 successes in 10 trials, the likelihood is
    0.002224 at p = 0.7 and 0.000075 at p = 0.3. The induced likelihood of ψ = 0.21 is the larger value, and ψ̂ = 0.21 is the MLE.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Example: Normal variance</h2>
  </div>

  <div class="card">
    For \(X_i \sim N(\mu,\sigma^2)\),
    the MLE of \(\sigma^2\) is
    \[
    \hat{\sigma}^2
    =
    \frac{1}{n}\sum (X_i-\bar{X})^2.
    \]
  </div>

  <div class="card">
    The MLE of \(\sigma\) is therefore
    \[
    \hat{\sigma}
    =
    \sqrt{\hat{\sigma}^2}.
    \]
  </div>

  <p class="muted-mini">
    No additional maximization is required.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) What invariance does and does not give</h2>
  </div>

  <div class="grid grid-2">
    <div class="card"><h3>Practical importance</h3><p style="margin:0;">Estimates of derived parameters need no new maximization.</p></div>
    <div class="card"><h3>Unbiasedness is not preserved</h3><p style="margin:0;">For ψ = p(1 − p), the expected value of ψ̂ is (n − 1)/n times ψ. With n = 10 and p = 0.7 it is 0.189, not 0.21.</p></div>
    <div class="card"><h3>Posterior modes are not invariant</h3><p style="margin:0;">Changing the parameter of a density multiplies it by a Jacobian factor, which can move the peak. A likelihood has no such factor.</p></div>
    <div class="card"><h3>Method of moments</h3><p style="margin:0;">You can always plug an estimate into g, but the result depends on which moment you matched.</p></div>
  </div>

  <p>
    An example for the last point: for exponential data 1, 2, 6 the first moment gives the rate 1/3 = 0.333,
    and the second moment gives √(2/13.67) = 0.383. The MLE is 0.333, and the MLE of the mean is always one over the MLE of the rate.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>State the invariance property</li>
        <li>Understand why it holds</li>
        <li>Apply invariance in simple models</li>
        <li>Recognize its structural importance</li>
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
        We now study when MLE exists and whether it is unique.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/maximum-likelihood-estimation/existence-and-uniqueness/">
          Continue to Lesson 4 →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/maximum-likelihood-estimation/finding-mle-by-optimization/" style="color:#1a73e8; text-decoration:underline;">
            Lesson 2: Finding MLE by Optimization
          </a>
        </div>
      </div>
    </div>

  </div>
</section>