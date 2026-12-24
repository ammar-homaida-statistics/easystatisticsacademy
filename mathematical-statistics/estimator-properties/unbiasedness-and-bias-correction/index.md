---
layout: default
title: "2. Unbiasedness and Bias Correction"
description: "Define unbiased estimators, understand when unbiasedness matters, and learn basic bias correction ideas."
permalink: /mathematical-statistics/estimator-properties/unbiasedness-and-bias-correction/
sidebar: false
learning_resource: true
translation_pair: unbiasedness-and-bias-correction
---

<!-- ✅ Update continue-reading keys -->
<script>
  (function () {
    "use strict";
    try {
    localStorage.setItem(
      "esa_continue_ms_properties_last_lesson_v0",
      JSON.stringify({
        url: "/mathematical-statistics/estimator-properties/unbiasedness-and-bias-correction/",
        label: "Lesson 2 — Unbiasedness and Bias Correction",
        ts: Date.now()
      })
    );

    localStorage.setItem(
      "esa_continue_ms_last_block_v0",
      JSON.stringify({
        url: "/mathematical-statistics/estimator-properties/",
        label: "Block 4 — Estimator Properties",
        ts: Date.now()
      })
    );
    } catch (_) {
      // Denied or unavailable localStorage must not interrupt the lesson.
    }
  })();
</script>

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">Block 4</span>
        <span class="badge">Lesson 2</span>
        <span class="badge">Unbiasedness</span>
        <span class="badge">Correction</span>
      </div>

      <h1>2. Unbiasedness and Bias Correction</h1>
{% include lab-noscript.html %}
      <p><a href="/ar/mathematical-statistics/estimator-properties/unbiasedness-and-bias-correction/" lang="ar" dir="rtl">اقرأ بالعربية: عدم التحيز وتصحيح التحيز</a></p>

      <p class="lead">
        An estimator is unbiased if its expected value equals the true parameter.
        But unbiasedness alone does not guarantee optimal performance.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/estimator-properties/">Back to Block 4</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Zero bias does not mean zero error.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Define unbiased estimators, examine when unbiasedness is meaningful,
      and understand basic bias correction techniques.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Definition of unbiasedness</h2>
  </div>

  <div class="card">
    An estimator \(\hat{\theta}\) is unbiased if
    \[
    \mathbb{E}[\hat{\theta}] = \theta.
    \]
  </div>

  <p class="muted-mini">
    On average, the estimator equals the true parameter.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Example: Sample mean</h2>
  </div>

  <div class="card">
    For IID data with mean \(\mu\),
    \[
    \bar{X} = \frac{1}{n}\sum_{i=1}^n X_i
    \]
    satisfies
    \[
    \mathbb{E}[\bar{X}] = \mu.
    \]
  </div>

  <p class="muted-mini">
    The sample mean is unbiased for the population mean.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Example: Variance estimator</h2>
  </div>

  <div class="card">
    The MLE variance estimator:
    \[
    \hat{\sigma}^2_{\text{MLE}}
    =
    \frac{1}{n}\sum (X_i-\bar{X})^2
    \]
  </div>

  <div class="card">
    Its expectation:
    \[
    \mathbb{E}[\hat{\sigma}^2_{\text{MLE}}]
    =
    \frac{n-1}{n}\sigma^2.
    \]
  </div>

  <p class="muted-mini">
    It is biased downward.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Bias correction</h2>
  </div>

  <div class="card">
    Multiply by correction factor:
    \[
    \hat{\sigma}^2
    =
    \frac{n}{n-1}
    \hat{\sigma}^2_{\text{MLE}}
    =
    \frac{1}{n-1}\sum (X_i-\bar{X})^2.
    \]
  </div>

  <p class="muted-mini">
    This produces an unbiased estimator of the variance, for any distribution with a finite variance.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) When unbiasedness may mislead</h2>
  </div>

  <div class="grid grid-2">

    <div class="card">
      <h3>High variance</h3>
      <p style="margin:0;">
        An unbiased estimator can still fluctuate heavily.
      </p>
    </div>

    <div class="card">
      <h3>Trade-offs</h3>
      <p style="margin:0;">
        A slightly biased estimator may have lower MSE.
      </p>
    </div>

    <div class="card">
      <h3>Shrinkage</h3>
      <p style="margin:0;">
        Biased estimators can outperform unbiased ones.
      </p>
    </div>

    <div class="card">
      <h3>Finite sample vs asymptotic</h3>
      <p style="margin:0;">
        Unbiasedness is a finite-sample property.
      </p>
    </div>

  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) Interactive explorer: which divisor is best?</h2>
  </div>

  <p>
    All three estimators divide the same sum of squares, by n − 1, n or n + 1. The explorer compares their exact bias and mean squared error
    with 4,000 simulated samples. All values are in units of σ² (bias) and σ⁴ (MSE).
  </p>

  <div class="card" id="esa-divisor-lab" aria-labelledby="esa-divisor-title" style="min-width:0;overflow-wrap:anywhere">
    <h3 id="esa-divisor-title">Variance Divisor Explorer</h3>
    <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
      <label style="flex:1 1 170px">Distribution of the data
        <select id="esa-divisor-dist" style="display:block;width:100%;max-width:220px">
          <option value="normal">Normal</option>
          <option value="uniform">Uniform</option>
          <option value="laplace">Laplace</option>
          <option value="exponential">Exponential</option>
        </select></label>
      <label style="flex:1 1 110px">Sample size n
        <input id="esa-divisor-n" type="number" min="2" max="100" step="1" value="10" style="display:block;width:100%;max-width:120px"></label>
      <label style="flex:1 1 110px">Seed
        <input id="esa-divisor-seed" type="number" min="1" max="999999" step="1" value="126" style="display:block;width:100%;max-width:120px"></label>
      <button type="button" class="btn" id="esa-divisor-new">New samples</button>
      <button type="button" class="btn btn-outline" id="esa-divisor-reset">Reset</button>
    </div>
    <p id="esa-divisor-status" role="status" aria-live="polite"></p>
    <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Exact and simulated bias and mean squared error for three divisors">
      <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
        <caption>Exact value, with the simulated value in brackets</caption>
        <thead><tr><th scope="col">Divisor</th><th scope="col">Bias</th><th scope="col">MSE</th></tr></thead>
        <tbody id="esa-divisor-table"></tbody>
      </table>
    </div>
    <figure style="margin:0;max-width:420px">
      <svg id="esa-divisor-chart" viewBox="0 0 360 230" role="img" aria-label="Mean squared error by divisor" style="width:100%;height:auto"></svg>
      <figcaption>Line: exact MSE for every divisor. Dots: n − 1, n and n + 1. Dashed vertical line: the divisor with the smallest MSE.</figcaption>
    </figure>
    <p><strong>Try this:</strong></p>
    <ul class="bullets">
      <li>Start with normal data and n = 10. The unbiased divisor has the largest MSE of the three, and n + 1 has the smallest.</li>
      <li>Raise n to 100. The three estimators become almost equal, so the choice matters mainly in small samples.</li>
      <li>Choose the exponential distribution with n = 10. The best divisor moves to 16.4, because heavy tails make the variance estimate less stable.</li>
      <li>Choose the uniform distribution with n = 10. The best divisor is now 9.9, so n is better than n + 1.</li>
    </ul>
  </div>
  <script src="/js/variance-divisor-lab.js" defer></script>
</section>

<section class="section">
  <div class="section-head">
    <h2>7) Limits of unbiasedness</h2>
  </div>

  <div class="card">
    <strong>It is lost under transformation.</strong> S² is unbiased for σ², but S is not unbiased for σ. For normal data with n = 10,
    \[
    \mathbb{E}[S] = 0.973\,\sigma.
    \]
  </div>

  <div class="card">
    <strong>It may be impossible.</strong> For n Bernoulli observations, the expectation of every estimator is a polynomial in p.
    The function 1/p is not a polynomial, so it has no unbiased estimator.
  </div>

  <div class="card">
    <strong>Smallest MSE is not a universal rule.</strong> The best divisor depends on the distribution. For normal data it is n + 1, but in practice
    n − 1 stays the standard, because the usual t and F methods are built on S².
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Define unbiased estimator formally</li>
        <li>Understand bias correction</li>
        <li>Recognize limits of unbiasedness</li>
        <li>Prepare for consistency</li>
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
        We now move to large-sample behavior
        and define consistency.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/estimator-properties/consistency-basic-idea/">
          Continue to Lesson 3 →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/estimator-properties/bias-variance-and-mse/" style="color:#1a73e8; text-decoration:underline;">
            Lesson 1: Bias, Variance, and MSE
          </a>
        </div>
      </div>
    </div>

  </div>
</section>