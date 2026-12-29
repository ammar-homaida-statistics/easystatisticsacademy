---
layout: default
title: "Choosing and Evaluating a Model: Nested Cross-Validation"
description: "Why the best cross-validation result is too good, how nested cross-validation separates choosing from evaluating, and what to report. With a lab."
permalink: /machine-learning/cross-validation/nested-cross-validation/
sidebar: false
learning_resource: true
translation_pair: nested-cross-validation
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">Machine Learning, Block 5</span>
        <span class="badge">Lesson 3</span>
        <span class="badge">Model choice</span>
        <span class="badge">Interactive lab</span>
      </div>
      <h1>Choosing and Evaluating a Model: Nested Cross-Validation</h1>
      <p><a href="/ar/machine-learning/cross-validation/nested-cross-validation/" lang="ar" dir="rtl">اقرأ بالعربية: اختيار النموذج وتقييمه: التحقق المتقاطع المتداخل</a></p>
      {% include lab-noscript.html %}
      <p class="lead">Cross-validation is a good way to choose a model. The error of the winner is not a good way to describe it.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/machine-learning/cross-validation/">Back to the block</a>
        <a class="btn btn-outline" href="/machine-learning/">Machine Learning home</a>
      </div>
      <p class="muted-mini">The lab simulates 200 datasets in your browser.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) The winner was also lucky</h2>
  </div>

  <p>You compare 50 models by cross-validation and take the one with the smallest error. Each of the 50 results contains some chance. The smallest one belongs to a model that is good, or lucky, or both. For the estimated errors of m models,</p>

  <div class="card">
  \[
  \mathbb{E}\left[\min_{j}\widehat{\text{Err}}_j\right]\le\min_{j}\mathbb{E}\left[\widehat{\text{Err}}_j\right]
  \]
  </div>

  <p>So the smallest value is too small on average, even if every single estimate is fair. This is a different problem from the one in <a href="/machine-learning/split-and-leakage/preprocessing-inside-the-split/">Preprocessing Inside the Split</a>: here each model was validated correctly. Only the comparison used up the result.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) Interactive lab</h2>
  </div>

  <p>Each candidate model is a straight line with its own predictor. Only the first predictor can have an effect; all others are noise. The error variance is 1, so no model can have a true error below 1. The lab chooses the candidate with the smallest 5-fold cross-validation error and compares this error with the exact error on new cases.</p>

  <div class="card" id="esa-nest-lab" aria-labelledby="esa-nest-title" style="min-width:0;overflow-wrap:anywhere">
    <h3 id="esa-nest-title">The best of many models</h3>
    <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
      <label style="flex:1 1 130px">Cases
        <input id="esa-nest-n" type="number" min="20" max="200" step="10" value="50" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">Candidate models
        <input id="esa-nest-m" type="number" min="1" max="200" step="1" value="50" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">Effect of the first predictor
        <input id="esa-nest-effect" type="number" min="0" max="1" step="any" value="0" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">Seed
        <input id="esa-nest-seed" type="number" min="1" max="999999" step="1" value="149" style="display:block;width:100%;max-width:130px"></label>
      <button type="button" class="btn" id="esa-nest-new">New datasets</button>
      <button type="button" class="btn btn-outline" id="esa-nest-reset">Reset</button>
    </div>
    <p id="esa-nest-status" role="status" aria-live="polite"></p>
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Mean squared error, averaged over 200 datasets</caption>
      <thead><tr><th scope="col">Value</th><th scope="col">Error</th></tr></thead>
      <tbody id="esa-nest-table"></tbody>
    </table>
    <figure style="margin:0;max-width:420px">
      <svg id="esa-nest-chart" viewBox="0 0 360 134" role="img" aria-label="Mean squared error of the four values" style="width:100%;height:auto"></svg>
      <figcaption>Bars in the order of the table.</figcaption>
    </figure>
    <p><strong>Try this:</strong></p>
    <ul class="bullets">
      <li>Start with the default values. All 50 predictors are useless. The smallest cross-validation error is 0.945, but the true error is 1.144. That is worse than using no predictor at all: 1.021.</li>
      <li>Set the candidate models to 1. Nothing is chosen, and cross-validation is close to the truth: 1.044 and 1.040.</li>
      <li>Set them to 200. The promise becomes better (0.886) and the truth worse (1.194).</li>
      <li>Reset and set the effect to 0.5. The right predictor is now chosen in 69% of the datasets, and choosing pays: 1.163 instead of 1.274. The smallest error, 1.046, is still too good.</li>
    </ul>
  </div>
  <script src="/js/nested-cv-lab.js" defer></script>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) Nested cross-validation</h2>
  </div>

  <p>The remedy follows from the rule of Lesson 1: choosing is a step that learns from the data, so it must be repeated in every fold.</p>

  <ol class="bullets">
    <li><strong>Outer loop:</strong> leave out one fold for evaluation.</li>
    <li><strong>Inner loop:</strong> compare all candidates by cross-validation within the remaining cases, and choose the best.</li>
    <li>Fit the chosen model to the remaining cases and predict the fold that was left out.</li>
    <li>Repeat for every outer fold and average the errors.</li>
    <li>For the final model, run the inner loop once on all cases.</li>
  </ol>

  <p>Different outer folds may choose different models. That is not a mistake. The result describes the procedure “choose the best of these candidates and fit it”, not one particular model. If the choice changes from fold to fold, the data do not clearly prefer one candidate, and this is worth reporting.</p>

  <p>In the lab, nested cross-validation gives 1.202 with the default values, a little above the truth of 1.144, because each outer fold uses only 40 of the 50 cases. Varma and Simon (2006) found the same pattern for classifiers of gene-expression data: the error of the tuned winner was clearly too small, and nested cross-validation came very close to the error on independent data.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) When is it needed?</h2>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="What to use for which purpose">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">Purpose</th><th scope="col">What to use</th></tr></thead>
      <tbody>
        <tr><th scope="row">Evaluate one model fixed in advance</th><td>cross-validation</td></tr>
        <tr><th scope="row">Choose a model, without a claim about its error</th><td>cross-validation</td></tr>
        <tr><th scope="row">Choose a model and report its error</th><td>nested cross-validation, or a test set used once</td></tr>
      </tbody>
    </table>
  </div>

  <p>The bias grows with the number of candidates and shrinks with the number of cases. With three candidates and thousands of cases it may not matter. With 200 candidates and 50 cases it can turn noise into a discovery.</p>

  <div class="card"><strong>Report:</strong> the number of candidates and settings compared, the kind and number of folds in both loops, whether groups were kept together, the nested error, and the error of a simple baseline.</div>

</section>

<section class="section">
  <div class="section-head">
    <h2>Reference</h2>
  </div>

  <ul class="bullets">
    <li><span dir="ltr">Varma S, Simon R (2006). Bias in error estimation when using cross-validation for model selection. <em>BMC Bioinformatics</em> 7, 91.</span></li>
  </ul>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Explain why the smallest error is too small</li>
        <li>Describe the outer and the inner loop</li>
        <li>Decide when nested cross-validation is needed</li>
        <li>Report a model search honestly</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next</h2>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/machine-learning/model-comparison/">Block 6: Model Comparison &amp; Baselines</a>
        <a class="btn btn-outline" href="/modeling/case-study/">Case study: a model tested on new nests</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">Previous</div>
        <div class="mini-body"><a href="/machine-learning/cross-validation/repeated-and-grouped-cross-validation/">Lesson 2: Repeated, Stratified and Grouped Cross-Validation</a></div>
      </div>
    </div>
  </div>
</section>
