---
layout: default
title: "3. IID and Modeling Assumptions"
description: "Independent and identically distributed data: the joint density, examples where one property fails, and the effect of clusters on the standard error."
permalink: /mathematical-statistics/statistical-models/iid-and-modeling-assumptions/
sidebar: false
learning_resource: true
translation_pair: iid-and-modeling-assumptions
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
        url: "/mathematical-statistics/statistical-models/iid-and-modeling-assumptions/",
        label: "Lesson 3 — IID and Modeling Assumptions",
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
        <span class="badge">Lesson 3</span>
        <span class="badge">IID</span>
        <span class="badge">Assumptions</span>
      </div>

      <h1>3. IID and Modeling Assumptions</h1>
      <p><a href="/ar/mathematical-statistics/statistical-models/iid-and-modeling-assumptions/" lang="ar" dir="rtl">اقرأ بالعربية: الاستقلال وتماثل التوزيع وافتراضات النموذج</a></p>

      <p class="lead">
        Many results of estimation theory assume independent observations from one distribution. The assumption is convenient, and the study design decides whether it is reasonable.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/statistical-models/">Back to Block 1</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Independent and identical are two different claims.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Define independence and identical distribution, see how they shape the joint distribution, and recognize data that violate them.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Definition</h2>
  </div>

  <p>
    Observations X₁, …, X<sub>n</sub> are <strong>independent and identically distributed</strong> (IID) if they are independent and all have the same distribution. Their joint density is then
  </p>
  <div class="card">
    \[
    f(x_1,\dots,x_n;\,\theta)=\prod_{i=1}^{n} f(x_i;\,\theta).
    \]
  </div>
  <p>
    Independence gives the product. Identical distribution gives the same f and the same θ in every factor.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Two separate properties</h2>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Examples with and without independence and identical distribution">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">Independent?</th><th scope="col">Identical?</th><th scope="col">Example</th></tr></thead>
      <tbody>
        <tr><th scope="row">yes</th><td>yes</td><td>tosses of one coin</td></tr>
        <tr><th scope="row">yes</th><td>no</td><td>regression: the mean changes with x</td></tr>
        <tr><th scope="row">no</th><td>yes</td><td>several pupils from each randomly chosen class</td></tr>
        <tr><th scope="row">no</th><td>no</td><td>daily sales with a trend and carry-over</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    In the third row every pupil, taken alone, has the same distribution. Pupils of one class share a teacher, so their results are related.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) What IID gives us</h2>
  </div>

  <div class="card">
    \[
    \ell(\theta)=\sum_{i=1}^{n}\log f(x_i;\,\theta).
    \]
  </div>
  <p>
    The log-likelihood is a sum of IID terms, so the law of large numbers and the central limit theorem apply to it when the needed moments exist. Independence alone also gives a sum, but each term then has its own density.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) When independence fails</h2>
  </div>

  <p>
    <strong>Time series.</strong> If each value depends only on the one before it, the joint density is
  </p>
  <div class="card">
    \[
    f(x_1;\,\theta)\prod_{i=2}^{n} f(x_i\mid x_{i-1};\,\theta).
    \]
  </div>
  <p>
    <strong>Clusters.</strong> Let every cluster have m observations with correlation ρ inside the cluster. The variance of the overall mean is multiplied by the design effect
  </p>
  <div class="card">
    \[
    1+(m-1)\rho.
    \]
  </div>
  <div class="card">
    <strong>Example.</strong> With classes of 20 pupils and ρ = 0.05 the design effect is 1.95. The true standard error is √1.95 = 1.40 times the IID value. A small correlation matters when clusters are large, and 1,000 pupils carry about as much information about the mean as 513 independent ones.
  </div>
  <p>
    Negative correlation has the opposite effect: the IID formula then overstates the standard error.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) Where does the assumption come from?</h2>
  </div>

  <div class="card">
    <ul class="bullets">
      <li>From the design: random sampling and random assignment support independence.</li>
      <li>From knowledge of the process: repeated measurements, families, places and time create dependence.</li>
      <li>Not from a large sample. More data from the same few clusters do not repair dependence.</li>
    </ul>
  </div>
  <p>
    Sampling without replacement from a finite population gives slightly dependent observations. If the sample is a small part of the population, the effect is usually ignored.
  </p>
  <p>
    When IID fails, the likelihood method still works, but the joint distribution must describe the dependence.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Write the joint density of an IID sample</li>
        <li>Separate independence from identical distribution</li>
        <li>Compute a design effect</li>
        <li>Recognize dependence from the study design</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next lesson</h2>
      <p style="margin:0;">
        We now examine concrete examples of parametric models.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/statistical-models/examples-of-parametric-models/">
          Continue to Lesson 4 →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/statistical-models/parameter-space-and-identifiability/">
            Lesson 2: Parameter Space and Identifiability
          </a>
        </div>
      </div>
    </div>
  </div>
</section>
