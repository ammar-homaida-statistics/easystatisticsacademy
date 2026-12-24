---
layout: default
title: "1. What Is a Statistical Model?"
description: "A statistical model is a family of probability distributions indexed by a parameter. Formal definition, kinds of models, and what misspecification means."
permalink: /mathematical-statistics/statistical-models/what-is-a-statistical-model/
sidebar: false
learning_resource: true
translation_pair: what-is-a-statistical-model
---

<!-- ✅ Update continue-reading keys -->
<script>
  (function () {
    "use strict";
    // Saving progress is optional; blocked storage never hides this lesson.
    try {

    /* Block key (Statistical Models block) */
    localStorage.setItem(
      "esa_continue_ms_statistical_models_last_lesson_v0",
      JSON.stringify({
        url: "/mathematical-statistics/statistical-models/what-is-a-statistical-model/",
        label: "Lesson 1 — What Is a Statistical Model?",
        ts: Date.now()
      })
    );

    /* Mathematical Statistics HOME key */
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
        <span class="badge">Lesson 1</span>
        <span class="badge">Model Definition</span>
        <span class="badge">Parametric Family</span>
      </div>

      <h1>1. What Is a Statistical Model?</h1>
      <p><a href="/ar/mathematical-statistics/statistical-models/what-is-a-statistical-model/" lang="ar" dir="rtl">اقرأ بالعربية: ما النموذج الإحصائي؟</a></p>

      <p class="lead">
        A statistical model is a family of probability distributions that could have produced the data.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/statistical-models/">Back to Block 1</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Likelihood methods begin with a model.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Define a statistical model as a family of distributions, and separate the model from the true distribution of the data.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Informal idea</h2>
  </div>

  <p>
    A statistical model describes how the data could have been produced, including the random part. It does not name one distribution. It lists a family of candidates, one for each parameter value, and the data help us choose among them.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Formal definition</h2>
  </div>

  <p>
    A statistical model is a set of probability distributions for the data:
  </p>
  <div class="card">
    \[
    \mathcal{P}=\{P_\theta:\ \theta\in\Theta\}.
    \]
  </div>
  <div class="card">
    <ul class="bullets">
      <li>Θ is the parameter space, the set of allowed values.</li>
      <li>θ is the unknown parameter. It may have several components.</li>
      <li>P<sub>θ</sub> is the distribution of the data for this θ.</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Example: the normal model</h2>
  </div>

  <p>
    For independent observations that all follow N(μ, σ²), the model for one observation is
  </p>
  <div class="card">
    \[
    \{N(\mu,\sigma^2):\ \mu\in\mathbb{R},\ \sigma^2>0\}.
    \]
  </div>
  <p>
    Each pair (μ, σ²) is one member. The model is the whole family, together with the assumption of independence.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Three kinds of models</h2>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Parametric, semiparametric and nonparametric models">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">Kind</th><th scope="col">What is unknown</th><th scope="col">Example</th></tr></thead>
      <tbody>
        <tr><th scope="row">Parametric</th><td>finitely many numbers</td><td>normal model</td></tr>
        <tr><th scope="row">Semiparametric</th><td>numbers and a function</td><td>linear regression with errors of unknown shape</td></tr>
        <tr><th scope="row">Nonparametric</th><td>a whole distribution or function</td><td>all distributions with a density</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    This course treats parametric models.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) The model is an assumption</h2>
  </div>

  <p>
    If the true distribution belongs to the family, the model is <strong>correctly specified</strong>, and there is a true parameter value. If not, the model is <strong>misspecified</strong>, and no member is exactly right. Real data rarely follow a model exactly. The useful question is whether the difference matters for your purpose.
  </p>
  <div class="card">
    <strong>Example.</strong> Waiting times follow an exponential distribution with mean 1, but we use a normal model with the same mean and variance, both equal to 1.
  </div>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Probabilities under the true exponential distribution and a fitted normal model">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">Event</th><th scope="col">True</th><th scope="col">Normal model</th></tr></thead>
      <tbody>
        <tr><th scope="row">negative time</th><td>0%</td><td>15.9%</td></tr>
        <tr><th scope="row">longer than 3</th><td>4.98%</td><td>2.28%</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    The mean is described well, but the tails are not. The same model can be good for one question and poor for another.
  </p>
  <p>
    Under misspecification the maximum likelihood estimator usually approaches the member of the family that is closest to the truth in the Kullback–Leibler sense, and the usual standard errors may be wrong (White, 1982).
  </p>
  <p class="muted-mini">
    White, H. (1982). Maximum likelihood estimation of misspecified models. Econometrica, 50(1), 1–25.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Define a model as a family of distributions</li>
        <li>Name the parameter and the parameter space</li>
        <li>Separate parametric from other models</li>
        <li>Explain correct specification and misspecification</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next lesson</h2>
      <p style="margin:0;">
        We now study the parameter space and identifiability.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/statistical-models/parameter-space-and-identifiability/">
          Continue to Lesson 2 →
        </a>
      </div>
    </div>
  </div>
</section>
