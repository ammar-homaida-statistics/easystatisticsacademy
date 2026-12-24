---
layout: default
title: "4. Examples of Parametric Models"
description: "Bernoulli, Poisson, normal and exponential models: possible values, means, variances, rate versus scale in software, and the exponential family form."
permalink: /mathematical-statistics/statistical-models/examples-of-parametric-models/
sidebar: false
learning_resource: true
translation_pair: examples-of-parametric-models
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
        url: "/mathematical-statistics/statistical-models/examples-of-parametric-models/",
        label: "Lesson 4 — Examples of Parametric Models",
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
        <span class="badge">Lesson 4</span>
        <span class="badge">Bernoulli</span>
        <span class="badge">Normal</span>
      </div>

      <h1>4. Examples of Parametric Models</h1>
      <p><a href="/ar/mathematical-statistics/statistical-models/examples-of-parametric-models/" lang="ar" dir="rtl">اقرأ بالعربية: أمثلة على النماذج المعلمية</a></p>

      <p class="lead">
        A parametric model describes the whole distribution of the data with a finite number of parameters. Four models appear again and again.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/statistical-models/">Back to Block 1</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        First check which values the data can take.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Know four standard parametric models, their parameters, means and variances, and the family that connects them.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Four models at a glance</h2>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Support, mean and variance of four parametric models">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">Model</th><th scope="col">Possible values</th><th scope="col">Mean</th><th scope="col">Variance</th></tr></thead>
      <tbody>
        <tr><th scope="row">Bernoulli(p)</th><td>0, 1</td><td>p</td><td>p(1 − p)</td></tr>
        <tr><th scope="row">Poisson(λ)</th><td>0, 1, 2, …</td><td>λ</td><td>λ</td></tr>
        <tr><th scope="row">Normal(μ, σ²)</th><td>all real numbers</td><td>μ</td><td>σ²</td></tr>
        <tr><th scope="row">Exponential(λ)</th><td>x ≥ 0</td><td>1/λ</td><td>1/λ²</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    The possible values are the first check. Counts are never negative, and waiting times are not symmetric around 0.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Bernoulli and Poisson: counts</h2>
  </div>

  <p>
    The <strong>Bernoulli</strong> model describes one result with two outcomes, with 0 &lt; p &lt; 1. The variance is largest at p = 0.5.
  </p>
  <p>
    The <strong>Poisson</strong> model describes the number of events in a fixed period or area, with λ &gt; 0:
  </p>
  <div class="card">
    \[
    P(X=x;\,\lambda)=\frac{e^{-\lambda}\lambda^{x}}{x!}.
    \]
  </div>
  <div class="card">
    <strong>Example.</strong> With λ = 2 calls per hour, the probability of an hour without calls is e<sup>−2</sup> = 0.135. The model also says that the variance is 2. If the counts vary much more than their mean, the Poisson model does not fit.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Normal: location and spread</h2>
  </div>

  <p>
    In the <strong>normal</strong> model μ moves the curve and σ² controls its width. The two can be chosen freely. In the other three models the mean fixes the variance.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Exponential: waiting times</h2>
  </div>

  <div class="card">
    \[
    f(x;\,\lambda)=\lambda e^{-\lambda x},\quad x\ge 0.
    \]
  </div>
  <p>
    With a rate of λ = 0.5 per minute the mean waiting time is 2 minutes, and the probability of waiting longer than 5 minutes is e<sup>−2.5</sup> = 0.082.
  </p>
  <div class="card">
    <strong>Rate or mean?</strong> Some books and programs use the mean 1/λ as the parameter. R’s <code>rexp</code> takes the rate, while NumPy’s <code>exponential</code> and SciPy’s <code>expon</code> take the scale, which is the mean. Check this before you compare results.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) What makes a model parametric?</h2>
  </div>

  <p>
    A finite number of parameters fixes the whole distribution. Nothing else is required. In particular, the likelihood need not be easy to compute: some parametric models have likelihoods that can only be approximated.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) The exponential family</h2>
  </div>

  <p>
    Do not confuse the exponential <em>distribution</em> with an exponential <em>family</em>. A one-parameter exponential family has densities of the form
  </p>
  <div class="card">
    \[
    f(x;\,\theta)=h(x)\exp\{\eta(\theta)T(x)-A(\theta)\}.
    \]
  </div>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Exponential family form of the Bernoulli, Poisson and exponential models">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">Model</th><th scope="col">T(x)</th><th scope="col">η(θ)</th></tr></thead>
      <tbody>
        <tr><th scope="row">Bernoulli(p)</th><td>x</td><td>log(p/(1 − p))</td></tr>
        <tr><th scope="row">Poisson(λ)</th><td>x</td><td>log λ</td></tr>
        <tr><th scope="row">Exponential(λ)</th><td>x</td><td>−λ</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    The normal model has two parameters and the pair x, x² in place of T(x). For n independent observations the sum of T(x) is a <a href="/mathematical-statistics/estimator-properties/sufficiency-preview/">sufficient statistic</a>, whatever n is.
  </p>
  <p>
    Uniform(0, θ) is not an exponential family, because its possible values depend on θ. The family of t distributions with unknown degrees of freedom is not one either.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Match a model to the kind of data</li>
        <li>Give the mean and variance of four models</li>
        <li>Check whether software uses a rate or a scale</li>
        <li>Recognize the exponential family form</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next lesson</h2>
      <p style="margin:0;">
        We now examine why models determine likelihood
        and why this connection is central to estimation.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/statistical-models/likelihood-preview-why-models-matter/">
          Continue to Lesson 5 →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/statistical-models/iid-and-modeling-assumptions/">
            Lesson 3: IID and Modeling Assumptions
          </a>
        </div>
      </div>
    </div>
  </div>
</section>
