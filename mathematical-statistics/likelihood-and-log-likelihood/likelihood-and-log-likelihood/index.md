---
layout: default
title: "2. Likelihood and Log-Likelihood"
description: "Likelihood of a sample and its logarithm: products become sums, underflow is avoided and the maximizer stays the same. Bernoulli example with worked numbers."
permalink: /mathematical-statistics/likelihood-and-log-likelihood/likelihood-and-log-likelihood/
sidebar: false
learning_resource: true
translation_pair: likelihood-log-likelihood-lesson
---

<!-- SAVE STUDY PROGRESS; keep existing storage keys and labels -->
<script>
(function(){
  "use strict";
  try {
    localStorage.setItem("esa_continue_ms_likelihood_last_lesson_v0",JSON.stringify({
      url:"/mathematical-statistics/likelihood-and-log-likelihood/likelihood-and-log-likelihood/",
      label:"Lesson 2 — Likelihood and Log-Likelihood",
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
        <span class="badge">Lesson 2</span>
        <span class="badge">Likelihood</span>
        <span class="badge">Log Transform</span>
      </div>

      <h1>2. Likelihood and Log-Likelihood</h1>
      <p><a href="/ar/mathematical-statistics/likelihood-and-log-likelihood/likelihood-and-log-likelihood/" lang="ar" dir="rtl">اقرأ بالعربية: الإمكان ولوغاريتم الإمكان</a></p>

      <p class="lead">
        The likelihood is the central object of parametric estimation. The log-likelihood carries the same information in a form that is easier to use.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/likelihood-and-log-likelihood/">Back to Block 2</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        L and ℓ have the same maximizer.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Write the likelihood of a sample, take its logarithm, and explain why almost all calculations use the logarithm.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) The likelihood of a sample</h2>
  </div>

  <p>
    The likelihood is the joint probability or density of the whole sample, read as a function of θ. If the observations are independent with the same density f(x; θ), it is a product:
  </p>
  <div class="card">
    \[
    L(\theta)=\prod_{i=1}^{n} f(x_i;\,\theta).
    \]
  </div>
  <p>
    Without independence the likelihood still exists, but it is not this product. It must come from the joint distribution.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) The log-likelihood</h2>
  </div>

  <div class="card">
    \[
    \ell(\theta)=\log L(\theta)=\sum_{i=1}^{n}\log f(x_i;\,\theta).
    \]
  </div>
  <p>
    The logarithm is the natural one. The product becomes a sum with one term for each observation. If L(θ) = 0, we set ℓ(θ) = −∞.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Why use the logarithm?</h2>
  </div>

  <div class="grid grid-2">
    <div class="card">
      <h3>Same maximizer</h3>
      <p style="margin:0;">The logarithm is strictly increasing, so L and ℓ are largest at the same θ.</p>
    </div>
    <div class="card">
      <h3>Simple derivatives</h3>
      <p style="margin:0;">The derivative of a sum is the sum of the derivatives.</p>
    </div>
    <div class="card">
      <h3>Numerical stability</h3>
      <p style="margin:0;">A product of many small numbers becomes 0 in the computer. A sum does not.</p>
    </div>
    <div class="card">
      <h3>Precision</h3>
      <p style="margin:0;">The curvature of ℓ at its maximum tells how precisely θ is estimated.</p>
    </div>
  </div>
  <p>
    <strong>Underflow in practice.</strong> For 2,000 tosses of a fair coin the likelihood at p = 0.5 is about 10<sup>−602</sup>. The smallest positive number in double precision is about 5 × 10<sup>−324</sup>, so the product is stored as 0. The log-likelihood is −1386.3 and causes no problem.
  </p>
  <pre style="max-width:100%;overflow-x:auto" tabindex="0"><code>import numpy as np
f = np.full(2000, 0.5)      # P(x_i) for each toss
print(np.prod(f))           # 0.0
print(np.sum(np.log(f)))    # -1386.29...</code></pre>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Example: Bernoulli model</h2>
  </div>

  <p>
    Let s be the number of successes in n independent trials. Then
  </p>
  <div class="card">
    \[
    \ell(p)=s\log p+(n-s)\log(1-p).
    \]
  </div>
  <p>
    For s = 7 and n = 10:
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Log-likelihood of three values of p for seven successes in ten trials">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">p</th><th scope="col">ℓ(p)</th><th scope="col">ℓ(p) − ℓ(0.7)</th></tr></thead>
      <tbody>
        <tr><th scope="row">0.5</th><td>−6.931</td><td>−0.823</td></tr>
        <tr><th scope="row">0.7</th><td>−6.109</td><td>0.000</td></tr>
        <tr><th scope="row">0.9</th><td>−7.645</td><td>−1.537</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    A difference of log-likelihoods is the logarithm of a likelihood ratio. Since e<sup>0.823</sup> = 2.28, the data support p = 0.7 about 2.28 times as strongly as p = 0.5.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) Two practical points</h2>
  </div>

  <div class="card">
    <ul class="bullets">
      <li><strong>Constants.</strong> Terms without θ can be dropped when you look for the maximum or compare values of θ in one model. Keep them when you compare different models, for example with AIC, because the dropped constants may differ.</li>
      <li><strong>Zero counts.</strong> If s = 0, the term s log p is 0 even at p = 0. If s &gt; 0, then ℓ(0) = −∞: a success is impossible when p = 0.</li>
    </ul>
  </div>
  <p>
    A log-likelihood is usually negative for discrete data. For continuous data it can be positive, because a density can exceed 1. The sign has no meaning on its own.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Write the likelihood of an independent sample</li>
        <li>Turn the product into a sum</li>
        <li>Explain underflow and how the logarithm avoids it</li>
        <li>Read differences of log-likelihoods as likelihood ratios</li>
      </ul>
    </div>
  </div>
</section>

<!-- ✅ Next + Previous navigation (matches your site style) -->
<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next lesson</h2>
      <p style="margin:0;">
        We now introduce the score function —
        the derivative of the log-likelihood.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/likelihood-and-log-likelihood/score-function/">
          Continue to Lesson 3 →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/likelihood-and-log-likelihood/probability-vs-likelihood/" style="color:#1a73e8; text-decoration:underline;">
            Lesson 1: Probability vs Likelihood
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
