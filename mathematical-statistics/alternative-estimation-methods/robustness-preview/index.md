---
layout: default
title: "5. Robustness (Preview)"
description: "Understand how estimation behaves under model misspecification and why robustness matters."
permalink: /mathematical-statistics/alternative-estimation-methods/robustness-preview/
sidebar: false
learning_resource: true
translation_pair: robustness-preview
---

<!-- Continue-reading tracking -->
<script>
  (function () {
    "use strict";
    try {
    localStorage.setItem(
      "esa_continue_ms_methods_last_lesson_v0",
      JSON.stringify({
        url: "/mathematical-statistics/alternative-estimation-methods/robustness-preview/",
        label: "Lesson 5 — Robustness",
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
        <span class="badge">Lesson 5</span>
        <span class="badge">Robustness</span>
        <span class="badge">Assumptions</span>
      </div>

      <h1>5. Robustness (Preview)</h1>
      <p><a href="/ar/mathematical-statistics/alternative-estimation-methods/robustness-preview/" lang="ar" dir="rtl">اقرأ بالعربية: الحصانة (تمهيد)</a></p>

      <p class="lead">
        Real data rarely satisfy the model assumptions exactly.
        Robustness studies how estimation behaves when models are wrong.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/alternative-estimation-methods/">Back to Block 7</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Good estimators should not break under small violations.
      </p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Understand what robustness means, why assumptions fail in practice,
      and how estimators can remain reliable under deviations.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Models are approximations</h2>
  </div>

  <p>
    Typical assumptions are a particular distribution, independent observations, and one common distribution for all of them. An outlier is not an assumption: it is an observation that fits the assumed model badly.
  </p>
  <p>
    An estimator is <strong>robust</strong> if small departures from the model change its behavior only a little. Robustness always refers to a particular kind of departure.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) One bad value</h2>
  </div>

  <p>
    Take the data 10, 11, 12, 13 and 14, and suppose that 14 is recorded as 140.
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Mean and median before and after one recording error">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>One of five values is wrong</caption>
      <thead><tr><th scope="col">Estimator</th><th scope="col">Correct data</th><th scope="col">With 140</th></tr></thead>
      <tbody>
        <tr><th scope="row">Mean</th><td>12</td><td>37.2</td></tr>
        <tr><th scope="row">Median</th><td>12</td><td>12</td></tr>
      </tbody>
    </table>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Three ways to measure robustness</h2>
  </div>

  <div class="grid grid-2">

    <div class="card">
      <h3>Influence function</h3>
      <p style="margin:0;">
        The effect of a tiny amount of contamination at the point x. For the mean it is x − μ, which has no limit. For the median it is bounded.
      </p>
    </div>

    <div class="card">
      <h3>Breakdown point</h3>
      <p style="margin:0;">
        The smallest share of bad values that can move the estimate without limit. It is 1/n for the mean and about 50% for the median.
      </p>
    </div>

    <div class="card">
      <h3>Efficiency</h3>
      <p style="margin:0;">
        The precision that is lost when the assumed model is true after all.
      </p>
    </div>

  </div>
  <p style="margin-top:.75rem;">
    A 10% trimmed mean removes 10% of the values at each end. It resists bad values up to about 10% of the sample.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) The price of robustness, and its reward</h2>
  </div>

  <p>
    Suppose 90% of the observations are standard normal and 10% come from a normal distribution with the same mean but a larger standard deviation. The table gives n times the large-sample variance.
  </p>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Large-sample variance of mean and median when ten percent of the data have a larger spread">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>10% of the data with a larger SD</caption>
      <thead><tr><th scope="col">SD of the 10%</th><th scope="col">Mean</th><th scope="col">Median</th></tr></thead>
      <tbody>
        <tr><th scope="row">1 (no contamination)</th><td>1.00</td><td>1.57</td></tr>
        <tr><th scope="row">3</th><td>1.80</td><td>1.80</td></tr>
        <tr><th scope="row">5</th><td>3.40</td><td>1.86</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    With clean normal data the median needs about 57% more observations than the mean for the same precision. With 10% contamination at SD 3 the two are equal, and at SD 5 the mean is much worse. Such contamination is hard to see in a plot of a small sample.
  </p>
  <p>
    Huber (1964) proposed an estimator between the two: it treats central observations like the mean and limits the effect of distant ones.
  </p>
  <p class="muted-mini">
    Huber, P. J. (1964). Robust estimation of a location parameter. The Annals of Mathematical Statistics, 35(1), 73–101.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) What robust estimators do not repair</h2>
  </div>

  <div class="card">
    <ul class="bullets">
      <li><strong>Bias in the design.</strong> A median of a biased sample is still biased.</li>
      <li><strong>Dependence.</strong> Independent-data standard errors are wrong for the median too.</li>
      <li><strong>A different question.</strong> For a skewed population the mean and the median are different parameters. Switching estimators changes the target.</li>
      <li><strong>Large contamination.</strong> No location estimator of this kind can be trusted when half of the data are wrong.</li>
    </ul>
  </div>
  <p>
    Report the usual and the robust estimate together. If they differ clearly, find out why before choosing one.
  </p>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Compare the mean and the median under a recording error</li>
        <li>Explain influence, breakdown point and efficiency</li>
        <li>Weigh the cost and the benefit of robust estimators</li>
        <li>Know which problems robustness does not solve</li>
      </ul>
    </div>
  </div>
</section>

<!-- ✅ Final navigation -->
<section class="section section-slim">
  <div class="callout">

    <div class="callout-copy">
      <h2>Next step</h2>
      <p style="margin:0;">
        You have completed the Mathematical Statistics unit.
        Now return to the main section or proceed to Statistical Inference.
      </p>

      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/mathematical-statistics/">
          Back to Mathematical Statistics →
        </a>
      </div>
    </div>

    <div class="callout-side">
      <div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">
        <div class="mini-title" style="color:#1a73e8;">Previous lesson</div>
        <div class="mini-body">
          <a href="/mathematical-statistics/alternative-estimation-methods/shrinkage-intuition-preview/" style="color:#1a73e8; text-decoration:underline;">
            Lesson 4: Shrinkage Intuition
          </a>
        </div>
      </div>
    </div>

  </div>
</section>