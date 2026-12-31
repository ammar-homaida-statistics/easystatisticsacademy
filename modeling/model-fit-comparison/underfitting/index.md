---
layout: default
title: Underfitting
seo_title: "Underfitting in Statistical Models"
description: Learn what underfitting is, why overly simple models can fail to capture important patterns, and how underfitting differs from overfitting.
permalink: /modeling/model-fit-comparison/underfitting/
sidebar: false
learning_resource: true
translation_pair: underfitting
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_modeling_model_fit_lesson_v0";

  try { localStorage.setItem(KEY, JSON.stringify({
    url: "/modeling/model-fit-comparison/underfitting/",
    label: "Underfitting",
    ts: Date.now()
  })); } catch (error) { /* Browsing without storage remains functional. */ }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Modeling</span>
      <span class="badge">Block 6</span>
      <span class="badge">Model Fit & Comparison</span>
      <span class="badge">Underfitting</span>
    </div>

    <h1>Underfitting</h1>

    <p><a href="/ar/modeling/model-fit-comparison/underfitting/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: نقص الملاءمة</a></p>

    {% include lab-noscript.html %}

    <p class="lead">
      While overfitting occurs when a model is too complex, the opposite problem occurs when a model is too simple.
    </p>

    <p class="lead">
      Underfitting happens when a model fails to capture important patterns in the data, leading to poor performance even on the data used to fit the model.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/modeling/model-fit-comparison/overfitting/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/modeling/model-fit-comparison/train-vs-test/">
         Next: Train vs Test Performance →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>What Is Underfitting?</h2>

    <p>
      Underfitting occurs when a model is too simple to adequately represent the relationships present in the data.
    </p>

    <p>
      Important patterns remain unexplained because the model lacks sufficient flexibility.
    </p>

    <p>
      As a result, predictions are often poor and substantial variation remains unexplained.
    </p>

    <div class="concept-box">

      <strong>Main idea:</strong>

      <p>
        Underfitting happens when a model is not complex enough to capture meaningful structure in the data.
      </p>

    </div>

    <h2>Why Underfitting Matters</h2>

    <p>
      Statistical models are intended to represent important relationships.
    </p>

    <p>
      If a model is too simplistic, it may ignore valuable information and produce inaccurate conclusions.
    </p>

    <p>
      Underfitting can therefore limit both explanation and prediction.
    </p>

    <h2>An Everyday Analogy</h2>

    <p>
      Imagine trying to describe an entire city using only one sentence.
    </p>

    <p>
      The description may be simple, but it would fail to capture most important details.
    </p>

    <p>
      Underfitted models behave similarly by oversimplifying reality.
    </p>

    <div class="concept-box">

      <strong>Key insight:</strong>

      <p>
        Underfitting occurs when simplicity becomes so extreme that important patterns are lost.
      </p>

    </div>

    <h2>How Underfitting Happens</h2>

    <p>
      Several situations can produce underfitting:
    </p>

    <ul class="bullets">

      <li>Too few predictors</li>

      <li>Ignoring important variables</li>

      <li>Using an overly restrictive model form</li>

      <li>Failing to account for nonlinear relationships</li>

      <li>Oversimplifying a complex process</li>

    </ul>

    <p>
      In each case, the model lacks the flexibility needed to represent the data adequately.
    </p>

    <h2>A Simple Example</h2>

    <p>
      Suppose the true relationship between study hours and exam scores exhibits a curved pattern.
    </p>

    <p>
      A model that forces a straight-line relationship may miss important features of the data.
    </p>

    <p>
      The resulting predictions may be systematically inaccurate.
    </p>

    <h2>Underfitting and Residuals</h2>

    <p>
      Underfitted models often leave large residuals because substantial information remains unexplained.
    </p>

    <p>
      Residual plots may reveal clear patterns that indicate the model is missing important structure.
    </p>

    <p>
      These patterns are often visible even on the training data.
    </p>

    <h2>Training Performance Is Poor</h2>

    <p>
      One of the defining features of underfitting is weak performance on the training data itself.
    </p>

    <p>
      Unlike overfitting, which often excels on training data, underfitting struggles even before new data are considered.
    </p>

    <p>
      But weak performance alone does not prove underfitting. If the outcome contains much noise, even the correct model performs weakly. Suppose y = x + 3ε, where x and ε are independent with variance 1. The correct model, a straight line, explains only 1/(1 + 9) = 10% of the variance, in training data and in new data. No better model exists.
    </p>

    <div class="concept-box">

      <strong>Important warning:</strong>

      <p>
        If a model performs poorly on the data used to fit it, it is unlikely to perform well on new data.
      </p>

    </div>

    <h2>Underfitting and R-Squared</h2>

    <p>
      Underfitted models often produce relatively low R-squared values because much of the outcome variation remains unexplained.
    </p>

    <p>
      The model simply fails to capture important predictive information.
    </p>

    <p>
      However, R-squared alone is not sufficient to diagnose underfitting.
    </p>

    <h2>Signs of Underfitting</h2>

    <p>
      Common indicators include:
    </p>

    <ul class="bullets">

      <li>Poor training performance</li>

      <li>Large residuals</li>

      <li>Low explanatory power</li>

      <li>Visible patterns in residual plots</li>

      <li>Consistently inaccurate predictions</li>

    </ul>

    <p>
      Only the visible patterns point directly to a model that is too simple. Large residuals and low explanatory power can also come from noise that no model can remove. To tell the two apart, look at the residual plots and check whether a more flexible model predicts new data better.
    </p>

    <h2>Underfitting vs Overfitting</h2>

    <div class="table-wrap">

      <table>
<caption>Underfitting and overfitting compared</caption>

        <thead>
          <tr>
            <th scope="col">Feature</th>
            <th scope="col">Underfitting</th>
            <th scope="col">Overfitting</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>Model complexity</td>
            <td>Too low</td>
            <td>Too high</td>
          </tr>

          <tr>
            <td>Training performance</td>
            <td>Poor</td>
            <td>Excellent</td>
          </tr>

          <tr>
            <td>Generalization</td>
            <td>Poor</td>
            <td>Poor</td>
          </tr>

          <tr>
            <td>Main problem</td>
            <td>Misses signal</td>
            <td>Learns noise</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>The Bias–Variance Perspective</h2>

    <p>
      Underfitting is often associated with high bias.
    </p>

    <p>
      The model makes overly strong simplifying assumptions that prevent it from capturing important relationships.
    </p>

    <p>
      Overfitting, by contrast, is often associated with high variance.
    </p>

    <p>
      For a new observation Y = f(x₀) + ε at a point x₀, where the noise ε has mean 0 and variance σ² and is independent of the training data, the expected squared prediction error of a fitted curve f̂ splits into three parts:
    </p>

    \[
    \mathbb{E}\big[(Y - \hat{f}(x_0))^2\big] = \sigma^2 + \big(f(x_0) - \mathbb{E}[\hat{f}(x_0)]\big)^2 + \operatorname{Var}\big(\hat{f}(x_0)\big)
    \]

    <p>
      The expectations are taken over new training samples. The first term is irreducible noise that no model can remove. The second is the <strong>squared bias</strong>: how far the average fitted curve sits from the truth. The third is the <strong>variance</strong>: how much the fitted curve changes from one training sample to another. Averaging over x₀ gives the same decomposition for the whole range of x.
    </p>

    <!-- BIAS-VARIANCE EXPLORER -->
    <div class="concept-box" id="esa-bv-lab" aria-labelledby="esa-bv-title" style="min-width:0;overflow-wrap:anywhere">
      <h3 id="esa-bv-title">Interactive Explorer: Squared Bias, Variance and Expected Error</h3>
      <p>The explorer draws n values of x uniformly on [−1, 1] and then keeps them fixed. The true curve is f(x) = sin(πx) and new responses are y = f(x) + σ·ε with ε standard normal. For each polynomial degree from 0 to 8 it computes, exactly, the squared bias and the variance of the least-squares fit averaged over x in [−1, 1], and their sum with σ². As a check, it also fits 500 simulated training samples on the same x values and estimates squared bias and variance from those fits. The same seed always gives the same results.</p>
      <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
        <label style="flex:1 1 110px">Sample size n
          <input id="esa-bv-n" type="number" min="20" max="200" step="1" value="30" dir="ltr" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 110px">Noise SD σ
          <input id="esa-bv-sigma" type="number" min="0.05" max="2" step="0.05" value="0.3" dir="ltr" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 110px">Seed
          <input id="esa-bv-seed" type="number" min="1" max="999999" step="1" value="111" dir="ltr" style="width:100%;max-width:130px"></label>
        <button type="button" class="btn" id="esa-bv-run">Calculate</button>
        <button type="button" class="btn btn-outline" id="esa-bv-new">New seed</button>
        <button type="button" class="btn btn-outline" id="esa-bv-reset">Reset</button>
      </div>
      <p id="esa-bv-status" role="status" aria-live="polite"></p>
      <figure style="margin:0;max-width:420px">
        <svg id="esa-bv-chart" viewBox="0 0 360 210" role="img" aria-label="Squared bias, variance and expected prediction error by polynomial degree" dir="ltr" style="width:100%;height:auto"></svg>
        <figcaption>Thick line with dots: squared bias. Dashed: variance. Thin line: expected prediction error, with a circle at its minimum. Dotted horizontal line: noise variance σ². Horizontal axis: polynomial degree. An arrow at the top marks an expected error above the plotted range.</figcaption>
      </figure>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Bias-variance decomposition for each polynomial degree">
        <table style="min-width:560px;width:100%">
          <caption>Exact decomposition by degree (★ marks the smallest expected error) and the Monte Carlo check from 500 simulated samples</caption>
          <thead><tr><th scope="col">Degree</th><th scope="col">Squared bias</th><th scope="col">Variance</th><th scope="col">Noise σ²</th><th scope="col">Expected error</th><th scope="col">Simulated squared bias</th><th scope="col">Simulated variance</th></tr></thead>
          <tbody id="esa-bv-table" dir="ltr"></tbody>
        </table>
      </div>
      <p>With the default settings (n = 30, σ = 0.3, seed 111), the squared bias falls from 0.513 for a constant (degree 0) to 0.006 at degree 3 and is essentially zero from degree 5 on. The variance rises steadily, from 0.003 to 0.063 at degree 8. The expected error is smallest at degree 3: 0.108 = 0.090 + 0.006 + 0.012. Degrees 0 to 2 underfit: their expected error is at least 0.298, almost three times the minimum, and nearly all of the extra error is squared bias. Because sin(πx) is an odd function, even-degree terms add almost nothing, and the squared bias at degree 2 (0.207) is even slightly above degree 1 (0.202): least squares fits the 30 observed x values, not the whole interval. The simulation agrees with the exact values (at degree 3: 0.0060 and 0.0125 against 0.0057 and 0.0123).</p>
      <p>Over seeds 1 to 1000 with the same settings, degree 3 had the smallest expected error for every one of the 1000 designs. The average squared bias was 0.517 at degree 0 and 0.006 at degree 3, and the average variance at degree 3 was 0.015. At degree 8 a few designs with sparse points near ±1 made the variance very large (mean 3.57 across seeds). The exact values were checked against NumPy least squares and SciPy numerical integration (largest difference below 10<sup>−10</sup>), and the simulated values were reproduced independently.</p>
    </div>
    <script src="/js/bias-variance-lab.js" defer></script>

    <h2>How Analysts Respond</h2>

    <p>
      When underfitting is detected, analysts often increase model flexibility.
    </p>

    <p>
      Possible strategies include:
    </p>

    <ul class="bullets">

      <li>Adding relevant predictors</li>

      <li>Including interaction terms</li>

      <li>Adding polynomial terms</li>

      <li>Using more flexible models</li>

      <li>Improving feature selection</li>

    </ul>

    <p>
      The goal is to better capture meaningful patterns in the data.
    </p>

    <h2>Balancing Simplicity and Complexity</h2>

    <p>
      Good modeling involves finding a balance.
    </p>

    <p>
      Models should be:
    </p>

    <ul class="bullets">

      <li>Complex enough to capture important patterns</li>

      <li>Simple enough to generalize well</li>

    </ul>

    <p>
      Both extremes create problems.
    </p>

    <h2>The Model Complexity Curve</h2>

    <p>
      As model complexity increases:
    </p>

    <ul class="bullets">

      <li>Underfitting decreases</li>

      <li>Fit improves initially</li>

      <li>Overfitting eventually becomes a risk</li>

    </ul>

    <p>
      The best models typically occupy a middle ground between these extremes.
    </p>

    <div class="concept-box">

      <strong>Important perspective:</strong>

      <p>
        The goal of model building is not maximum simplicity or maximum complexity. It is finding the level of complexity that captures signal without memorizing noise.
      </p>

    </div>

    <h2>Why Underfitting Is Sometimes Overlooked</h2>

    <p>
      Discussions of model quality often focus heavily on overfitting.
    </p>

    <p>
      However, underfitting can be equally harmful because it prevents models from learning meaningful relationships in the first place.
    </p>

    <p>
      Effective model evaluation must consider both risks.
    </p>

    <h2>The Bigger Picture</h2>

    <p>
      Underfitting represents one side of the model complexity trade-off.
    </p>

    <p>
      When a model is too simple, it fails to capture important patterns and performs poorly even on training data.
    </p>

    <p>
      Understanding underfitting helps analysts build models that are flexible enough to learn meaningful relationships while still maintaining strong generalization.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        Underfitting occurs when a model is too simple to capture important structure in the data. Such models often perform poorly on both training and future data because they miss meaningful patterns.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      Overfitting and underfitting are often revealed by comparing performance on different datasets.
    </p>

    <p>
      Analysts commonly compare training performance with performance on unseen test data to evaluate generalization.
    </p>

    <p>
      The next lesson introduces train-versus-test performance and explains how this comparison helps identify whether a model is learning meaningful patterns or merely adapting to a specific dataset.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Underfitting occurs when a model is too simple to capture important patterns</li>

        <li>Underfitted models often perform poorly even on training data</li>

        <li>Visible residual patterns are the clearest warning sign; large residuals alone can also be noise</li>

        <li>Missing predictors and restrictive model forms can cause underfitting</li>

        <li>Underfitting is often associated with high bias</li>

        <li>Both underfitting and overfitting reduce model usefulness</li>

        <li>Model complexity should balance flexibility and generalization</li>

        <li>Effective models avoid both extremes of the complexity spectrum</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/modeling/model-fit-comparison/overfitting/">
         ← Previous: Overfitting
      </a>

      <a class="btn"
         href="/modeling/model-fit-comparison/train-vs-test/">
         Next: Train vs Test Performance →
      </a>

    </div>

  </div>

</section>