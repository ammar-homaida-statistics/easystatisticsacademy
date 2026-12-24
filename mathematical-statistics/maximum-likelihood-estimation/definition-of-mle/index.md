---
layout: default
title: "1. Definition of Maximum Likelihood Estimation"
description: "Definition of the maximum likelihood estimator as a maximizer over the parameter space, estimate versus estimator, and how the model decides the answer."
permalink: /mathematical-statistics/maximum-likelihood-estimation/definition-of-mle/
sidebar: false
learning_resource: true
translation_pair: definition-of-mle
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
        url: "/mathematical-statistics/maximum-likelihood-estimation/definition-of-mle/",
        label: "Lesson 1 — Definition of MLE",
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
        <span class="badge">Lesson 1</span>
        <span class="badge">MLE</span>
        <span class="badge">Optimization</span>
      </div>

      <h1>1. Definition of Maximum Likelihood Estimation</h1>
      <p><a href="/ar/mathematical-statistics/maximum-likelihood-estimation/definition-of-mle/" lang="ar" dir="rtl">اقرأ بالعربية: تعريف التقدير بالإمكان الأعظم</a></p>

      <p class="lead">
        The maximum likelihood estimate is the parameter value under which the observed data have the highest probability or density.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/maximum-likelihood-estimation/">Back to Block 3</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Maximum likelihood is an optimization over the parameter space.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Define the maximum likelihood estimator, separate the estimate from the estimator, and see how it depends on the model and on the parameter space.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Definition</h2>
  </div>

  <p>
    Let L(θ) be the <a href="/mathematical-statistics/likelihood-and-log-likelihood/likelihood-and-log-likelihood/">likelihood</a> of the observed data and Θ the set of allowed parameter values. A maximum likelihood estimate is a value in Θ with the largest likelihood:
  </p>
  <div class="card">
    \[
    \hat{\theta}=\arg\max_{\theta\in\Theta} L(\theta).
    \]
  </div>
  <p>
    Because the logarithm is strictly increasing, this is the same as maximizing the log-likelihood ℓ(θ).
  </p>
  <div class="card">
    <ul class="bullets">
      <li><strong>Estimate:</strong> the number computed from one observed sample.</li>
      <li><strong>Estimator:</strong> the rule that gives a number for every possible sample. It is a random variable, so it has a bias, a variance and a sampling distribution.</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) What the definition says, and what it does not</h2>
  </div>

  <div class="card">
    <ul class="bullets">
      <li>The MLE is the value under which the observed data have the highest probability (discrete data) or density (continuous data).</li>
      <li>It is <strong>not</strong> the most probable value of the parameter. That statement needs a prior distribution.</li>
      <li>A high likelihood is relative. The best value in a poor model still describes the data poorly.</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Example: 7 successes in 10 trials</h2>
  </div>

  <p>
    In the Bernoulli model with Θ = [0, 1] the maximum is at the sample proportion:
  </p>
  <div class="card">
    \[
    \hat{p}=\frac{s}{n}=\frac{7}{10}=0.7.
    \]
  </div>
  <p>
    The next lesson derives this. You can see the curve in the <a href="/mathematical-statistics/likelihood-and-log-likelihood/probability-vs-likelihood/">likelihood explorer</a>.
  </p>
  <div class="card">
    <strong>A different parameter space.</strong> Suppose the coin is known to be one of two types, p = 0.3 or p = 0.5. Then Θ = {0.3, 0.5}. The probabilities of 7 successes are 0.009 and 0.117, so the MLE is 0.5. No derivative is needed, and the answer differs from 0.7 because Θ differs.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) The model decides the estimator</h2>
  </div>

  <p>
    Take the three observations 1, 2, 9. Different models lead to different maximum likelihood estimates:
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Maximum likelihood estimates of the same three observations under three models">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">Model</th><th scope="col">Parameter</th><th scope="col">MLE</th></tr></thead>
      <tbody>
        <tr><th scope="row">Normal</th><td>mean</td><td>mean of the data = 4</td></tr>
        <tr><th scope="row">Laplace</th><td>center</td><td>median of the data = 2</td></tr>
        <tr><th scope="row">Uniform(0, θ)</th><td>endpoint θ</td><td>largest value = 9</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    The likelihood uses the data only through the model. Check the model before you trust the estimate.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) Does the maximum always exist?</h2>
  </div>

  <p>
    No. The likelihood may have no maximum in Θ, several maximizers, or grow without limit. Lesson 4, <a href="/mathematical-statistics/maximum-likelihood-estimation/existence-and-uniqueness/">Existence and Uniqueness</a>, gives conditions and examples. When we write “the MLE”, we assume that it exists and is unique.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Define the MLE as a maximizer over Θ</li>
        <li>Separate the estimate from the estimator</li>
        <li>Avoid reading the MLE as the most probable parameter value</li>
        <li>See the role of the model and the parameter space</li>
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
        We now compute MLEs explicitly by solving likelihood equations.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/maximum-likelihood-estimation/finding-mle-by-optimization/">
          Continue to Lesson 2 →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous block</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/likelihood-and-log-likelihood/" style="color:#1a73e8; text-decoration:underline;">
            Block 2 — Likelihood & Log-Likelihood
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
