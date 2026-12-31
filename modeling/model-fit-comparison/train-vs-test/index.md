---
layout: default
title: Train vs Test Performance
description: Learn why analysts evaluate models on both training and test data, how train-test comparisons reveal overfitting, and why generalization is the ultimate goal of modeling.
permalink: /modeling/model-fit-comparison/train-vs-test/
sidebar: false
learning_resource: true
translation_pair: train-vs-test
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_modeling_model_fit_lesson_v0";

  try { localStorage.setItem(KEY, JSON.stringify({
    url: "/modeling/model-fit-comparison/train-vs-test/",
    label: "Train vs Test Performance",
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
      <span class="badge">Generalization</span>
    </div>

    <h1>Train vs Test Performance</h1>


    <p><a href="/ar/modeling/model-fit-comparison/train-vs-test/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: أداء التدريب مقابل أداء الاختبار</a></p>

    {% include lab-noscript.html %}

    <p class="lead">
      A model's performance on the data used to build it is only part of the story.
    </p>

    <p class="lead">
      The real challenge is determining whether the model performs well on new observations that it has never seen before.
    </p>

    <p class="lead">
      Comparing training and test performance is one of the most important tools for evaluating model quality.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/modeling/model-fit-comparison/underfitting/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/modeling/model-fit-comparison/model-comparison/">
         Next: Model Comparison →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>Why Training Performance Is Not Enough</h2>

    <p>
      Every model is designed using a particular dataset.
    </p>

    <p>
      Because the model has already seen those observations, strong performance on that dataset is not surprising.
    </p>

    <p>
      The more important question is whether the model can make accurate predictions for future observations.
    </p>

    <div class="concept-box">

      <strong>Main idea:</strong>

      <p>
        Good models do not simply fit existing data—they generalize to new data.
      </p>

    </div>

    <h2>Training Data</h2>

    <p>
      Training data are the observations used to estimate model parameters.
    </p>

    <p>
      During training, the model learns relationships between predictors and outcomes.
    </p>

    <p>
      Model coefficients are calculated from these observations.
    </p>

    <h2>Test Data</h2>

    <p>
      Test data consist of observations that are not used during model fitting.
    </p>

    <p>
      After the model has been trained, analysts evaluate performance on this separate dataset.
    </p>

    <p>
      This provides a more realistic estimate of future performance.
    </p>

    <h2>The Core Idea</h2>

    <p>
      The model learns from one dataset and is evaluated on another.
    </p>

    <p>
      If performance remains strong on both datasets, the model is more likely to have learned meaningful patterns.
    </p>

    <p>
      If performance drops substantially, overfitting may be present.
    </p>

    <div class="concept-box">

      <strong>Key insight:</strong>

      <p>
        Test performance is usually a better indicator of future usefulness than training performance.
      </p>

    </div>

    <h2>A Simple Example</h2>

    <p>
      Suppose a dataset contains 1,000 observations.
    </p>

    <p>
      An analyst may:
    </p>

    <ul class="bullets">

      <li>Use 800 observations for training</li>

      <li>Reserve 200 observations for testing</li>

    </ul>

    <p>
      The model is fitted using the training set and evaluated using the test set.
    </p>

    <h2>Why Separate Data Matter</h2>

    <p>
      Evaluating performance on training data can create an overly optimistic impression.
    </p>

    <p>
      The model has already adapted to those observations.
    </p>

    <p>
      Test data provide a more independent evaluation.
    </p>

    <h2>Overfitting Revealed</h2>

    <p>
      Train-test comparisons are especially useful for detecting overfitting.
    </p>

    <p>
      Overfitted models often show:
    </p>

    <ul class="bullets">

      <li>Excellent training performance</li>

      <li>Much worse test performance</li>

    </ul>

    <p>
      A gap alone does not prove overfitting, because on average a fitted model does somewhat better on its own training data than on new data. A model overfits if a simpler model predicts new data better.
    </p>

    <h2>Underfitting Revealed</h2>

    <p>
      Underfitted models often perform poorly on both training and test data.
    </p>

    <p>
      Because the model is too simple, it cannot capture important relationships even in the training dataset.
    </p>

    <p>
      Test performance is similarly weak.
    </p>

    <h2>Three Common Scenarios</h2>

    <div class="table-wrap">

      <table>
<caption>Training and test performance in three scenarios</caption>

        <thead>
          <tr>
            <th scope="col">Training Performance</th>
            <th scope="col">Test Performance</th>
            <th scope="col">Interpretation</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>High</td>
            <td>High</td>
            <td>Good generalization</td>
          </tr>

          <tr>
            <td>High</td>
            <td>Low</td>
            <td>Overfitting is likely; compare with a simpler model</td>
          </tr>

          <tr>
            <td>Low</td>
            <td>Low</td>
            <td>Underfitting, or an outcome with much noise</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>Visualizing the Idea</h2>

    <!-- TRAIN/TEST ERROR EXPLORER -->
    <div class="concept-box" id="esa-tt-lab" aria-labelledby="esa-tt-title" style="min-width:0;overflow-wrap:anywhere">
      <h3 id="esa-tt-title">Interactive Explorer: Training Error, Test Error and Cross-Validation</h3>
      <p>The explorer simulates n observations with x uniform on [−1, 1] and y = sin(πx) + σ·ε, where ε is standard normal. It fits polynomials of degree 0 to 8 by least squares. One random split puts a quarter of the observations in a <strong>holdout test set</strong> and fits on the rest. Separately, <strong>5-fold cross-validation</strong> fits each degree five times, each time predicting the fold that was left out. Because the simulation knows the true curve, it also reports the <strong>true expected error</strong> of each fitted curve on new data, σ² plus the average squared distance between the true and fitted curves. The same seeds always give the same results.</p>
      <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
        <label style="flex:1 1 110px">Sample size n
          <input id="esa-tt-n" type="number" min="20" max="200" step="1" value="30" dir="ltr" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 110px">Noise SD σ
          <input id="esa-tt-sigma" type="number" min="0.05" max="2" step="0.05" value="0.3" dir="ltr" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 110px">Data seed
          <input id="esa-tt-seed" type="number" min="1" max="999999" step="1" value="111" dir="ltr" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 110px">Split seed
          <input id="esa-tt-split" type="number" min="1" max="999999" step="1" value="1" dir="ltr" style="width:100%;max-width:130px"></label>
        <button type="button" class="btn" id="esa-tt-run">Calculate</button>
        <button type="button" class="btn btn-outline" id="esa-tt-new">New split</button>
        <button type="button" class="btn btn-outline" id="esa-tt-reset">Reset</button>
      </div>
      <p id="esa-tt-status" role="status" aria-live="polite"></p>
      <figure style="margin:0;max-width:420px">
        <svg id="esa-tt-chart" viewBox="0 0 360 210" role="img" aria-label="Training, holdout test, cross-validation and true expected error by polynomial degree" dir="ltr" style="width:100%;height:auto"></svg>
        <figcaption>Thick line with dots: training MSE. Dashed: holdout test MSE. Dotted: 5-fold cross-validation MSE. Thin line: true expected error. Horizontal axis: polynomial degree. An arrow at the top marks a test error above the plotted range.</figcaption>
      </figure>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Error estimates for each polynomial degree">
        <table style="min-width:480px;width:100%">
          <caption>Mean squared error by degree for this split: ★ marks the degree each column would choose</caption>
          <thead><tr><th scope="col">Degree</th><th scope="col">Training</th><th scope="col">Holdout test</th><th scope="col">5-fold CV</th><th scope="col">True expected error</th></tr></thead>
          <tbody id="esa-tt-table" dir="ltr"></tbody>
        </table>
      </div>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Chosen degree over 100 different splits of the same data">
        <table style="min-width:300px;width:100%">
          <caption>Same data, 100 different random splits (split seeds 1 to 100): how often each degree is chosen</caption>
          <thead><tr><th scope="col">Degree</th><th scope="col">Holdout test</th><th scope="col">5-fold CV</th></tr></thead>
          <tbody id="esa-tt-var" dir="ltr"></tbody>
        </table>
      </div>
      <p>Training error falls at every degree, so it always prefers the most complex model. With the default settings (n = 30, σ = 0.3, data seed 111, split seed 1), the 8 test points favour degree 5 with a test MSE of 0.039. That is below the noise variance σ² = 0.09, so it is too optimistic: the true expected error of that fit is 0.101. Cross-validation picks degree 3 (CV MSE 0.099), and the fitted degree-3 curve has a true error of 0.102, almost the same as degree 5. Across 100 splits of the same 30 observations, the holdout choice ranges from degree 1 to degree 7, while cross-validation stays between degrees 3 and 6.</p>
      <p>Over data seeds 1 to 1000 with the same settings and split seed 1, the average true error was U-shaped with its minimum at degree 3 (0.122). The holdout split chose degree 3 for 32% of the datasets and cross-validation for 57%. On average, the degree chosen by the holdout split had a true error 0.32 above the best degree for that dataset, against 0.12 for cross-validation. At degree 3, the holdout estimate varied about 2.5 times as much as the cross-validation estimate (SD 0.105 against 0.042). Every fit was checked against NumPy least squares and every true error against SciPy numerical integration.</p>
    </div>
    <script src="/js/train-test-error-lab.js" defer></script>

    <p>
      The healthiest models typically show strong and relatively similar performance on both datasets.
    </p>

    <h2>The Generalization Gap</h2>

    <p>
      The <strong>generalization error</strong> is a model's expected prediction error on new observations; test error estimates it. The difference between training and test performance is often called the generalization gap.
    </p>

    <p>
      A small gap means that the training error is an honest description of the model. It does not mean that the model is good: a useless model can have a small gap.
    </p>

    <p>
      A large gap alone does not mean that a simpler model is better. Suppose ten independent normal predictors with variance 1 each have a coefficient of 0.5, the noise has variance 1, and 60 cases are used for training. A model with only one of the predictors has expected errors of 3.14 in training and 3.36 on new cases, a gap of 0.22. The model with all ten has 0.82 and 1.23, a larger gap of 0.41, and yet it predicts far better. Compare models by their error on new data, not by the gap.
    </p>

    <h2>Choosing Performance Metrics</h2>

    <p>
      Train and test performance can be evaluated using many measures.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">

      <li>R-squared</li>

      <li>Mean squared error (MSE)</li>

      <li>Root mean squared error (RMSE)</li>

      <li>Mean absolute error (MAE)</li>

    </ul>

    <p>
      The choice depends on the modeling goal.
    </p>

    <h2>Train-Test Splits</h2>

    <p>
      Different splitting strategies exist.
    </p>

    <p>
      Common examples include:
    </p>

    <ul class="bullets">

      <li>80/20 split</li>

      <li>70/30 split</li>

      <li>75/25 split</li>

    </ul>

    <p>
      The optimal choice depends on sample size and application.
    </p>

    <h2>Limitations of a Single Split</h2>

    <p>
      Results can depend on which observations happen to fall into the training and test sets.
    </p>

    <p>
      A fortunate or unfortunate split may distort performance estimates.
    </p>

    <p>
      This motivates more advanced approaches such as cross-validation. For grouped or time-ordered data and for data leakage, see <a href="/machine-learning/split-and-leakage/">Train/Test Split and Leakage</a>. For the details of the method, see <a href="/machine-learning/cross-validation/">Cross-Validation</a>.
    </p>

    <h2>Cross-Validation</h2>

    <p>
      Cross-validation repeatedly creates different training and validation subsets.
    </p>

    <p>
      Performance is averaged across many evaluations.
    </p>

    <p>
      This often provides a more stable estimate of generalization ability than a single train-test split.
    </p>

    <div class="concept-box">

      <strong>Important perspective:</strong>

      <p>
        A model should be judged by how well it predicts data it has not seen, not merely by how well it explains data it already knows.
      </p>

    </div>

    <h2>Why This Matters in Practice</h2>

    <p>
      Many real-world applications depend on future performance:
    </p>

    <ul class="bullets">

      <li>Business forecasting</li>

      <li>Medical prediction models</li>

      <li>Risk assessment</li>

      <li>Machine learning systems</li>

    </ul>

    <p>
      Strong training performance alone provides little value if future predictions are inaccurate.
    </p>

    <h2>Train vs Test and Model Selection</h2>

    <p>
      When comparing multiple models, analysts often prioritize models with stronger test performance rather than models with the highest training performance.
    </p>

    <p>
      This encourages models that generalize effectively, but it uses up the test data. The test result of the chosen model is then too good on average. If 20 useless classifiers guess the classes of 200 test cases, the best of them is right in 56.6% of the cases on average, not in 50%.
    </p>

    <p>
      So choose the model with a validation set or with cross-validation inside the training data, and use the test set once at the end. See <a href="/machine-learning/cross-validation/nested-cross-validation/">Nested Cross-Validation</a>.
    </p>

    <h2>The Bigger Picture</h2>

    <p>
      Statistical modeling is fundamentally about learning relationships that extend beyond the current dataset.
    </p>

    <p>
      Comparing training and test performance helps determine whether a model has learned meaningful structure or simply adapted to a particular sample.
    </p>

    <p>
      This makes train-test evaluation one of the most important tools for assessing model quality.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        Training performance shows how well a model fits known data, while test performance shows how well it generalizes to new data. Strong models perform well on both.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      Analysts rarely evaluate just one model.
    </p>

    <p>
      In practice, multiple candidate models are often compared to determine which best balances fit, complexity, interpretability, and predictive performance.
    </p>

    <p>
      The next lesson introduces model comparison and explores how analysts choose among competing statistical models.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Training data are used to fit models, while test data are used to evaluate them</li>

        <li>Test performance is usually a better indicator of future usefulness than training performance</li>

        <li>Overfitting often appears as high training performance and lower test performance</li>

        <li>Underfitting often produces poor performance on both datasets, but so does a noisy outcome</li>

        <li>The generalization gap reflects differences between training and test performance</li>

        <li>Cross-validation provides a more stable estimate of predictive performance</li>

        <li>Model quality depends on generalization, not just fit to existing data</li>

        <li>Train-test comparisons are central to modern model evaluation</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/modeling/model-fit-comparison/underfitting/">
         ← Previous: Underfitting
      </a>

      <a class="btn"
         href="/modeling/model-fit-comparison/model-comparison/">
         Next: Model Comparison →
      </a>

    </div>

  </div>

</section>