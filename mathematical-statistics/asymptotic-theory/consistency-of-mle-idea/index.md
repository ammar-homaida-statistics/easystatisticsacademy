---
layout: default
title: "2. Consistency of MLE (Idea)"
description: "Understand why the maximum likelihood estimator converges to the true parameter under regularity conditions."
permalink: /mathematical-statistics/asymptotic-theory/consistency-of-mle-idea/
sidebar: false
learning_resource: true
translation_pair: consistency-of-mle-idea
---

<!-- Continue-reading tracking -->
<script>
(function(){
  "use strict";
  try {
  localStorage.setItem(
    "esa_continue_ms_asymptotics_last_lesson_v0",
    JSON.stringify({
      url:"/mathematical-statistics/asymptotic-theory/consistency-of-mle-idea/",
      label:"Lesson 2 — Consistency of MLE",
      ts:Date.now()
    })
  );

  localStorage.setItem(
    "esa_continue_ms_last_block_v0",
    JSON.stringify({
      url:"/mathematical-statistics/asymptotic-theory/",
      label:"Block 6 — Asymptotic Theory",
      ts:Date.now()
    })
  );

  } catch (_) {
    // Storage failure must not hide or interrupt lesson content.
  }
})();
</script>

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">Block 6</span>
        <span class="badge">Lesson 2</span>
        <span class="badge">Consistency</span>
        <span class="badge">MLE</span>
      </div>

      <h1>2. Consistency of the Maximum Likelihood Estimator</h1>
      <p><a href="/ar/mathematical-statistics/asymptotic-theory/consistency-of-mle-idea/" lang="ar" dir="rtl">اقرأ بالعربية: اتساق مقدِّر الإمكان الأعظم (الفكرة)</a></p>

      <p class="lead">
        A consistent estimator approaches the true parameter value
        as the sample size grows.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/asymptotic-theory/">Back to Block 6</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Under regularity conditions, the MLE is consistent.
      </p>

    </div>
  </div>
</section>

<section class="section">
<div class="section-head">
<h2>Learning objective</h2>
<p>
Understand why maximizing likelihood tends to recover the true parameter
when sample size becomes large.
</p>
</div>
</section>

<section class="section">
<div class="section-head">
<h2>1) Definition of consistency</h2>
</div>

<div class="card">

An estimator \(\hat{\theta}_n\) is consistent for \(\theta\) if

\[
\hat{\theta}_n \xrightarrow{p} \theta.
\]

</div>

<p style="margin-top:.75rem;">
This means the estimator converges in probability to the true parameter.
</p>

<p class="muted-mini">
Large samples lead to increasingly accurate estimates.
</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) Why likelihood identifies the true parameter</h2>
  </div>

  <div class="card">
    Let θ₀ be the true value, and take expectations under it. The expected log-likelihood
    \[
    M(\theta) = E_{\theta_0}[\log f(X;\theta)]
    \]
    is maximized at θ₀.
  </div>

  <div class="card">
    The reason is Jensen’s inequality, because the logarithm is concave:
    \[
    M(\theta)-M(\theta_0)
    \le
    \log E_{\theta_0}\!\left[\frac{f(X;\theta)}{f(X;\theta_0)}\right]
    \le 0.
    \]
  </div>

  <p>
    Equality holds only if both parameter values give the same distribution. So θ₀ is the <strong>only</strong> maximizer when the model is
    <a href="/mathematical-statistics/statistical-models/parameter-space-and-identifiability/">identifiable</a>.
  </p>

  <p class="muted-mini">
    The difference M(θ₀) − M(θ) is the Kullback–Leibler divergence.
  </p>
</section>

<section class="section">
<div class="section-head">
<h2>3) Role of the Law of Large Numbers</h2>
</div>

<div class="card">

The sample log-likelihood is

\[
\ell_n(\theta)
=
\sum_{i=1}^{n} \log f(X_i;\theta).
\]

</div>

<div class="card">

For each fixed θ, the Law of Large Numbers gives

\[
\frac{1}{n}\ell_n(\theta)
\xrightarrow{p}
M(\theta).
\]

</div>

<p class="muted-mini">
The empirical log-likelihood approaches its expectation.
</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) Why the MLE converges, and what else is needed</h2>
  </div>

  <p>
    The sample curve approaches M, and M peaks at the true value. It is tempting to conclude that the peak of the sample curve must approach θ₀. Convergence at each single θ is not enough for that: the curve could still have a high peak somewhere else that moves with n.
  </p>

  <div class="grid grid-2">
    <div class="card"><h3>Identifiability</h3><p style="margin:0;">Different parameter values give different distributions.</p></div>
    <div class="card"><h3>Uniform convergence</h3><p style="margin:0;">The largest gap between the sample curve and M over all θ goes to zero. A compact parameter space, a continuous log-density and an integrable bound on it are enough.</p></div>
    <div class="card"><h3>Separated maximum</h3><p style="margin:0;">Away from θ₀, M stays clearly below its maximum.</p></div>
    <div class="card"><h3>Fixed number of parameters</h3><p style="margin:0;">The number of unknowns does not grow with the sample.</p></div>
  </div>

  <p>
    Under these conditions the MLE converges in probability to θ₀. Wald (1949) proved consistency under weaker conditions.
  </p>

  <p class="muted-mini">
    Reference: Wald, A. (1949). Note on the consistency of the maximum likelihood estimate. <em>Annals of Mathematical Statistics</em>, 20, 595–601.
  </p>
</section>

<section class="section">
<div class="section-head">
<h2>5) Example: Normal mean</h2>
</div>

<div class="card">

For \(X_i \sim N(\mu,\sigma^2)\),

\[
\hat{\mu} = \bar{X}.
\]

</div>

<p>
By the Law of Large Numbers,

\[
\bar{X} \xrightarrow{p} \mu.
\]

</p>

<p class="muted-mini">
Thus the MLE of the mean is consistent.
</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>6) When the MLE is not consistent</h2>
  </div>

  <div class="card">
    Measure each of m people twice. Person i has an own mean μᵢ, and all measurements share the variance σ². The MLE of the variance is
    \[
    \hat{\sigma}^2
    =
    \frac{1}{4m}\sum_{i=1}^{m}(X_{i1}-X_{i2})^2.
    \]
  </div>

  <div class="card">
    Each squared difference has expectation 2σ², so
    \[
    \hat{\sigma}^2 \xrightarrow{p} \frac{\sigma^2}{2}.
    \]
  </div>

  <p>
    More people do not help, because every new person brings a new unknown mean. The estimator stays at half the true variance. Here dividing by 2m instead of 4m repairs it.
  </p>

  <p class="muted-mini">
    Reference: Neyman, J., &amp; Scott, E. L. (1948). Consistent estimates based on partially consistent observations. <em>Econometrica</em>, 16(1), 1–32.
  </p>
</section>

<section class="section section-slim">

<div class="callout">
<div class="callout-copy">

<h2>Outcome of this lesson</h2>

<ul class="bullets">
<li>Define estimator consistency</li>
<li>Understand why MLE is consistent</li>
<li>See the role of the Law of Large Numbers</li>
<li>Connect likelihood maximization to truth recovery</li>
</ul>

</div>
</div>

</section>

<!-- Navigation -->

<section class="section section-slim">

<div class="callout">

<div class="callout-copy">

<h2>Next lesson</h2>

<p style="margin:0;">
We now derive the central asymptotic result:
the maximum likelihood estimator is asymptotically normal.
</p>

<div class="pill-row" style="margin-top:1rem;">
<a class="btn" href="/mathematical-statistics/asymptotic-theory/asymptotic-normality-of-mle/">
Continue to Lesson 3 →
</a>
</div>

</div>

<div class="callout-side">

<div class="mini" style="border-left:4px solid #1a73e8;padding-left:12px;">

<div class="mini-title" style="color:#1a73e8;">
Previous lesson
</div>

<div class="mini-body">
<a href="/mathematical-statistics/asymptotic-theory/modes-of-convergence-review/" style="color:#1a73e8;text-decoration:underline;">
Lesson 1: Modes of Convergence
</a>
</div>

</div>

</div>

</div>

</section>