---
layout: default
title: "5. Regularity Conditions (Preview)"
description: "Understand why likelihood theory requires assumptions and what regularity conditions guarantee."
permalink: /mathematical-statistics/likelihood-and-log-likelihood/regularity-conditions-preview/
sidebar: false
learning_resource: true
translation_pair: regularity-conditions-preview
---

<!-- SAVE STUDY PROGRESS; keep existing storage keys and labels -->
<script>
(function(){
  "use strict";
  try {
    localStorage.setItem("esa_continue_ms_likelihood_last_lesson_v0",JSON.stringify({
      url:"/mathematical-statistics/likelihood-and-log-likelihood/regularity-conditions-preview/",
      label:"Lesson 5 — Regularity Conditions",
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
        <span class="badge">Lesson 5</span>
        <span class="badge">Assumptions</span>
        <span class="badge">Theory</span>
      </div>

      <h1>5. Regularity Conditions (Preview)</h1>
      <p><a href="/ar/mathematical-statistics/likelihood-and-log-likelihood/regularity-conditions-preview/" lang="ar" dir="rtl">اقرأ بالعربية: شروط الانتظام (تمهيد)</a></p>

      <p class="lead">
        The powerful results of likelihood theory hold under specific assumptions.
        These assumptions are called regularity conditions.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/likelihood-and-log-likelihood/">Back to Block 2</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Theorems require structure.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Understand why likelihood results such as unbiased score,
      Fisher information identity, and asymptotic normality
      require technical assumptions.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Why assumptions are needed</h2>
  </div>

  <div class="card">
    In previous lessons, we used results such as:
    \[
    \mathbb{E}[U(\theta)] = 0
    \]
    and
    \[
    I(\theta) = \mathbb{E}[U(\theta)^2].
    \]
  </div>

  <p style="margin-top:.75rem;">
    These identities do not hold automatically.
    They require conditions allowing differentiation under the integral sign.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Typical regularity conditions</h2>
  </div>

  <div class="grid grid-2">

    <div class="card">
      <h3>Smoothness</h3>
      <p style="margin:0;">
        The log-likelihood is smooth in the parameter near the true value.
      </p>
    </div>

    <div class="card">
      <h3>Parameter interior</h3>
      <p style="margin:0;">
        The true parameter lies inside the parameter space, not on the boundary.
      </p>
    </div>

    <div class="card">
      <h3>Interchange of derivative and expectation</h3>
      <p style="margin:0;">
        Differentiation and integration can be exchanged.
      </p>
    </div>

    <div class="card">
      <h3>Finite information</h3>
      <p style="margin:0;">
        Fisher information must be finite and greater than zero.
      </p>
    </div>

    <div class="card">
      <h3>Fixed support</h3>
      <p style="margin:0;">
        The set of possible data values does not depend on the parameter.
      </p>
    </div>

    <div class="card">
      <h3>Identifiability</h3>
      <p style="margin:0;">
        Different parameter values give different distributions.
      </p>
    </div>

  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) When regularity fails</h2>
  </div>

  <div class="card">
    Common causes are:
    <ul class="bullets">
      <li><strong>Support that depends on the parameter</strong>, such as Uniform(0, θ)</li>
      <li><strong>A true value on the boundary</strong>, such as a variance component equal to 0</li>
      <li><strong>Mixture models with too many components</strong>, where some parameters are not identifiable</li>
      <li><strong>Discrete parameter spaces</strong>, where derivatives do not exist</li>
    </ul>
  </div>

  <p>
    Heavy tails alone are not on this list. The Cauchy distribution has no mean, but its location parameter satisfies the conditions,
    with information 1/2 per observation at scale 1. Its MLE is asymptotically normal, while its sample mean is not even consistent.
  </p>

  <p class="muted-mini">
    In the cases listed above, classical asymptotic results may not hold.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Counterexample: Uniform(0, θ)</h2>
  </div>

  <div class="card">
    The likelihood is θ⁻ⁿ for θ at or above the largest observation, and 0 below it. So the MLE is the maximum:
    \[
    \hat{\theta} = X_{(n)} = \max_i X_i.
    \]
    The score is not zero there. The likelihood jumps.
  </div>

  <div class="card">
    The error has a different rate and a different limit:
    \[
    n(\theta - X_{(n)})/\theta
    \xrightarrow{d}
    \text{Exponential}(1).
    \]
  </div>

  <p>
    The error shrinks like 1/n instead of 1/√n, it is never positive for the estimate, and its limit is not normal. A confidence interval of the form “estimate ± 1.96 standard errors” makes no sense here.
  </p>

  <div class="table-wrap" tabindex="0" role="region" aria-label="Probability that the scaled error is above 1">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>Exact value (1 − 1/n)ⁿ and its limit 1/e</caption>
      <thead><tr><th scope="col">n</th><th scope="col">P(n(θ − max)/θ &gt; 1)</th></tr></thead>
      <tbody>
        <tr><td>5</td><td>0.328</td></tr>
        <tr><td>20</td><td>0.358</td></tr>
        <tr><td>100</td><td>0.366</td></tr>
        <tr><td>limit</td><td>0.368</td></tr>
      </tbody>
    </table>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) Why this matters</h2>
  </div>

  <div class="card">
    Under regularity conditions, we obtain:
    \[
    \sqrt{n}(\hat{\theta}-\theta)
    \xrightarrow{d}
    N\left(0, I_1(\theta)^{-1}\right).
    \]
  </div>

  <p style="margin-top:.75rem;">
    Here I₁(θ) is the information in <strong>one</strong> observation. For IID data the total information of the previous lessons is
    I(θ) = n I₁(θ), so the approximate variance of the estimator is 1/I(θ) = 1/(n I₁(θ)).
  </p>

  <p>
    This asymptotic normality result underlies confidence intervals
    and hypothesis testing.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Understand why likelihood theory needs assumptions</li>
        <li>Recognize common regularity conditions</li>
        <li>Identify situations where theory may fail</li>
        <li>Prepare for asymptotic MLE theory</li>
      </ul>
    </div>
  </div>
</section>

<!-- ✅ Next + Previous navigation -->
<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next block</h2>
      <p style="margin:0;">
        We now formally construct estimators using likelihood.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/maximum-likelihood-estimation/">
          Continue to Block 3 — Maximum Likelihood Estimation →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/likelihood-and-log-likelihood/observed-vs-expected-information/" style="color:#1a73e8; text-decoration:underline;">
            Lesson 4: Observed vs Expected Information
          </a>
        </div>
      </div>
    </div>

  </div>
</section>