---
layout: default
title: "4. Existence and Uniqueness of the MLE"
description: "Understand when the maximum likelihood estimator exists, is unique, or may fail."
permalink: /mathematical-statistics/maximum-likelihood-estimation/existence-and-uniqueness/
sidebar: false
learning_resource: true
translation_pair: existence-and-uniqueness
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
        url: "/mathematical-statistics/maximum-likelihood-estimation/existence-and-uniqueness/",
        label: "Lesson 4 — Existence and Uniqueness",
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
        <span class="badge">Lesson 4</span>
        <span class="badge">Concavity</span>
        <span class="badge">Pathologies</span>
      </div>

      <h1>4. Existence and Uniqueness of the MLE</h1>
      <p><a href="/ar/mathematical-statistics/maximum-likelihood-estimation/existence-and-uniqueness/" lang="ar" dir="rtl">اقرأ بالعربية: وجود تقدير الإمكان الأعظم ووحدانيته</a></p>

      <p class="lead">
        The maximum likelihood estimator does not always exist —
        and when it exists, it may not be unique.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/maximum-likelihood-estimation/">Back to Block 3</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Optimization requires structure.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Understand conditions under which the MLE exists,
      when it is unique, and common situations where it fails.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) When does the MLE exist?</h2>
  </div>

  <div class="card">
    The MLE exists if the likelihood reaches its largest value at some point of the parameter space Θ.
    That point may lie on the boundary, as long as the boundary belongs to Θ.
  </div>

  <div class="card">
    <strong>A sufficient condition:</strong> if Θ is closed and bounded and the likelihood is continuous, a maximum always exists.
  </div>

  <p>
    Without these conditions, two things can go wrong:
  </p>

  <div class="card">
    <ul class="bullets">
      <li>The likelihood increases without bound</li>
      <li>The likelihood approaches its upper limit only at a point that is not in Θ</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Example: Bernoulli boundary case</h2>
  </div>

  <div class="card">
    If all n observations are 1, then
    \[
    L(p) = p^n,
    \]
    which increases all the way to p = 1.
  </div>

  <div class="grid grid-2">
    <div class="card"><h3>Θ = [0, 1]</h3><p style="margin:0;">The MLE exists and equals 1. It lies on the boundary, and the score there is n, not 0.</p></div>
    <div class="card"><h3>Θ = (0, 1)</h3><p style="margin:0;">The MLE does not exist. For every p below 1 there is a larger p with a higher likelihood.</p></div>
  </div>

  <p>
    This is not a rare accident. With p = 0.9 and n = 10, all observations equal 1 in 34.9% of samples.
  </p>

  <p class="muted-mini">
    Setting the score to zero finds interior maxima only. Always check the boundary.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) When is the MLE unique?</h2>
  </div>

  <div class="card">
    If the log-likelihood is strictly concave on a convex (interval-shaped) parameter space,
    there is <strong>at most one</strong> maximizer. So if the MLE exists, it is unique.
  </div>

  <div class="card">
    For one parameter, a sufficient condition for strict concavity is
    \[
    \frac{\partial^2}{\partial \theta^2} \ell(\theta) < 0
    \quad \text{for all } \theta.
    \]
  </div>

  <p>
    The reverse is not true: −x⁴ is strictly concave, but its second derivative is 0 at x = 0.
  </p>

  <p>
    Strict concavity does not guarantee existence. In the example above, ℓ(p) = n log p is strictly concave,
    and there is still no maximum on (0, 1).
  </p>

  <p class="muted-mini">
    In exponential family models the log-likelihood is concave in the natural parameter.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Non-uniqueness and multiple maxima</h2>
  </div>

  <div class="card">
    <strong>A flat top.</strong> For data from Uniform(θ − 1/2, θ + 1/2), the likelihood is 1 for every θ with
    \[
    X_{(n)}-\tfrac{1}{2}
    \le \theta \le
    X_{(1)}+\tfrac{1}{2}
    \]
    and 0 elsewhere. For the data 2.1, 2.4, 2.6, every θ from 2.1 to 2.6 is an MLE.
  </div>

  <div class="card">
    <strong>Several peaks.</strong> In mixture models the likelihood may have several local maxima.
    Numerical algorithms may then converge to different solutions, depending on the starting values.
  </div>

  <p class="muted-mini">
    A numerical algorithm finds a local maximum. Use several starting values and compare the likelihoods.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) Non-existence: an unbounded likelihood</h2>
  </div>

  <div class="card">
    Take one observation x from a normal model with unknown mean and variance. At μ = x the likelihood is
    \[
    L(x,\sigma) = \frac{1}{\sigma\sqrt{2\pi}}.
    \]
  </div>

  <div class="table-wrap" tabindex="0" role="region" aria-label="Likelihood of one observation at its own value for three standard deviations">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>One observation, μ = x</caption>
      <thead><tr><th scope="col">σ</th><th scope="col">L(x, σ)</th></tr></thead>
      <tbody>
        <tr><td>1</td><td>0.399</td></tr>
        <tr><td>0.1</td><td>3.989</td></tr>
        <tr><td>0.01</td><td>39.894</td></tr>
      </tbody>
    </table>
  </div>

  <p>
    The likelihood grows without limit as σ goes to 0, so there is no MLE. With two or more different observations the normal model has no such problem.
    In a <strong>mixture</strong> of normal distributions with separate variances the problem returns for every sample size:
    one component can sit exactly on one observation and shrink its variance to 0.
  </p>

  <p class="muted-mini">
    In practice, mixtures are fitted with a lower limit on the variances or a penalty.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Recognize when the MLE exists</li>
        <li>Understand boundary solutions</li>
        <li>Understand uniqueness via concavity</li>
        <li>Recognize non-regular and multi-peak cases</li>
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
        We now compute MLEs in standard parametric families.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/maximum-likelihood-estimation/mle-examples-bernoulli-poisson-normal/">
          Continue to Lesson 5 →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/maximum-likelihood-estimation/invariance-property-of-mle/" style="color:#1a73e8; text-decoration:underline;">
            Lesson 3: Invariance Property of MLE
          </a>
        </div>
      </div>
    </div>

  </div>
</section>