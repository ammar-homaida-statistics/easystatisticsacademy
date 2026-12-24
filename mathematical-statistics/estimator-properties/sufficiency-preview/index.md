---
layout: default
title: "5. Sufficiency (Preview)"
description: "Introduce sufficient statistics and understand how data can be compressed without losing information about the parameter."
permalink: /mathematical-statistics/estimator-properties/sufficiency-preview/
sidebar: false
learning_resource: true
translation_pair: sufficiency-preview
---

<!-- ✅ Update continue-reading keys -->
<script>
  (function () {
    "use strict";
    try {
    localStorage.setItem(
      "esa_continue_ms_properties_last_lesson_v0",
      JSON.stringify({
        url: "/mathematical-statistics/estimator-properties/sufficiency-preview/",
        label: "Lesson 5 — Sufficiency (Preview)",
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
        <span class="badge">Lesson 5</span>
        <span class="badge">Sufficiency</span>
        <span class="badge">Information</span>
      </div>

      <h1>5. Sufficiency (Preview)</h1>
      <p><a href="/ar/mathematical-statistics/estimator-properties/sufficiency-preview/" lang="ar" dir="rtl">اقرأ بالعربية: الكفاية (تمهيد)</a></p>

      <p class="lead">
        A statistic is sufficient if it captures all information
        in the sample about the parameter.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/estimator-properties/">Back to Block 4</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Sufficiency is about information compression without loss.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Understand the intuition behind sufficient statistics
      and why they matter in estimation theory.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Intuitive idea</h2>
  </div>

  <div class="card">
    Suppose we observe data \(X_1, \dots, X_n\).
  </div>

  <div class="card">
    A statistic \(T(X)\) is sufficient if,
    once we know \(T(X)\),
    the remaining data provide no additional information about \(\theta\).
  </div>

  <p class="muted-mini">
    The statistic summarizes everything relevant to the parameter.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Example: Bernoulli model</h2>
  </div>

  <div class="card">
    For IID Bernoulli(\(p\)):
    \[
    T = \sum_{i=1}^n X_i
    \]
    is sufficient for \(p\).
  </div>

  <p>
    The full dataset is not needed — only the total number of successes.
  </p>

  <p class="muted-mini">
    All information about p is contained in the sum, if the model is correct.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Example: Normal model</h2>
  </div>

  <div class="card">
    If \(X_i \sim N(\mu, \sigma^2)\) with known variance,
    the sample mean \(\bar{X}\) is sufficient for \(\mu\).
  </div>

  <p class="muted-mini">
    Again, the data reduce to a lower-dimensional summary.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Formal definition</h2>
  </div>

  <div class="card">
    A statistic T(X) is sufficient for θ if the conditional distribution of the data X given T(X) does not depend on θ.
  </div>

  <p>
    Check it for three Bernoulli observations with a sum of 2. The possible samples are 110, 101 and 011.
    Each has probability p²(1 − p), so given the sum each has conditional probability 1/3. The value of p has disappeared:
    once the sum is known, the order carries no information about p.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) The factorization theorem</h2>
  </div>

  <div class="card">
    T(X) is sufficient for θ if and only if the joint density (or probability) can be written as
    \[
    f(x;\theta) = g(T(x);\theta)\,h(x),
    \]
    where h does not depend on θ.
  </div>

  <div class="card">
    <strong>Poisson example.</strong> With s the sum of the n observations,
    \[
    f(x;\lambda)
    =
    \underbrace{e^{-n\lambda}\lambda^{s}}_{g(s;\,\lambda)}
    \cdot
    \underbrace{\frac{1}{\prod x_i!}}_{h(x)}.
    \]
    So the sum is sufficient for λ.
  </div>

  <div class="card">
    <strong>Normal example.</strong> If both μ and σ² are unknown, the pair (X̄, S²) is sufficient. X̄ alone is not enough.
  </div>

  <p>
    <strong>Why it works (discrete case).</strong> Divide f(x; θ) by the probability of T = t, which is g(t; θ) times the sum of h over all samples with T = t.
    The factor g cancels, and the conditional probability h(x)/Σh is free of θ.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) Why sufficiency matters</h2>
  </div>

  <div class="grid grid-2">
    <div class="card"><h3>Data reduction</h3><p style="margin:0;">Keep T and drop the rest without losing information about θ.</p></div>
    <div class="card"><h3>Likelihood structure</h3><p style="margin:0;">By the factorization theorem the likelihood always depends on the data only through T, up to a factor that does not involve θ. A unique MLE is therefore a function of T.</p></div>
    <div class="card"><h3>Better estimators</h3><p style="margin:0;">Rao–Blackwell: replace an unbiased estimator by its conditional expectation given T. It stays unbiased, and its variance never increases.</p></div>
    <div class="card"><h3>Dependence on the model</h3><p style="margin:0;">T is sufficient only if the model is right. Keep the raw data to check the model.</p></div>
  </div>

  <p>
    <strong>Rao–Blackwell in action.</strong> For n Bernoulli observations, the first observation alone is unbiased for p, with variance p(1 − p).
    Its conditional expectation given the sum T is T/n, the sample proportion, with variance p(1 − p)/n. One poor estimator becomes the best unbiased one.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Understand the intuition of sufficiency</li>
        <li>See examples in Bernoulli and Normal models</li>
        <li>Recognize its role in efficiency theory</li>
        <li>Prepare for Fisher information</li>
      </ul>
    </div>
  </div>
</section>

<!-- ✅ Next + Previous navigation -->
<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next block</h2>
      <p style="margin:0;">
        We now formalize information and derive
        efficiency bounds using Fisher information.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/fisher-information-and-efficiency/">
          Continue to Block 5 — Fisher Information →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/estimator-properties/efficiency-and-comparing-estimators/" style="color:#1a73e8; text-decoration:underline;">
            Lesson 4: Efficiency and Comparing Estimators
          </a>
        </div>
      </div>
    </div>

  </div>
</section>