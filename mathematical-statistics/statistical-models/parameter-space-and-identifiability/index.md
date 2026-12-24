---
layout: default
title: "2. Parameter Space and Identifiability"
description: "Parameter space and identifiability with worked examples: when different parameter values give the same distribution, how to repair it and what is still estimable."
permalink: /mathematical-statistics/statistical-models/parameter-space-and-identifiability/
sidebar: false
learning_resource: true
translation_pair: parameter-space-and-identifiability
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
        url: "/mathematical-statistics/statistical-models/parameter-space-and-identifiability/",
        label: "Lesson 2 — Parameter Space and Identifiability",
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
        <span class="badge">Lesson 2</span>
        <span class="badge">Parameter Space</span>
        <span class="badge">Identifiability</span>
      </div>

      <h1>2. Parameter Space and Identifi<wbr>ability</h1>
      <p><a href="/ar/mathematical-statistics/statistical-models/parameter-space-and-identifiability/" lang="ar" dir="rtl">اقرأ بالعربية: فضاء المعلمة وقابلية التحديد</a></p>

      <p class="lead">
        A parameter is identifiable if different values lead to different distributions of the data. Otherwise the data cannot tell these values apart.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/statistical-models/">Back to Block 1</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        More data do not repair a parameter that is not identifiable.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Describe the parameter space, check whether a parameter is identifiable, and know what can still be estimated when it is not.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Parameter space</h2>
  </div>

  <p>
    The parameter space Θ contains all allowed parameter values:
  </p>
  <div class="card">
    <ul class="bullets">
      <li>Bernoulli: 0 &lt; p &lt; 1, or 0 ≤ p ≤ 1 if the end points are allowed</li>
      <li>Normal, known variance: every real μ</li>
      <li>Normal, both unknown: every real μ and every σ² &gt; 0</li>
    </ul>
  </div>
  <p>
    The choice matters. With 10 successes in 10 trials, the maximum likelihood estimate is 1 if Θ = [0, 1] and does not exist if Θ = (0, 1).
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Identifiability</h2>
  </div>

  <p>
    A model is identifiable if different parameter values always give different distributions:
  </p>
  <div class="card">
    \[
    P_{\theta_1}=P_{\theta_2}\ \Rightarrow\ \theta_1=\theta_2.
    \]
  </div>
  <p>
    This is a property of the model, not of the sample. If two values give the same distribution, no amount of data can separate them.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Example 1: only the square matters</h2>
  </div>

  <p>
    Let X follow N(θ², 1), with any real θ. The values 2 and −2 both give N(4, 1), so θ is not identifiable. The function θ² is identifiable, and so is the size |θ|. The sign is lost.
  </p>
  <p>
    <strong>Repair:</strong> restrict the space to θ ≥ 0.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Example 2: only the sum matters</h2>
  </div>

  <p>
    Let X follow N(a + b, 1). For one observation x = 3 the log-likelihood, up to a constant, is −(3 − a − b)²/2:
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Log-likelihood of four parameter pairs for one observation equal to three">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">a</th><th scope="col">b</th><th scope="col">a + b</th><th scope="col">Log-likelihood</th></tr></thead>
      <tbody>
        <tr><th scope="row">1</th><td>2</td><td>3</td><td>0</td></tr>
        <tr><th scope="row">0</th><td>3</td><td>3</td><td>0</td></tr>
        <tr><th scope="row">5</th><td>−2</td><td>3</td><td>0</td></tr>
        <tr><th scope="row">1</th><td>1</td><td>2</td><td>−0.5</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    The first three pairs are equally good, and so is every pair with a + b = 3. The likelihood has a ridge instead of a peak.
  </p>
  <p>
    The same happens in regression with an intercept and an indicator for <strong>every</strong> group. The usual repair is to drop one indicator, see <a href="/modeling/multiple-regression/dummy-variables/">Dummy Variables</a>.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) What non-identifiability means for estimation</h2>
  </div>

  <div class="card">
    <ul class="bullets">
      <li>No estimator can be consistent for θ at every value in Θ, because the data have the same distribution for two different values.</li>
      <li>Identifiable functions can still be estimated: θ² in Example 1 and a + b in Example 2. Predictions often depend only on such functions.</li>
      <li>Software may still print an answer. It depends on the starting value or on a hidden constraint, not on the data.</li>
    </ul>
  </div>
  <div class="card">
    <strong>Label switching.</strong> In a mixture of two normal distributions, exchanging the names of the components gives the same distribution. The components are identifiable only up to their order. This is harmless if you fix an order, for example μ₁ &lt; μ₂, and the two components really differ.
  </div>
  <p>
    Identifiability is necessary for consistent estimation of θ, but not sufficient. The lesson on <a href="/mathematical-statistics/asymptotic-theory/consistency-of-mle-idea/">consistency of the MLE</a> gives the other conditions.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Write the parameter space of a model</li>
        <li>Check identifiability from the definition</li>
        <li>Repair a model with a restriction</li>
        <li>Say what can be estimated without identifiability</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next lesson</h2>
      <p style="margin:0;">
        We now examine IID assumptions and modeling structure.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/statistical-models/iid-and-modeling-assumptions/">
          Continue to Lesson 3 →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/statistical-models/what-is-a-statistical-model/">
            Lesson 1: What Is a Statistical Model?
          </a>
        </div>
      </div>
    </div>
  </div>
</section>
