---
layout: default
title: "1. Fisher Information (Definition)"
description: "Define Fisher information via expected curvature and score variance, and interpret it as a measure of precision."
permalink: /mathematical-statistics/fisher-information-and-efficiency/fisher-information-definition/
sidebar: false
learning_resource: true
translation_pair: fisher-information-definition
---

<!-- ✅ Update continue-reading keys -->
<script>
  (function () {

    try {
      localStorage.setItem(
        "esa_continue_ms_information_last_lesson_v0",
        JSON.stringify({
          url: "/mathematical-statistics/fisher-information-and-efficiency/fisher-information-definition/",
          label: "Lesson 1 — Fisher Information",
          ts: Date.now()
        })
      );

      localStorage.setItem(
        "esa_continue_ms_last_block_v0",
        JSON.stringify({
          url: "/mathematical-statistics/fisher-information-and-efficiency/",
          label: "Block 5 — Fisher Information & Efficiency",
          ts: Date.now()
        })
      );
    } catch (_) {
      // Saving progress is optional; the lesson works without storage.
    }

  })();
</script>

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">Block 5</span>
        <span class="badge">Lesson 1</span>
        <span class="badge">Information</span>
        <span class="badge">Curvature</span>
      </div>

      <h1>1. Fisher Information (Definition)</h1>
      <p><a href="/ar/mathematical-statistics/fisher-information-and-efficiency/fisher-information-definition/" lang="ar" dir="rtl">اقرأ بالعربية: معلومات فيشر (التعريف)</a></p>

      <p class="lead">
        Fisher information measures how sharply the log-likelihood is curved, on average,
        at the true parameter value.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/fisher-information-and-efficiency/">Back to Block 5</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        More curvature means more information.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Define Fisher information formally and interpret it
      as a measure of estimator precision.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Definition via expected curvature</h2>
  </div>

  <div class="card">
    Let the log-likelihood be
    \[
    \ell(\theta).
    \]
  </div>

  <div class="card">
    Fisher information is defined as
    \[
    I(\theta)
    =
    \mathbb{E}\!\left[
      -\frac{\partial^2}{\partial \theta^2} \ell(\theta)
    \right].
    \]
  </div>

  <p class="muted-mini">
    It is the expected curvature of the log-likelihood.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Definition via the score function</h2>
  </div>

  <div class="card">
    The score is
    \[
    U(\theta) = \frac{\partial}{\partial \theta}\,\ell(\theta).
    \]
  </div>

  <div class="card">
    Under regularity conditions its mean at the true value is zero, so
    \[
    I(\theta) = \mathbb{E}[U(\theta)^2] = \operatorname{Var}(U(\theta)).
    \]
  </div>

  <p>
    <strong>Which conditions?</strong> The set of possible data values must not depend on θ, the log-density must be twice differentiable in θ,
    and it must be allowed to exchange derivative and integral. Without these conditions the two definitions can disagree.
  </p>

  <div class="card">
    <strong>When they fail.</strong> For n observations from Uniform(0, θ), ℓ(θ) = −n log θ for every θ above the largest observation.
    The score is −n/θ, which is never zero on average. Its mean square is n²/θ², but the expected curvature is −n/θ².
    The two formulas disagree, and the results of this block do not apply to this model.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Interpretation</h2>
  </div>

  <div class="grid grid-2">

    <div class="card">
      <h3>Sharp likelihood</h3>
      <p style="margin:0;">
        Large \(I(\theta)\) → narrow peak → small variance is possible.
      </p>
    </div>

    <div class="card">
      <h3>Flat likelihood</h3>
      <p style="margin:0;">
        Small \(I(\theta)\) → wide peak → every unbiased estimator has a large variance.
      </p>
    </div>

    <div class="card">
      <h3>Sample size</h3>
      <p style="margin:0;">
        For IID data from a regular model, information is proportional to \(n\).
      </p>
    </div>

    <div class="card">
      <h3>Model property</h3>
      <p style="margin:0;">
        Fisher information depends on the model and parameter.
      </p>
    </div>

  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Example: Bernoulli model</h2>
  </div>

  <div class="card">
    For n independent Bernoulli(p) observations,
    \[
    I(p) = \frac{n}{p(1-p)}.
    \]
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Fisher information and its inverse square root for twenty Bernoulli observations">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>n = 20</caption>
      <thead><tr><th scope="col">p</th><th scope="col">I(p)</th><th scope="col">1/√I(p)</th></tr></thead>
      <tbody>
        <tr><th scope="row">0.5</th><td>80.0</td><td>0.112</td></tr>
        <tr><th scope="row">0.3</th><td>95.2</td><td>0.102</td></tr>
        <tr><th scope="row">0.1</th><td>222.2</td><td>0.067</td></tr>
      </tbody>
    </table>
  </div>

  <p>
    Information is lowest at p = 0.5, where the outcomes vary most. The last column is the smallest possible standard deviation of an unbiased estimator of p.
  </p>

  <div class="card">
    <strong>Information depends on the scale of the parameter.</strong> For the log-odds log(p/(1 − p)), the information is n p(1 − p).
    It is now highest at p = 0.5. So &ldquo;more information&rdquo; is meaningful only for a stated parameter.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) Several parameters</h2>
  </div>

  <p>
    With several parameters the information becomes a matrix. For n observations from a normal distribution with parameters μ and σ²:
  </p>

  <div class="card">
    \[
    I(\mu,\sigma^2) =
    \begin{pmatrix}
    n/\sigma^2 & 0\\
    0 & n/(2\sigma^4)
    \end{pmatrix}.
    \]
  </div>

  <p class="muted-mini">
    The zeros mean that, in large samples, not knowing one parameter does not reduce the precision for the other.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Define Fisher information via curvature</li>
        <li>Define it via score variance</li>
        <li>Interpret it geometrically</li>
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
        We now derive the fundamental lower bound
        on the variance of unbiased estimators.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/fisher-information-and-efficiency/cramer-rao-lower-bound/">
          Continue to Lesson 2 →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous block</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/estimator-properties/" style="color:#1a73e8; text-decoration:underline;">
            Block 4: Estimator Properties
          </a>
        </div>
      </div>
    </div>

  </div>
</section>