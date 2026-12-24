---
layout: default
title: "5. Likelihood Preview: Why Models Matter"
description: "How a statistical model and observed data give the likelihood, a Poisson and geometric comparison on one data set, and methods that need no full model."
permalink: /mathematical-statistics/statistical-models/likelihood-preview-why-models-matter/
sidebar: false
learning_resource: true
translation_pair: likelihood-preview-why-models-matter
---

<!-- ✅ Update continue-reading keys -->
<script>
  (function () {
    "use strict";
    // Saving progress is optional; blocked storage never hides this lesson.
    try {

    localStorage.setItem(
      "esa_continue_ms_statistical_models_last_lesson_v0",
      JSON.stringify({
        url: "/mathematical-statistics/statistical-models/likelihood-preview-why-models-matter/",
        label: "Lesson 5 — Likelihood Preview: Why Models Matter",
        ts: Date.now()
      })
    );

    localStorage.setItem(
      "esa_continue_ms_last_block_v0",
      JSON.stringify({
        url: "/mathematical-statistics/statistical-models/",
        label: "Block 1 — Statistical Models",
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
        <span class="badge">Block 1</span>
        <span class="badge">Lesson 5</span>
        <span class="badge">Likelihood</span>
        <span class="badge">Bridge</span>
      </div>

      <h1>5. Likelihood Preview: Why Models Matter</h1>
      <p><a href="/ar/mathematical-statistics/statistical-models/likelihood-preview-why-models-matter/" lang="ar" dir="rtl">اقرأ بالعربية: تمهيد للإمكان: لماذا تهمّ النماذج؟</a></p>

      <p class="lead">
        The model and the observed data together determine the likelihood. A different model gives a different likelihood for the same data.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/statistical-models/">Back to Block 1</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Model + data = likelihood.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      See how a model and observed data together give a likelihood, compare two models on the same data, and know which estimators need no full model.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) From the model to the likelihood</h2>
  </div>

  <p>
    A model gives a probability or density for all possible data. Put in the observed data and let θ vary. The result is the likelihood. For independent observations with the same density:
  </p>
  <div class="card">
    \[
    L(\theta)=\prod_{i=1}^{n} f(x_i;\,\theta).
    \]
  </div>
  <p>
    The model provides f and the study provides the data. If either changes, the likelihood changes.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Example: Bernoulli data</h2>
  </div>

  <p>
    Two people each observe 10 trials with 7 successes, in a different order. Both have the likelihood
  </p>
  <div class="card">
    \[
    L(p)=p^{7}(1-p)^{3}.
    \]
  </div>
  <p>
    In this model the order carries no information about p. The number of successes is a <strong>sufficient statistic</strong>. That is a consequence of the model: if the trials were dependent, the order could matter.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Two models, one data set</h2>
  </div>

  <p>
    Five days have 0, 0, 1, 2 and 7 events, with mean 2. We compare two models with one parameter each. The Poisson model has its MLE at λ = 2. The geometric model for the values 0, 1, 2, … has probability p(1 − p)<sup>x</sup>, mean (1 − p)/p, and its MLE at p = 1/3. Both fitted models have mean 2.
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Fitted Poisson and geometric models for five counts">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">Model</th><th scope="col">Fitted variance</th><th scope="col">Maximized log-likelihood</th></tr></thead>
      <tbody>
        <tr><th scope="row">Poisson</th><td>2</td><td>−12.29</td></tr>
        <tr><th scope="row">Geometric</th><td>6</td><td>−9.55</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    The variance of the data, with divisor 5, is 6.8. The geometric model allows this spread and gives the data a higher probability. Five observations are too few for a firm choice, but the calculation shows the principle.
  </p>
  <div class="card">
    <strong>Keep the constants.</strong> Terms such as log x! do not affect the estimate within the Poisson model. They must stay when you compare it with another model.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Is a likelihood always needed?</h2>
  </div>

  <p>
    No. Several principled methods use less than a full model:
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Estimation methods that do not need a full distribution">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">Method</th><th scope="col">What it needs</th></tr></thead>
      <tbody>
        <tr><th scope="row"><a href="/mathematical-statistics/alternative-estimation-methods/method-of-moments/">Method of moments</a></th><td>formulas for some moments</td></tr>
        <tr><th scope="row">Least squares</th><td>a model for the mean</td></tr>
        <tr><th scope="row"><a href="/mathematical-statistics/alternative-estimation-methods/estimating-equations-preview/">Estimating equations</a></th><td>an equation with expected value 0 at the true value</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    They need fewer assumptions. The price is often a larger variance when a full model would have been correct. In return, the likelihood gives a general way to obtain estimates, standard errors and tests.
  </p>
  <p>
    The estimates themselves can differ. For 1, 2, 9 the normal model gives the center 4 and the Laplace model gives 2.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) Before you use a likelihood</h2>
  </div>

  <div class="card">
    <ul class="bullets">
      <li>Can the model produce the values you observed?</li>
      <li>Is the assumption about independence reasonable for the design?</li>
      <li>Does the fitted model reproduce the features you care about, such as spread and tails?</li>
    </ul>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Build a likelihood from a model and data</li>
        <li>Explain sufficiency in the Bernoulli model</li>
        <li>Compare two fitted models</li>
        <li>Name methods that work without a full model</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next block</h2>
      <p style="margin:0;">
        We now formally develop likelihood and log-likelihood,
        including the score function and information.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/likelihood-and-log-likelihood/">
          Continue to Block 2 — Likelihood →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/statistical-models/examples-of-parametric-models/">
            Lesson 4: Examples of Parametric Models
          </a>
        </div>
      </div>
    </div>
  </div>
</section>
