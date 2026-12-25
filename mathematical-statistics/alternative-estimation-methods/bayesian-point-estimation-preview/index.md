---
layout: default
title: "3. Bayesian Point Estimation (Preview)"
description: "Introduce Bayesian estimation using prior, likelihood, and posterior; define MAP and posterior mean."
permalink: /mathematical-statistics/alternative-estimation-methods/bayesian-point-estimation-preview/
sidebar: false
learning_resource: true
translation_pair: bayesian-point-estimation-preview
---

<!-- Continue-reading tracking -->
<script>
  (function () {
    "use strict";
    try {
    localStorage.setItem(
      "esa_continue_ms_methods_last_lesson_v0",
      JSON.stringify({
        url: "/mathematical-statistics/alternative-estimation-methods/bayesian-point-estimation-preview/",
        label: "Lesson 3 — Bayesian Point Estimation",
        ts: Date.now()
      })
    );

    localStorage.setItem(
      "esa_continue_ms_last_block_v0",
      JSON.stringify({
        url: "/mathematical-statistics/alternative-estimation-methods/",
        label: "Block 7 — Alternative Estimation Methods",
        ts: Date.now()
      })
    );

    } catch (_) {
      // Optional storage must never prevent lesson content from loading.
    }
  })();
</script>

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">Block 7</span>
        <span class="badge">Lesson 3</span>
        <span class="badge">Bayesian</span>
        <span class="badge">Posterior</span>
      </div>

      <h1>3. Bayesian Point Estimation (Preview)</h1>
      <p><a href="/ar/mathematical-statistics/alternative-estimation-methods/bayesian-point-estimation-preview/" lang="ar" dir="rtl">اقرأ بالعربية: التقدير النقطي البايزي (تمهيد)</a></p>

      <p class="lead">
        Bayesian estimation describes uncertainty about parameters by probability distributions
        and combines prior information with data through the posterior distribution.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/alternative-estimation-methods/">Back to Block 7</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        In Bayesian thinking, uncertainty about parameters is modeled explicitly.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Understand how Bayesian estimation combines prior beliefs and data,
      and define MAP and posterior mean estimators.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Prior, likelihood, posterior</h2>
  </div>

  <div class="card">
    \[
    p(\theta\mid x) = \frac{p(x\mid\theta)\,p(\theta)}{p(x)}
    \]
  </div>
  <p>
    The prior p(θ) describes the uncertainty about θ before the data, the likelihood p(x | θ) brings in the data, and the posterior p(θ | x) describes the uncertainty after them. The posterior is the full result. A point estimate is only a summary of it.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Worked example: a proportion</h2>
  </div>

  <p>
    Observe 7 successes in 10 trials and use a Beta(2, 2) prior, which is centered at 0.5. The beta prior is <strong>conjugate</strong> to the binomial likelihood: the posterior is again a beta distribution, and we only add the counts.
  </p>
  <div class="card">
    \[
    \text{Beta}(2+7,\;2+3) = \text{Beta}(9,\,5)
    \]
  </div>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Point estimates of a proportion from the same data">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>7 successes in 10 trials</caption>
      <thead><tr><th scope="col">Estimate</th><th scope="col">Formula</th><th scope="col">Value</th></tr></thead>
      <tbody>
        <tr><th scope="row">MLE</th><td>7/10</td><td>0.700</td></tr>
        <tr><th scope="row">Posterior mean</th><td>9/14</td><td>0.643</td></tr>
        <tr><th scope="row">Posterior median</th><td>numerical</td><td>0.650</td></tr>
        <tr><th scope="row">Posterior mode (MAP)</th><td>8/12</td><td>0.667</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    The posterior mean is a weighted average of the prior mean and the sample proportion. The prior counts like 4 earlier trials:
  </p>
  <div class="card">
    \[
    \frac{9}{14} = \frac{4}{14}(0.5)+\frac{10}{14}(0.7).
    \]
  </div>
  <p>
    With more data the weight of the prior shrinks. With 700 successes in 1,000 trials the posterior mean is 702/1004 = 0.699.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Which point estimate?</h2>
  </div>

  <p>
    The choice depends on how errors are penalized:
  </p>
  <div class="grid grid-2">

    <div class="card">
      <h3>Posterior mean</h3>
      <p style="margin:0;">
        Minimizes the posterior expected squared error, if the posterior variance is finite.
      </p>
    </div>

    <div class="card">
      <h3>Posterior median</h3>
      <p style="margin:0;">
        Minimizes the posterior expected absolute error.
      </p>
    </div>

    <div class="card">
      <h3>Posterior mode (MAP)</h3>
      <p style="margin:0;">
        The point with the highest posterior density. With a flat prior it equals the MLE.
      </p>
    </div>

    <div class="card">
      <h3>Whole posterior</h3>
      <p style="margin:0;">
        A credible interval says more than any single number. Here the central 95% interval is 0.386 to 0.861.
      </p>
    </div>

  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) A caution about MAP</h2>
  </div>

  <div class="card">
    For a continuous parameter, the MAP value is not &ldquo;the most probable value&rdquo;: every single value has probability zero. It is the highest point of the density, and a density changes when the parameter is rescaled.
  </div>
  <p>
    In the example the MAP estimate of p is 0.667. If the same posterior is written for the log-odds, its mode corresponds to p = 9/14 = 0.643. The probabilities are the same, but the peak has moved. The MLE and the posterior median do not change in this way.
  </p>
  <p>
    For the same reason a &ldquo;flat&rdquo; prior is not automatically neutral: a prior that is flat for p is not flat for the log-odds.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) Is the Bayesian estimate more accurate?</h2>
  </div>

  <p>
    Over repeated samples from a fixed p, the posterior mean above can be judged like any other estimator. For n = 10 its exact mean squared error is
  </p>
  <div class="card">
    \[
    \frac{10\,p(1-p)+(2-4p)^2}{14^2}.
    \]
  </div>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Mean squared error of the sample proportion and the posterior mean for n = 10">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Mean squared error, n = 10</caption>
      <thead><tr><th scope="col">True p</th><th scope="col">Sample proportion</th><th scope="col">Posterior mean</th></tr></thead>
      <tbody>
        <tr><th scope="row">0.5</th><td>0.0250</td><td>0.0128</td></tr>
        <tr><th scope="row">0.3 or 0.7</th><td>0.0210</td><td>0.0140</td></tr>
        <tr><th scope="row">0.1 or 0.9</th><td>0.0090</td><td>0.0177</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    The prior helps when the truth is near its center and hurts when the truth is far away. This is the subject of the next lesson.
  </p>
  <p class="muted-mini">
    Results should be reported together with the prior, and checked with other reasonable priors.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Update a beta prior with binomial data</li>
        <li>Link the mean, median and mode to loss functions</li>
        <li>Know that MAP depends on the parameter scale</li>
        <li>Judge a prior by when it helps and when it hurts</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">

    <div class="callout-copy">
      <h2>Next lesson</h2>
      <p style="margin:0;">
        We now explore shrinkage, where introducing bias
        can reduce overall estimation error.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/alternative-estimation-methods/shrinkage-intuition-preview/">
          Continue to Lesson 4 →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/alternative-estimation-methods/estimating-equations-preview/" style="color:#1a73e8; text-decoration:underline;">
            Lesson 2: Estimating Equations
          </a>
        </div>
      </div>
    </div>

  </div>
</section>