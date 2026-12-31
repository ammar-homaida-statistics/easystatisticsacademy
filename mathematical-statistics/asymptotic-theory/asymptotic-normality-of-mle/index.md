---
layout: default
title: "3. Asymptotic Normality of MLE"
description: "Understand the asymptotic normal distribution of the maximum likelihood estimator and its role in inference."
permalink: /mathematical-statistics/asymptotic-theory/asymptotic-normality-of-mle/
sidebar: false
learning_resource: true
translation_pair: asymptotic-normality-of-mle
---

<!-- Continue-reading tracking -->
<script>
(function(){
  "use strict";
  try {
  localStorage.setItem(
    "esa_continue_ms_asymptotics_last_lesson_v0",
    JSON.stringify({
      url:"/mathematical-statistics/asymptotic-theory/asymptotic-normality-of-mle/",
      label:"Lesson 3 — Asymptotic Normality of MLE",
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
        <span class="badge">Lesson 3</span>
        <span class="badge">MLE</span>
        <span class="badge">Normal Approximation</span>
      </div>

      <h1>3. Asymptotic Normality of the MLE</h1>
      <p><a href="/ar/mathematical-statistics/asymptotic-theory/asymptotic-normality-of-mle/" lang="ar" dir="rtl">اقرأ بالعربية: التقارب الطبيعي لمقدِّر الإمكان الأعظم</a></p>

      <p class="lead">
        Under regularity conditions, the maximum likelihood estimator
        becomes approximately normally distributed as sample size grows.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/asymptotic-theory/">Back to Block 6</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        This result enables standard errors, confidence intervals, and Wald tests.
      </p>

    </div>
  </div>
</section>

<section class="section">
<div class="section-head">
<h2>Learning objective</h2>
<p>
Understand the asymptotic distribution of the MLE and why it becomes approximately normal for large samples.
</p>
</div>
</section>

<section class="section">
<div class="section-head">
<h2>1) Main asymptotic result</h2>
</div>

<div class="card">

Under regularity conditions,

\[
\sqrt{n}(\hat{\theta}-\theta)
\xrightarrow{d}
\mathcal{N}(0,I_1(\theta)^{-1})
\]

</div>

<p style="margin-top:.75rem;">
Equivalently,

\[
\hat{\theta}
\approx
\mathcal{N}
\left(
\theta,
\frac{1}{n I_1(\theta)}
\right)
\]

for large sample sizes.
</p>

<p class="muted-mini">
The variance depends on Fisher information.
</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) Intuition behind the result</h2>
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
    Both terms matter. The curvature sets the scale of the error, and the random slope moves the maximum away from the true value.
    Without the slope term the parabola would always peak exactly at θ₀, and the estimator would have no error at all.
  </p>

  <p class="muted-mini">
    Random slope divided by curvature gives the estimation error.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) From the score to the normal limit</h2>
  </div>

  <div class="card">
    <strong>Step 1.</strong> At an interior maximum the score is zero. A Taylor expansion around the true value gives
    \[
    0 = U(\hat{\theta})
    \approx
    U(\theta_0)
    +
    U'(\theta_0)(\hat{\theta}-\theta_0).
    \]
  </div>

  <div class="card">
    <strong>Step 2.</strong> Solve for the error and rescale:
    \[
    \sqrt{n}(\hat{\theta}-\theta_0)
    \approx
    \frac{U(\theta_0)/\sqrt{n}}{-U'(\theta_0)/n}.
    \]
  </div>

  <div class="card">
    <strong>Step 3.</strong> The numerator is a scaled sum of independent terms with mean 0 and variance I₁(θ₀). By the central limit theorem
    \[
    U(\theta_0)/\sqrt{n}
    \xrightarrow{d}
    N(0, I_1(\theta_0)).
    \]
  </div>

  <div class="card">
    <strong>Step 4.</strong> The denominator is an average. By the law of large numbers
    \[
    -U'(\theta_0)/n
    \xrightarrow{p}
    I_1(\theta_0).
    \]
  </div>

  <p>
    <strong>Step 5.</strong> Slutsky’s theorem combines the two. The limit is normal with variance I₁/I₁² = 1/I₁.
    This is a sketch: a full proof must also show that the MLE is consistent and that the remainder of the expansion vanishes.
    The regularity conditions are needed for both points. They are also used in the steps above: they give the score its mean 0 and its variance I₁ in step 3, and the limit I₁ of the averaged curvature in step 4.
  </p>

  <p class="muted-mini">
    Slutsky’s theorem is stated in the <a href="/mathematical-statistics/asymptotic-theory/slutsky-theorem-and-continuous-mapping/">next lesson</a>.
  </p>
</section>

<section class="section">
<div class="section-head">
<h2>4) Practical interpretation</h2>
</div>

<div class="grid grid-2">

<div class="card">
<h3>Large samples</h3>
<p style="margin:0;">
MLE behaves approximately normally.
</p>
</div>

<div class="card">
<h3>Variance estimate</h3>
<p style="margin:0;">
In practice, replace θ by its estimate, or use the observed information.
</p>
</div>

<div class="card">
<h3>Confidence intervals</h3>
<p style="margin:0;">
Normal approximation allows interval construction.
</p>
</div>

<div class="card">
<h3>Hypothesis tests</h3>
<p style="margin:0;">
Wald statistics rely on this result.
</p>
</div>

</div>

</section>

<section class="section">
<div class="section-head">
<h2>5) Example: Normal mean</h2>
</div>

<div class="card">

For \(X_i \sim N(\mu,\sigma^2)\)

\[
\hat{\mu} = \bar{X}
\]

</div>

<div class="card">

\[
\sqrt{n}(\bar{X}-\mu)
\xrightarrow{d}
N(0,\sigma^2)
\]

</div>

<p class="muted-mini">
This result is exact for the normal model.
</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>6) Example: how large must n be?</h2>
  </div>

  <div class="card">
    For exponential data with rate λ, the MLE is
    \[
    \hat{\lambda} = 1/\bar{X},
    \qquad
    I_1(\lambda)=1/\lambda^2.
    \]
    So the theorem says that n·Var is close to λ² for large n.
  </div>

  <p>
    Here the exact values are known: the mean of the estimator is nλ/(n − 1), and its variance is n²λ²/((n − 1)²(n − 2)) for n above 2.
  </p>

  <div class="table-wrap" tabindex="0" role="region" aria-label="Exact mean and scaled variance of the exponential rate estimator">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>MLE of the exponential rate</caption>
      <thead><tr><th scope="col">n</th><th scope="col">Mean / λ</th><th scope="col">n · Var / λ²</th></tr></thead>
      <tbody>
        <tr><td>10</td><td>1.111</td><td>1.543</td></tr>
        <tr><td>50</td><td>1.020</td><td>1.085</td></tr>
        <tr><td>200</td><td>1.005</td><td>1.020</td></tr>
      </tbody>
    </table>
  </div>

  <p>
    With n = 10 the true variance is 54% above the asymptotic value, and the estimator is 11% too large on average. With n = 200 both differences are 2% or less.
  </p>

  <p class="muted-mini">
    The theorem is a limit statement. It does not say which sample size is large enough.
  </p>

</section>

<section class="section section-slim">

<div class="callout">
<div class="callout-copy">

<h2>Outcome of this lesson</h2>

<ul class="bullets">
<li>Understand asymptotic normality of MLE</li>
<li>See the connection between Fisher information and variance</li>
<li>Understand the role of Taylor expansion and CLT</li>
<li>Prepare for transformation tools such as Slutsky and the delta method</li>
</ul>

</div>
</div>

</section>

<section class="section section-slim">

<div class="callout">

<div class="callout-copy">

<h2>Next lesson</h2>

<p style="margin:0;">
We now introduce Slutsky’s theorem and the continuous mapping theorem,
which allow combining and transforming asymptotic results.
</p>

<div class="pill-row" style="margin-top:1rem;">
<a class="btn" href="/mathematical-statistics/asymptotic-theory/slutsky-theorem-and-continuous-mapping/">
Continue to Lesson 4 →
</a>
</div>

</div>

<div class="callout-side">

<div class="mini" style="border-left:4px solid #1a73e8;padding-left:12px;">

<div class="mini-title" style="color:#1a73e8;">
Previous lesson
</div>

<div class="mini-body">
<a href="/mathematical-statistics/asymptotic-theory/consistency-of-mle-idea/" style="color:#1a73e8;text-decoration:underline;">
Lesson 2: Consistency of MLE
</a>
</div>

</div>

</div>

</div>

</section>