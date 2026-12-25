---
layout: default
title: "3. Score Function"
seo_title: "The Score Function in Likelihood Theory"
description: "Define the score function as the derivative of the log-likelihood and understand its role in estimation."
permalink: /mathematical-statistics/likelihood-and-log-likelihood/score-function/
sidebar: false
learning_resource: true
translation_pair: score-function
---

<!-- SAVE STUDY PROGRESS; keep existing storage keys and labels -->
<script>
(function(){
  "use strict";
  try {
    localStorage.setItem("esa_continue_ms_likelihood_last_lesson_v0",JSON.stringify({
      url:"/mathematical-statistics/likelihood-and-log-likelihood/score-function/",
      label:"Lesson 3 — Score Function",
      ts:Date.now()
    }));
    localStorage.setItem("esa_continue_ms_last_block_v0",JSON.stringify({
      url:"/mathematical-statistics/likelihood-and-log-likelihood/",
      label:"Block 2 — Likelihood & Log-Likelihood",
      ts:Date.now()
    }));
  } catch (_) {
    // All lessons must remain navigable if storage is disabled.
  }
})();
</script>

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">Block 2</span>
        <span class="badge">Lesson 3</span>
        <span class="badge">Derivative</span>
        <span class="badge">Estimation</span>
      </div>

      <h1>3. Score Function</h1>
      <p><a href="/ar/mathematical-statistics/likelihood-and-log-likelihood/score-function/" lang="ar" dir="rtl">اقرأ بالعربية: دالة الدرجة</a></p>

      <p class="lead">
        The score function is the derivative of the log-likelihood.
        When the maximum lies inside the parameter space, the score is zero there.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/likelihood-and-log-likelihood/">Back to Block 2</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Estimation begins with differentiation.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Define the score function formally and understand its role
      in maximum likelihood estimation.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Definition</h2>
  </div>

  <div class="card">
    The score function is defined as
    \[
    U(\theta)
    =
    \frac{\partial}{\partial \theta}
    \ell(\theta).
    \]
  </div>

  <p style="margin-top:.75rem;">
    It is the derivative of the log-likelihood with respect to the parameter.
  </p>

  <p class="muted-mini">
    In multi-parameter models, the score is a gradient vector.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) First-order condition for the MLE</h2>
  </div>

  <div class="card">
    If the log-likelihood is differentiable and its maximum lies in the <strong>interior</strong> of the parameter space, then
    \[
    U(\hat{\theta}) = 0.
    \]
  </div>

  <p>
    This condition is necessary, not sufficient. A zero of the score can also be a minimum or only a local maximum.
    A negative second derivative at the zero confirms a local maximum. The log-likelihood must still be compared at all zeros and at the boundary.
  </p>

  <p class="muted-mini">
    The MLE is defined as the maximizer of the likelihood. The score equation is one way to find it, not its definition.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Example: Bernoulli model</h2>
  </div>

  <div class="card">
    Let s be the number of successes in n trials. The log-likelihood is
    \[
    \ell(p) = s\log p + (n-s)\log(1-p),
    \]
    so for 0 &lt; p &lt; 1 the score is
    \[
    U(p) = \frac{s}{p} - \frac{n-s}{1-p}.
    \]
  </div>

  <div class="card">
    If 0 &lt; s &lt; n, setting U(p) = 0 yields
    \[
    \hat{p} = \frac{s}{n}.
    \]
  </div>

  <p>
    With s = 7 successes in n = 10 trials the score changes sign at 0.7, from positive (the likelihood still rises) to negative.
  </p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Bernoulli score for seven successes in ten trials">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>s = 7, n = 10</caption>
      <thead><tr><th scope="col">p</th><th scope="col">U(p)</th></tr></thead>
      <tbody>
        <tr><th scope="row">0.5</th><td>8.0</td></tr>
        <tr><th scope="row">0.7</th><td>0.0</td></tr>
        <tr><th scope="row">0.9</th><td>−22.2</td></tr>
      </tbody>
    </table>
  </div>

  <div class="card" style="margin-top:1rem">
    <strong>When the score has no zero.</strong> If all n observations are 0, then U(p) = −n/(1 − p), which is negative for every p.
    The likelihood falls from the start, so the maximum is at the boundary point p = 0. If all observations are 1, the maximum is at p = 1.
    In both cases the MLE is still s/n when the parameter space is the closed interval from 0 to 1, but the score equation does not find it.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) The score as a random variable</h2>
  </div>

  <p>
    Before the data are observed, the score is random. At the true parameter value, under the usual regularity conditions,
  </p>

  <div class="card">
    \[
    \mathbb{E}_\theta[U(\theta)] = 0.
    \]
    \[
    \operatorname{Var}_\theta(U(\theta)) = I(\theta).
    \]
  </div>

  <div class="grid grid-2">

    <div class="card">
      <h3>Mean zero</h3>
      <p style="margin:0;">
        At the true value, the slope of the log-likelihood is zero on average, although it is rarely zero in one sample.
      </p>
    </div>

    <div class="card">
      <h3>Variance</h3>
      <p style="margin:0;">
        The variance of the score is the Fisher information. For n Bernoulli trials it is n/(p(1 − p)).
      </p>
    </div>

  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Define the score function</li>
        <li>Know when the score equation finds the MLE, and when it does not</li>
        <li>Compute score in simple models</li>
        <li>Prepare for information and curvature</li>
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
        We now study curvature of the log-likelihood
        through observed and expected information.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/likelihood-and-log-likelihood/observed-vs-expected-information/">
          Continue to Lesson 4 →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/likelihood-and-log-likelihood/likelihood-and-log-likelihood/" style="color:#1a73e8; text-decoration:underline;">
            Lesson 2: Likelihood and Log-Likelihood
          </a>
        </div>
      </div>
    </div>

  </div>
</section>