---
layout: default
title: "4. Observed vs Expected Information"
description: "Define observed and expected information and understand curvature of the log-likelihood."
permalink: /mathematical-statistics/likelihood-and-log-likelihood/observed-vs-expected-information/
sidebar: false
learning_resource: true
translation_pair: observed-vs-expected-information
---

<!-- SAVE STUDY PROGRESS; keep existing storage keys and labels -->
<script>
(function(){
  "use strict";
  try {
    localStorage.setItem("esa_continue_ms_likelihood_last_lesson_v0",JSON.stringify({
      url:"/mathematical-statistics/likelihood-and-log-likelihood/observed-vs-expected-information/",
      label:"Lesson 4 — Observed vs Expected Information",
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
        <span class="badge">Lesson 4</span>
        <span class="badge">Curvature</span>
        <span class="badge">Information</span>
      </div>

      <h1>4. Observed vs Expected Information</h1>
      <p><a href="/ar/mathematical-statistics/likelihood-and-log-likelihood/observed-vs-expected-information/" lang="ar" dir="rtl">اقرأ بالعربية: المعلومات المشاهدة مقابل المعلومات المتوقعة</a></p>

      <p class="lead">
        The curvature of the log-likelihood is closely linked to the precision of the estimator.
        Information measures that curvature.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/likelihood-and-log-likelihood/">Back to Block 2</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Curvature quantifies certainty.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Define observed and expected information and understand
      how curvature relates to estimator variance.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Second derivative of log-likelihood</h2>
  </div>

  <div class="card">
    The second derivative is
    \[
    \frac{\partial^2}{\partial \theta^2} \ell(\theta).
    \]
  </div>

  <p style="margin-top:.75rem;">
    At a smooth interior maximum this quantity is zero or negative, and usually negative.
  </p>

  <div class="card">
    Curvature magnitude is given by
    \[
    -\frac{\partial^2}{\partial \theta^2} \ell(\theta).
    \]
  </div>

  <p class="muted-mini">
    Larger curvature implies sharper peak and higher precision.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Observed information</h2>
  </div>

  <div class="card">
    The curvature function of the observed sample is
    \[
    J(\theta) = -\frac{\partial^2}{\partial \theta^2}\,\ell(\theta).
    \]
    The <strong>observed information</strong> is its value at the MLE, J(θ̂).
  </div>

  <p>
    The point of evaluation matters. The standard error of the MLE uses the curvature at the peak of the log-likelihood, not at another value of θ:
  </p>

  <div class="card">
    \[
    \widehat{\operatorname{SE}}(\hat{\theta}) = \frac{1}{\sqrt{J(\hat{\theta})}}.
    \]
  </div>

  <p class="muted-mini">
    It depends on the specific observed sample.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Expected (Fisher) information</h2>
  </div>

  <div class="card">
    Expected information is
    \[
    I(\theta)
    =
    \mathbb{E}\left[
    -\frac{\partial^2}{\partial \theta^2} \ell(\theta)
    \right].
    \]
  </div>

  <div class="card">
    Under regularity conditions,
    \[
    I(\theta)
    =
    \mathbb{E}\left[ U(\theta)^2 \right].
    \]
  </div>

  <p class="muted-mini">
    Fisher information is a property of the model,
    not of a particular dataset.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Interpretation</h2>
  </div>

  <div class="grid grid-2">

    <div class="card">
      <h3>Sharp likelihood</h3>
      <p style="margin:0;">
        Large information → narrow peak → precise estimator.
      </p>
    </div>

    <div class="card">
      <h3>Flat likelihood</h3>
      <p style="margin:0;">
        Small information → wide peak → high variance.
      </p>
    </div>

    <div class="card">
      <h3>Observed vs expected</h3>
      <p style="margin:0;">
        Observed varies by sample.
        Expected is theoretical average curvature.
      </p>
    </div>

    <div class="card">
      <h3>Variance link (preview)</h3>
      <p style="margin:0;">
        In large samples from a regular model, Var(θ̂) ≈ 1/I(θ), where I(θ) is the information in all n observations.
      </p>
    </div>

  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) Example: Bernoulli model</h2>
  </div>

  <div class="card">
    With s successes in n trials,
    \[
    J(p) = \frac{s}{p^2} + \frac{n-s}{(1-p)^2}.
    \]
    \[
    I(p) = \frac{n}{p(1-p)}.
    \]
  </div>

  <p>
    Take s = 7 and n = 10, so p̂ = 0.7. At p̂ the two are equal in this model. At other values of p they differ.
  </p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Observed curvature and expected information for seven successes in ten trials">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>s = 7, n = 10</caption>
      <thead><tr><th scope="col">p</th><th scope="col">J(p)</th><th scope="col">I(p)</th></tr></thead>
      <tbody>
        <tr><th scope="row">0.6</th><td>38.19</td><td>41.67</td></tr>
        <tr><th scope="row">0.7</th><td>47.62</td><td>47.62</td></tr>
        <tr><th scope="row">0.8</th><td>85.94</td><td>62.50</td></tr>
      </tbody>
    </table>
  </div>

  <p>
    The estimated standard error is 1/√47.62 = 0.145.
  </p>

  <p>
    In many models J(θ̂) and I(θ̂) are different numbers, for example for the location of a Cauchy distribution. Both give valid large-sample standard errors
    when the model is correct. Software often reports the observed version.
  </p>

  <div class="card">
    <strong>Limit of the approximation.</strong> If all ten observations are 0, then p̂ = 0 is on the boundary. The curvature formula cannot be used there,
    and a standard error of zero would be misleading.
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Define observed information</li>
        <li>Define expected (Fisher) information</li>
        <li>Understand curvature interpretation</li>
        <li>Prepare for Cramér–Rao lower bound</li>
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
        Before proving efficiency results,
        we must understand the assumptions behind the theory.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/likelihood-and-log-likelihood/regularity-conditions-preview/">
          Continue to Lesson 5 →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/likelihood-and-log-likelihood/score-function/" style="color:#1a73e8; text-decoration:underline;">
            Lesson 3: Score Function
          </a>
        </div>
      </div>
    </div>

  </div>
</section>