---
layout: default
title: "4. Information Additivity and IID"
description: "Understand how Fisher information adds under independence and why it scales with sample size."
permalink: /mathematical-statistics/fisher-information-and-efficiency/information-additivity-and-iid/
sidebar: false
learning_resource: true
translation_pair: information-additivity-and-iid
---

<!-- ✅ Update continue-reading keys -->
<script>
  (function () {

    try {
      localStorage.setItem(
        "esa_continue_ms_information_last_lesson_v0",
        JSON.stringify({
          url: "/mathematical-statistics/fisher-information-and-efficiency/information-additivity-and-iid/",
          label: "Lesson 4 — Information Additivity and IID",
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
        <span class="badge">Lesson 4</span>
        <span class="badge">Additivity</span>
        <span class="badge">IID</span>
      </div>

      <h1>4. Information Additivity and IID</h1>
      <p><a href="/ar/mathematical-statistics/fisher-information-and-efficiency/information-additivity-and-iid/" lang="ar" dir="rtl">اقرأ بالعربية: جمعية المعلومات والبيانات المستقلة المتماثلة</a></p>

      <p class="lead">
        Under independence, Fisher information from each observation adds.
        This explains why precision improves with sample size.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/fisher-information-and-efficiency/">Back to Block 5</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Information grows linearly with n under IID sampling.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Understand why Fisher information adds across independent observations
      and why it typically scales with sample size.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Log-likelihood for IID data</h2>
  </div>

  <div class="card">
    For IID observations:
    \[
    \ell(\theta)
    =
    \sum_{i=1}^n \log f(X_i;\theta).
    \]
  </div>

  <p class="muted-mini">
    The total log-likelihood is a sum.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Score additivity</h2>
  </div>

  <div class="card">
    The score becomes
    \[
    U(\theta)
    =
    \sum_{i=1}^n U_i(\theta).
    \]
  </div>

  <p>
    Under independence:
    \[
    \text{Var}(U(\theta))
    =
    \sum_{i=1}^n \text{Var}(U_i(\theta)).
    \]
  </p>

  <p class="muted-mini">
    Independence makes the covariances between different observations zero.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Information additivity</h2>
  </div>

  <div class="card">
    Since
    \[
    I(\theta) = \mathbb{E}[U(\theta)^2],
    \]
    we obtain
    \[
    I_n(\theta)
    =
    n I_1(\theta).
    \]
  </div>

  <p class="muted-mini">
    Independence gives the sum. Identical distributions make all terms equal, which gives n times one term.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Consequence for CRLB</h2>
  </div>

  <div class="card">
    For an unbiased estimator the CRLB becomes
    \[
    \text{Var}(\hat{\theta})
    \ge
    \frac{1}{n I_1(\theta)}.
    \]
  </div>

  <p>
    As \(n\) increases, the lower bound decreases.
  </p>

  <p class="muted-mini">
    The variance bound shrinks like 1/n, so the bound for the standard deviation shrinks like 1/√n. Four times the data halve it.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) What dependence does</h2>
  </div>

  <p>
    Suppose n normal observations have a common mean μ, variance σ², and the same correlation ρ between every pair. The information about μ is
  </p>

  <div class="card">
    \[
    I_n(\mu) = \frac{n}{\sigma^2\,[1+(n-1)\rho]}.
    \]
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Information about the mean with and without correlation, in units of one over sigma squared">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Information about μ, in units of 1/σ²</caption>
      <thead><tr><th scope="col">n</th><th scope="col">ρ = 0</th><th scope="col">ρ = 0.1</th></tr></thead>
      <tbody>
        <tr><th scope="row">10</th><td>10</td><td>5.26</td></tr>
        <tr><th scope="row">100</th><td>100</td><td>9.17</td></tr>
        <tr><th scope="row">1,000</th><td>1,000</td><td>9.91</td></tr>
      </tbody>
    </table>
  </div>

  <p>
    With ρ = 0.1 the information can never exceed 1/(ρσ²) = 10/σ², however large n is. Treating dependent data as independent can overstate the precision greatly.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) Intuition</h2>
  </div>

  <div class="grid grid-2">

    <div class="card">
      <h3>More data → more curvature</h3>
      <p style="margin:0;">
        Log-likelihood becomes sharper.
      </p>
    </div>

    <div class="card">
      <h3>More data → smaller variance</h3>
      <p style="margin:0;">
        The variance bound shrinks proportionally to \(1/n\).
      </p>
    </div>

    <div class="card">
      <h3>Independence matters</h3>
      <p style="margin:0;">
        Dependence breaks additivity, as the table shows.
      </p>
    </div>

    <div class="card">
      <h3>Foundation for asymptotics</h3>
      <p style="margin:0;">
        Leads to normal approximations later.
      </p>
    </div>

  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Understand why information adds under independence</li>
        <li>See linear scaling with sample size</li>
        <li>Connect additivity to shrinking variance</li>
        <li>Prepare for asymptotic MLE theory</li>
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
        We now preview how Fisher information determines
        the asymptotic variance of the MLE.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/fisher-information-and-efficiency/information-and-mle-connection-preview/">
          Continue to Lesson 5 →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/fisher-information-and-efficiency/efficiency-and-achieving-the-bound/" style="color:#1a73e8; text-decoration:underline;">
            Lesson 3: Efficiency
          </a>
        </div>
      </div>
    </div>

  </div>
</section>