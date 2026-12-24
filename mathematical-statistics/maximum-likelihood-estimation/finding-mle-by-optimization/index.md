---
layout: default
title: "2. Finding the MLE by Optimization"
description: "Find the MLE by solving the likelihood equation, check second derivatives and boundaries, handle the uniform model, and follow Newton's method step by step."
permalink: /mathematical-statistics/maximum-likelihood-estimation/finding-mle-by-optimization/
sidebar: false
learning_resource: true
translation_pair: finding-mle-by-optimization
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
        url: "/mathematical-statistics/maximum-likelihood-estimation/finding-mle-by-optimization/",
        label: "Lesson 2 — Finding MLE by Optimization",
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
        <span class="badge">Lesson 2</span>
        <span class="badge">Optimization</span>
        <span class="badge">Likelihood Equations</span>
      </div>

      <h1>2. Finding the MLE by Optimization</h1>
      <p><a href="/ar/mathematical-statistics/maximum-likelihood-estimation/finding-mle-by-optimization/" lang="ar" dir="rtl">اقرأ بالعربية: إيجاد تقدير الإمكان الأعظم بالتعظيم</a></p>

      <p class="lead">
        For many models the MLE solves the equation “score = 0”. This works for interior maxima, and every solution must be checked.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/maximum-likelihood-estimation/">Back to Block 3</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Solve, then check.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Find maximum likelihood estimates with derivatives, check that the solution is a maximum, and know when derivatives are not enough.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) The likelihood equation</h2>
  </div>

  <p>
    If ℓ is differentiable and its maximum lies <strong>inside</strong> Θ, then the MLE solves the likelihood equation
  </p>
  <div class="card">
    \[
    \ell'(\theta)=0.
    \]
  </div>
  <p>
    The derivative ℓ′ is the <a href="/mathematical-statistics/likelihood-and-log-likelihood/score-function/">score</a>. The equation is necessary for an interior maximum, but not sufficient: a minimum or a flat point solves it too, and a maximum on the boundary need not solve it.
  </p>
  <div class="card">
    <strong>Steps.</strong> (1) Write ℓ(θ). (2) Solve ℓ′(θ) = 0. (3) Check that the solution is the global maximum, for example by ℓ″(θ) &lt; 0 for all θ in an interval Θ. (4) Compare with the boundary of Θ.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Example: Bernoulli model</h2>
  </div>

  <p>
    Let s be the number of successes in n trials, with 0 &lt; s &lt; n.
  </p>
  <div class="card">
    \[
    \ell'(p)=\frac{s}{p}-\frac{n-s}{1-p}=0
    \]
  </div>
  <p>
    gives s(1 − p) = (n − s)p, so the solution is s/n. The second derivative is
  </p>
  <div class="card">
    \[
    \ell''(p)=-\frac{s}{p^2}-\frac{n-s}{(1-p)^2}<0,
    \]
  </div>
  <p>
    so ℓ is strictly concave and s/n is the only maximum. If s = 0 or s = n, the likelihood equation has no solution. The maximum is then at p = 0 or p = 1, on the boundary, and the MLE is still s/n if Θ = [0, 1].
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Example: normal mean, known variance</h2>
  </div>

  <div class="card">
    \[
    \ell'(\mu)=\frac{1}{\sigma^2}\sum_{i=1}^{n}(x_i-\mu)=0
    \]
  </div>
  <p>
    gives the sample mean. The second derivative is −n/σ², which is negative everywhere, so this is the maximum.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) When the derivative does not help</h2>
  </div>

  <p>
    For data from Uniform(0, θ) the likelihood is
  </p>
  <div class="card">
    \[
    L(\theta)=\theta^{-n}\quad\text{for }\theta\ge x_{(n)},
    \]
  </div>
  <p>
    and 0 for smaller θ, where x<sub>(n)</sub> is the largest observation. The score is −n/θ, which is never 0. The likelihood falls as θ grows, so the MLE is the smallest allowed value, x<sub>(n)</sub>. For the data 2, 5, 9 the MLE is 9.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) Several parameters</h2>
  </div>

  <p>
    For θ = (θ₁, …, θ<sub>k</sub>) an interior maximum solves k equations at once:
  </p>
  <div class="card">
    \[
    \nabla\ell(\theta)=0.
    \]
  </div>
  <p>
    If the matrix of second derivatives is negative definite at the solution, the solution is a <strong>local</strong> maximum. A global maximum needs more, such as concavity of ℓ.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) Numerical solution</h2>
  </div>

  <p>
    Often there is no closed formula. Newton’s method improves a starting value step by step:
  </p>
  <div class="card">
    \[
    \theta_{\text{new}}=\theta-\frac{\ell'(\theta)}{\ell''(\theta)}.
    \]
  </div>
  <p>
    <strong>Example.</strong> Counts that can never be 0, such as the number of people in a car, may follow a zero-truncated Poisson distribution. With sample mean 2, the likelihood equation is
  </p>
  <div class="card">
    \[
    \frac{\lambda}{1-e^{-\lambda}}=2,
    \]
  </div>
  <p>
    which has no simple solution. Newton’s method for n = 5, starting at λ = 2:
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Newton iterations for a zero-truncated Poisson sample with mean two">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">Step</th><th scope="col">λ</th><th scope="col">Score</th></tr></thead>
      <tbody>
        <tr><th scope="row">0</th><td>2.0000</td><td>−0.7826</td></tr>
        <tr><th scope="row">1</th><td>1.5093</td><td>0.2065</td></tr>
        <tr><th scope="row">2</th><td>1.5897</td><td>0.0091</td></tr>
        <tr><th scope="row">3</th><td>1.5936</td><td>0.0000</td></tr>
      </tbody>
    </table>
  </div>
  <div class="card">
    <ul class="bullets">
      <li>If ℓ is <strong>strictly</strong> concave, there is at most one maximum. Concavity alone allows a flat top with many maximizers, and neither property guarantees that a maximum exists.</li>
      <li>Newton’s method can move away from the maximum when it starts too far from it. Good software checks that ℓ rises at each step.</li>
      <li>With several local maxima, as in mixture models, use several starting values and keep the solution with the largest likelihood.</li>
    </ul>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Solve a likelihood equation</li>
        <li>Check second derivative and boundary</li>
        <li>Find an MLE that is not a zero of the score</li>
        <li>Follow a Newton iteration</li>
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
        We now study an important structural property of MLE:
        invariance under transformations.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/maximum-likelihood-estimation/invariance-property-of-mle/">
          Continue to Lesson 3 →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/maximum-likelihood-estimation/definition-of-mle/" style="color:#1a73e8; text-decoration:underline;">
            Lesson 1: Definition of MLE
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
