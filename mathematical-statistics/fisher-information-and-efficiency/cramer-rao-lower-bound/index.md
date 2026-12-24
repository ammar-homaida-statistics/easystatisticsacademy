---
layout: default
title: "2. Cramér–Rao Lower Bound"
description: "Cramér–Rao lower bound: conditions, full proof, biased estimators, several parameters, worked examples and a case where the bound fails."
permalink: /mathematical-statistics/fisher-information-and-efficiency/cramer-rao-lower-bound/
sidebar: false
math: true
learning_resource: true
translation_pair: cramer-rao-lower-bound
---

<!-- ✅ Update continue-reading keys -->
<script>
  (function () {
    "use strict";
    try {
    localStorage.setItem(
      "esa_continue_ms_information_last_lesson_v0",
      JSON.stringify({
        url: "/mathematical-statistics/fisher-information-and-efficiency/cramer-rao-lower-bound/",
        label: "Lesson 2 — Cramér–Rao Lower Bound",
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
      // Blocked storage must never prevent a student from using this lesson or its interactive explorer.
    }
  })();
</script>

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">Block 5</span>
        <span class="badge">Lesson 2</span>
        <span class="badge">CRLB</span>
        <span class="badge">Variance Bound</span>
      </div>

      <h1>2. Cramér–Rao Lower Bound</h1>
{% include lab-noscript.html %}
      <p><a href="/ar/mathematical-statistics/fisher-information-and-efficiency/cramer-rao-lower-bound/" lang="ar" dir="rtl">اقرأ الدرس بالعربية — حد كرامر–راو الأدنى</a></p>

      <p class="lead">
        In a regular model, the Cramér–Rao lower bound limits how small
        the variance of an unbiased estimator can be.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/fisher-information-and-efficiency/">Back to Block 5</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        The bound needs regularity conditions. Without them it can fail.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      State the bound with its conditions, prove it, extend it to biased estimators and to several parameters,
      and recognize a model where it does not apply.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Statement and conditions</h2>
  </div>

<div class="card">
    Let \(T\) be an unbiased estimator of \(\theta\) with finite variance, and let \(I(\theta)\) be the Fisher information in the whole sample. Then
    \[
    \operatorname{Var}_\theta(T) \ge \frac{1}{I(\theta)}.
    \]
  </div>

  <p>The bound holds under these conditions:</p>
  <ul class="bullets">
    <li>The set of possible data values does not depend on θ.</li>
    <li>The log-likelihood is differentiable in θ, and θ is an interior point of the parameter space.</li>
    <li>The information I(θ) is positive and finite.</li>
    <li>The derivative in θ may be taken inside the integral, both for the density f and for T times f.</li>
    <li>T is unbiased for every θ in a neighborhood, not only at one value.</li>
  </ul>
  <p class="muted-mini">Conditions of this kind are discussed in <a href="/mathematical-statistics/likelihood-and-log-likelihood/regularity-conditions-preview/">Regularity Conditions</a>.</p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Proof</h2>
  </div>

<p>Write \(f(x;\theta)\) for the density of the whole sample. The score is</p>
  <div class="card">
    \[
    U(\theta) = \frac{\partial}{\partial\theta}\log f(x;\theta).
    \]
  </div>
  <p><strong>Step 1: the score has mean zero.</strong> The density integrates to 1 for every θ, so its derivative integrates to 0:</p>
  <div class="card">
    \[
    E_\theta[U] = \int \frac{\partial f}{\partial\theta}\,dx = \frac{\partial}{\partial\theta} 1 = 0.
    \]
    Therefore \(\operatorname{Var}_\theta(U) = E_\theta[U^2] = I(\theta)\).
  </div>
  <p><strong>Step 2: the covariance with the score.</strong> Let \(m(\theta)=E_\theta[T]\). Because the score has mean zero,</p>
  <div class="card">
    \[
    \operatorname{Cov}_\theta(T,U) = E_\theta[TU] = \int T\,\frac{\partial f}{\partial\theta}\,dx = m'(\theta).
    \]
  </div>
  <p>This is the regular score identity. For an estimator unbiased for θ, m(θ) = θ, so the covariance is 1, not zero.</p>
  <p><strong>Step 3: the Cauchy–Schwarz inequality.</strong></p>
  <div class="card">
    \[
    [m'(\theta)]^2 \le \operatorname{Var}_\theta(T)\,I(\theta).
    \]
    With \(m'(\theta)=1\), dividing by \(I(\theta)\) gives the bound.
  </div>
  <p>
    Equality in Cauchy–Schwarz requires T − θ to be a multiple of the score.
    <a href="/mathematical-statistics/fisher-information-and-efficiency/efficiency-and-achieving-the-bound/">Lesson 3</a> uses this to show when the bound is attained.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Biased estimators and functions of θ</h2>
  </div>

<p>Steps 1 to 3 never used unbiasedness until the last line. For any estimator with mean m(θ),</p>
  <div class="card">
    \[
    \operatorname{Var}_\theta(T) \ge \frac{[m'(\theta)]^2}{I(\theta)}.
    \]
  </div>
  <p>
    <strong>A biased estimator.</strong> Shrink the sample proportion: T = w p̂. Its mean is wp, so m′(p) = w and the bound is w² p(1 − p)/n.
    With w = 0.9, p = 0.30 and n = 20:
  </p>
  <div class="table-wrap" tabindex="0" role="region" aria-label="Unbiased and shrunken proportion compared">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>p = 0.30, n = 20</caption>
      <thead><tr><th scope="col">Estimator</th><th scope="col">Variance</th><th scope="col">Bias²</th><th scope="col">MSE</th></tr></thead>
      <tbody>
      <tr><th scope="row">p̂</th><td>0.010500</td><td>0</td><td>0.010500</td></tr>
      <tr><th scope="row">0.9 p̂</th><td>0.008505</td><td>0.000900</td><td>0.009405</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    The variance 0.008505 is below 1/I = 0.0105, and the MSE is smaller too. This does not contradict the theorem, because 0.9 p̂ is biased.
    At other values of p the comparison can reverse.
  </p>
  <p>
    <strong>A function of the parameter.</strong> To estimate g(p) = p(1 − p) without bias, use m(p) = g(p) and g′(p) = 1 − 2p. The bound is
  </p>
  <div class="card">
    \[
    \frac{(1-2p)^2\,p(1-p)}{n} = 0.00168.
    \]
  </div>
  <p>
    The unbiased estimator n p̂(1 − p̂)/(n − 1) has variance 0.00191 here, so it does not attain the bound. At p = 0.5 the bound is 0,
    while the variance is 0.00033. The bound is true there but says nothing.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Several parameters</h2>
  </div>

<p>For a parameter vector, the information is a matrix with entries</p>
  <div class="card">
    \[
    I_{jk}(\theta) = \operatorname{Cov}_\theta(U_j, U_k).
    \]
  </div>
  <p>If this matrix is invertible and T is unbiased for the vector θ, then</p>
  <div class="card">
    \[
    \operatorname{Cov}_\theta(T) - I(\theta)^{-1} \ \text{is positive semidefinite.}
    \]
  </div>
  <p>
    In particular, the variance of the estimator of θ<sub>j</sub> is at least the j-th diagonal entry of the <em>inverse</em> matrix.
    That entry is never smaller than 1 divided by I<sub>jj</sub>: not knowing the other parameters can only cost precision.
  </p>
  <p><strong>Example.</strong> In the model y = β₀ + β₁x + ε with normal errors, σ = 1 and x = 1, 2, 3, 4, 5, the information matrix is</p>
  <div class="card">
    \[
    I = \begin{pmatrix} 5 & 15 \\ 15 & 55 \end{pmatrix}.
    \]
  </div>
  <ul class="bullets">
    <li>Intercept known: the bound for the slope is 1/55 = 0.018.</li>
    <li>Intercept unknown: the bound is 5/(5 × 55 − 15²) = 0.100, which equals σ²/S<sub>xx</sub>, the variance of the least-squares slope.</li>
  </ul>
  <p>Here the unknown intercept makes the bound 5.5 times larger.</p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) Example: Bernoulli model</h2>
  </div>

<p>For n independent Bernoulli(p) observations with 0 &lt; p &lt; 1,</p>
  <div class="card">
    \[
    I(p) = \frac{n}{p(1-p)}, \qquad \operatorname{Var}(\hat p) \ge \frac{p(1-p)}{n}.
    \]
  </div>
  <p>The bound is written for \(\hat p\), any unbiased estimator of p. The sample proportion attains it exactly.</p>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) When the bound does not apply</h2>
  </div>

<p>Let X₁, …, Xₙ be uniform on (0, θ). The possible values depend on θ, so the first condition fails. On the possible values the log-likelihood is −n log θ, and its derivative is −n/θ:</p>
  <ul class="bullets">
    <li>The derivative is a constant, so its mean is −n/θ and not 0. Step 1 of the proof breaks down.</li>
    <li>Using E[U²] = n²/θ² as “information” would give the bound θ²/n².</li>
  </ul>
  <p>The estimator T = (n + 1) max(Xᵢ)/n is unbiased, and its variance is</p>
  <div class="card">
    \[
    \operatorname{Var}(T) = \frac{\theta^2}{n(n+2)} < \frac{\theta^2}{n^2}.
    \]
  </div>
  <p>
    For n = 10 and θ = 1 the variance is 0.00833, below the false bound 0.01000. Nothing is wrong with the theorem: its conditions do not hold.
    Always check the support before you use 1/I(θ).
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>7) Interpretation</h2>
  </div>

<div class="grid grid-2">

    <div class="card">
      <h3>A limit, not a promise</h3>
      <p style="margin:0;">
        The bound may be below the smallest variance that any unbiased estimator can reach.
      </p>
    </div>

    <div class="card">
      <h3>Model-dependent</h3>
      <p style="margin:0;">
        A different model for the same data has a different information and a different bound.
      </p>
    </div>

    <div class="card">
      <h3>Sample size effect</h3>
      <p style="margin:0;">
        For IID data the information is n times that of one observation, so the bound shrinks like 1/n.
      </p>
    </div>

    <div class="card">
      <h3>Variance, not MSE</h3>
      <p style="margin:0;">
        For biased estimators use the general form, and compare mean squared errors.
      </p>
    </div>

  </div>
</section>

<section class="section" aria-labelledby="esa-crlb-title">
<div class="content-narrow">
  <div class="concept-box" id="esa-crlb-lab" style="max-width:100%;min-width:0;overflow-x:clip;overflow-wrap:anywhere">
    <h2 id="esa-crlb-title">Interactive Bernoulli Cramér–Rao Explorer</h2>
    <p>Compare two unbiased estimators of the success probability in <strong>n independent Bernoulli(p) observations</strong>: the sample proportion \(\overline{X}\), which uses the full sample, and \(X_1\), which uses only the first observation. Both estimate the same interior parameter \(0&lt;p&lt;1\).</p>
    <div style="display:flex;gap:1rem;flex-wrap:wrap;align-items:end">
      <label for="esa-crlb-p">Success probability p (strictly between 0 and 1)
        <input id="esa-crlb-p" type="number" min="0.001" max="0.999" step="0.01" value="0.30" inputmode="decimal" style="display:block;width:100%;max-width:12rem">
      </label>
      <label for="esa-crlb-n">Sample size n (1–500)
        <input id="esa-crlb-n" type="number" min="1" max="500" step="1" value="20" inputmode="numeric" style="display:block;width:100%;max-width:12rem">
      </label>
      <button class="btn" id="esa-crlb-run" type="button">Compute bound</button>
      <button class="btn btn-outline" id="esa-crlb-reset" type="button">Reset</button>
    </div>
    <p id="esa-crlb-status" role="status" aria-live="polite"></p>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,190px),1fr));gap:1rem">
      <div class="example-box" style="min-width:0;overflow-wrap:anywhere">
        <h3>Information and bound</h3>
        <p>Fisher information: <output id="esa-crlb-information">—</output></p>
        <p>CRLB: <output id="esa-crlb-crlb">—</output></p>
      </div>
      <div class="example-box" style="min-width:0;overflow-wrap:anywhere">
        <h3>Sample proportion (efficient)</h3>
        <p>Variance: <output id="esa-crlb-variance-mean">—</output></p>
        <p>Efficiency: <output id="esa-crlb-efficiency-mean">—</output></p>
      </div>
      <div class="example-box" style="min-width:0;overflow-wrap:anywhere">
        <h3>First observation X₁ (unbiased)</h3>
        <p>Variance: <output id="esa-crlb-variance-first">—</output></p>
        <p>Efficiency: <output id="esa-crlb-efficiency-first">—</output></p>
        <p>Variance relative to CRLB: <output id="esa-crlb-ratio">—</output></p>
      </div>
    </div>
    <h3>Mathematical reference</h3>
    <div style="max-width:100%;overflow-x:auto" role="region" aria-label="Bernoulli information and variance identities" tabindex="0">
    \[
    I_n(p)=\frac{n}{p(1-p)},\qquad
    \operatorname{CRLB}=\frac{p(1-p)}{n},\qquad 0<p<1.
    \]
    \[
    \operatorname{Var}(\bar X)=\frac{p(1-p)}n,\quad
    \operatorname{Var}(X_1)=p(1-p).
    \]
    </div>
    <p>The <strong>variance-based efficiency</strong> of an unbiased estimator is the lower bound divided by the estimator variance. Consequently, the sample proportion has 100% efficiency, while \(X_1\) has efficiency \(1/n\). At \(n=1\), the estimators coincide. This is an exact finite-sample result under the regular IID Bernoulli model, not a general bound on biased estimators.</p>
    <p><strong>Independent benchmark:</strong> At p = 0.30 and n = 20, \(I_n=95.238095\), CRLB = 0.010500, Var(\(\bar X\)) = 0.010500, Var(\(X_1\)) = 0.210000, and efficiency(\(X_1\)) = 5%. The expression \(I_n(p)\) applies to <em>interior</em> p, not p=0 or p=1.</p>
    <p><strong>Regularity:</strong> The support is fixed, observations are independent with the same p, and differentiation and expectation interchange under the usual regularity conditions. The familiar scalar bound concerns estimators unbiased throughout a neighborhood of the parameter. No separate numerical simulation is necessary because both variance expressions are exact.</p>
  </div>
</div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>State the Cramér–Rao bound with its conditions</li>
        <li>Prove it with the score and the Cauchy–Schwarz inequality</li>
        <li>Use the forms for biased estimators and for several parameters</li>
        <li>Recognize a model where the bound does not apply</li>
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
        We now define efficiency and examine when
        the Cramér–Rao bound can be achieved.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/fisher-information-and-efficiency/efficiency-and-achieving-the-bound/">
          Continue to Lesson 3 →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/fisher-information-and-efficiency/fisher-information-definition/" style="color:#1a73e8; text-decoration:underline;">
            Lesson 1: Fisher Information
          </a>
        </div>
      </div>
    </div>

  </div>
</section>
<script src="/js/bernoulli-crlb-explorer.js" defer></script>
