---
layout: default
title: "1. Probability vs Likelihood"
description: "Probability fixes the parameter and describes possible data; likelihood fixes the data and compares parameter values. Worked coin example and interactive explorer."
permalink: /mathematical-statistics/likelihood-and-log-likelihood/probability-vs-likelihood/
sidebar: false
learning_resource: true
translation_pair: probability-vs-likelihood
---

<!-- SAVE STUDY PROGRESS; keep existing storage keys and labels -->
<script>
(function(){
  "use strict";
  try {
    localStorage.setItem("esa_continue_ms_likelihood_last_lesson_v0",JSON.stringify({
      url:"/mathematical-statistics/likelihood-and-log-likelihood/probability-vs-likelihood/",
      label:"Lesson 1 — Probability vs Likelihood",
      ts:Date.now()
    }));
    localStorage.setItem("esa_continue_ms_last_block_v0",JSON.stringify({
      url:"/mathematical-statistics/likelihood-and-log-likelihood/",
      label:"Block 2 — Likelihood & Log-Likelihood",
      ts:Date.now()
    }));
  } catch (_) {
    // All lessons must remain navigable if storage is disabled.
  }
})();
</script>

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">Block 2</span>
        <span class="badge">Lesson 1</span>
        <span class="badge">Conceptual Core</span>
        <span class="badge">Estimation</span>
      </div>

      <h1>1. Probability vs Likelihood</h1>
{% include lab-noscript.html %}
      <p><a href="/ar/mathematical-statistics/likelihood-and-log-likelihood/probability-vs-likelihood/" lang="ar" dir="rtl">اقرأ بالعربية: الاحتمال مقابل الإمكان</a></p>

      <p class="lead">
        Probability treats the parameter as fixed and describes possible data. Likelihood treats the observed data as fixed and compares parameter values.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/likelihood-and-log-likelihood/">Back to Block 2</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Same formula, different variable.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Tell probability and likelihood apart, compute both in one example, and know what a likelihood value does and does not say.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Probability: the parameter is fixed</h2>
  </div>

  <p>
    Toss a coin 10 times. Let p be the probability of heads and S the number of heads. For a fixed p, the binomial formula gives the probability of every possible count s:
  </p>
  <div class="card">
    \[
    P(S=s;\,p)=\binom{10}{s}p^{s}(1-p)^{10-s}.
    \]
  </div>
  <p>
    With p = 0.7, the probability of 7 heads is 0.267. Over all counts from 0 to 10 the probabilities add up to 1.
  </p>
  <div class="card">
    <strong>Continuous data.</strong> For a continuous variable every single value has probability 0. The model then gives a <strong>density</strong> f(x; θ), and probabilities are areas under it. A density can be larger than 1.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Likelihood: the data are fixed</h2>
  </div>

  <p>
    Now the experiment is over and we observed x. The same formula, read as a function of the parameter, is the likelihood:
  </p>
  <div class="card">
    \[
    L(\theta)=f(x;\,\theta).
    \]
  </div>
  <p>
    Here f is the probability of the data for a discrete model and the density at the data for a continuous one. For 7 heads in 10 tosses:
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Likelihood of four values of p for seven heads in ten tosses">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">p</th><th scope="col">P(S = 7; p)</th><th scope="col">Relative to the best p</th></tr></thead>
      <tbody>
        <tr><th scope="row">0.3</th><td>0.009</td><td>0.034</td></tr>
        <tr><th scope="row">0.5</th><td>0.117</td><td>0.439</td></tr>
        <tr><th scope="row">0.7</th><td>0.267</td><td>1.000</td></tr>
        <tr><th scope="row">0.9</th><td>0.057</td><td>0.215</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    The value 0.7 fits these data best. The value 0.5 is less supported but still reasonable, and 0.3 is poorly supported.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) One formula, two functions</h2>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Differences between probability and likelihood">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col"></th><th scope="col">Probability</th><th scope="col">Likelihood</th></tr></thead>
      <tbody>
        <tr><th scope="row">Fixed</th><td>θ</td><td>the data</td></tr>
        <tr><th scope="row">Varies</th><td>the data</td><td>θ</td></tr>
        <tr><th scope="row">Total over what varies</th><td>1</td><td>any positive number, or infinite</td></tr>
        <tr><th scope="row">Question</th><td>Which data does this θ produce?</td><td>Which θ explains these data?</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    In the example, the area under L(p) for p from 0 to 1 is 1/11 = 0.091, not 1. So the likelihood is <strong>not</strong> a probability distribution for the parameter. The area can even be infinite: for one observation x from Uniform(0, θ) the likelihood is 1/θ for θ ≥ x, and its total has no limit.
  </p>
  <div class="card">
    <strong>Common mistake.</strong> “The likelihood of p = 0.7 is 0.267, so p = 0.7 has probability 26.7%.” The number 0.267 is the probability of the data if p = 0.7. A probability for the parameter needs a prior distribution, as in <a href="/mathematical-statistics/alternative-estimation-methods/bayesian-point-estimation-preview/">Bayesian estimation</a>.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Only ratios matter</h2>
  </div>

  <p>
    If we know the order of the tosses, the binomial coefficient disappears and the likelihood becomes
  </p>
  <div class="card">
    \[
    L(p)=p^{7}(1-p)^{3}.
    \]
  </div>
  <p>
    All its values are 120 times smaller than before, but every ratio is the same: L(0.7)/L(0.5) = 2.28 in both cases. Factors that do not contain the parameter carry no information about it.
  </p>
  <p>
    This holds within one model and one data set. Likelihood values from different data sets cannot be compared in this way.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) Interactive explorer</h2>
  </div>

  <p>
    The explorer shows both functions side by side. The left chart answers a probability question and the other one a likelihood question.
  </p>
  <div class="card" id="esa-lik-lab" aria-labelledby="esa-lik-title" style="min-width:0;overflow-wrap:anywhere">
    <h3 id="esa-lik-title">Probability and Likelihood Explorer</h3>
    <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
      <label style="flex:1 1 130px">Trials n
        <input id="esa-lik-n" type="number" min="1" max="200" step="1" value="10" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">Observed successes x
        <input id="esa-lik-x" type="number" min="0" max="200" step="1" value="7" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 100%">Success probability p = <output id="esa-lik-value" for="esa-lik-p">0.50</output>
        <input id="esa-lik-p" type="range" min="0" max="1" step="0.01" value="0.5" style="display:block;width:100%;max-width:320px"></label>
      <button type="button" class="btn btn-outline" id="esa-lik-reset">Reset</button>
    </div>
    <p id="esa-lik-status" role="status" aria-live="polite"></p>
    <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Probability, likelihood and score at the chosen p">
      <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
        <caption>Values at the chosen p</caption>
        <thead><tr><th scope="col">Quantity</th><th scope="col">Value</th></tr></thead>
        <tbody id="esa-lik-table"></tbody>
      </table>
    </div>
    <div style="display:flex;flex-wrap:wrap;gap:1rem">
      <figure style="margin:0;flex:1 1 240px;min-width:0;max-width:420px">
        <svg id="esa-lik-prob" viewBox="0 0 360 200" role="img" aria-label="Probability of every possible number of successes" style="width:100%;height:auto"></svg>
        <figcaption>Probability: p is fixed and the count s varies. The orange bar is the observed count.</figcaption>
      </figure>
      <figure style="margin:0;flex:1 1 240px;min-width:0;max-width:420px">
        <svg id="esa-lik-curve" viewBox="0 0 360 200" role="img" aria-label="Relative likelihood by p" style="width:100%;height:auto"></svg>
        <figcaption>Likelihood: the count is fixed and p varies. The dot is the chosen p and the dashed line is the MLE.</figcaption>
      </figure>
    </div>
    <p><strong>Try this:</strong></p>
    <ul class="bullets">
      <li>Move p from 0.50 to 0.70. The bars change shape, while the curve on the likelihood chart stays the same. Only the dot moves.</li>
      <li>At p = 0.70 the score is 0 and the relative likelihood is 1.</li>
      <li>Set n = 100 and x = 70. The MLE is still 0.700, but the curve is much narrower. At p = 0.50 the relative likelihood is now only 0.0003.</li>
      <li>Reset and set x = 0. The curve falls from its highest point at p = 0, so the MLE is on the boundary and the score there is not 0.</li>
    </ul>
  </div>
  <script src="/js/likelihood-explorer.js" defer></script>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Say what is fixed and what varies in each case</li>
        <li>Compute a probability and a likelihood from the same formula</li>
        <li>Explain why a likelihood is not a probability for the parameter</li>
        <li>Compare parameter values by likelihood ratios</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next lesson</h2>
      <p style="margin:0;">
        We now formalize likelihood and introduce log-likelihood
        as the practical working object in estimation.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/likelihood-and-log-likelihood/likelihood-and-log-likelihood/">
          Continue to Lesson 2 →
        </a>
      </div>
    </div>
  </div>
</section>
