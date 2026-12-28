---
layout: default
title: "MAE and RMSE: Errors of Numerical Predictions"
description: "Mean absolute error and root mean squared error can prefer different models. What each rewards, R² on new data, and code in R and Python."
permalink: /machine-learning/evaluation-metrics/mae-and-rmse/
sidebar: false
learning_resource: true
translation_pair: mae-and-rmse
math: true
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">Machine Learning, Block 3</span>
        <span class="badge">Lesson 3</span>
        <span class="badge">Regression</span>
        <span class="badge">R and Python</span>
      </div>
      <h1>MAE and RMSE: Errors of Numerical Predictions</h1>
      <p><a href="/ar/machine-learning/evaluation-metrics/mae-and-rmse/" lang="ar" dir="rtl">اقرأ بالعربية: MAE وRMSE: أخطاء التنبؤات العددية</a></p>
      <noscript><p class="muted-mini">Without JavaScript the R and Python versions appear one below the other.</p></noscript>
      <p class="lead">Two models can swap places when the metric changes. Choose the metric before you see the results.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/machine-learning/evaluation-metrics/">Back to the block</a>
        <a class="btn btn-outline" href="/machine-learning/">Machine Learning home</a>
      </div>
      <p class="muted-mini">The prices are an invented example.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Two averages of the same errors</h2>
  </div>

  <p>The prediction error is the actual value minus the predicted value. Two summaries are common, the mean absolute error and the root mean squared error:</p>

  <div class="card">
  \[
  \text{MAE}=\frac{1}{n}\sum_{i=1}^{n}|y_i-\hat y_i|
  \]
  </div>

  <div class="card">
  \[
  \text{RMSE}=\sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2}
  \]
  </div>

  <p>Both have the unit of the outcome. The RMSE is never smaller than the MAE, and the two are equal only if all errors have the same absolute size. For normal errors with mean 0, the RMSE is about 1.25 times the MAE in large samples.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) They can disagree about the better model</h2>
  </div>

  <p>Two models predict the prices of five flats, in thousand dollars. The baseline predicts the mean price of the training data, 15, for every flat.</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Actual and predicted prices of five flats">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Prices (thousand dollars)</caption>
      <thead><tr><th scope="col">Actual</th><th scope="col">Model A</th><th scope="col">Model B</th><th scope="col">Baseline</th></tr></thead>
      <tbody>
        <tr><th scope="row">10</th><td>12</td><td>10</td><td>15</td></tr>
        <tr><th scope="row">12</th><td>10</td><td>12</td><td>15</td></tr>
        <tr><th scope="row">14</th><td>16</td><td>14</td><td>15</td></tr>
        <tr><th scope="row">16</th><td>14</td><td>16</td><td>15</td></tr>
        <tr><th scope="row">18</th><td>20</td><td>25</td><td>15</td></tr>
      </tbody>
    </table>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Error summaries of two models and a baseline">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Which model is better?</caption>
      <thead><tr><th scope="col">Predictor</th><th scope="col">MAE</th><th scope="col">RMSE</th></tr></thead>
      <tbody>
        <tr><th scope="row">Model A</th><td>2.00</td><td>2.00</td></tr>
        <tr><th scope="row">Model B</th><td>1.40</td><td>3.13</td></tr>
        <tr><th scope="row">Baseline</th><td>2.60</td><td>3.00</td></tr>
      </tbody>
    </table>
  </div>

  <p>Model A is wrong by 2 every time. Model B is perfect four times and wrong by 7 once. By the MAE, B wins. By the RMSE, A wins, and B is even worse than the baseline.</p>

  <p>Neither metric is wrong. The RMSE is right if one error of 7 is worse than several small ones with the same total. The MAE is right if the damage grows in proportion to the error.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) Each metric rewards a different prediction</h2>
  </div>

  <p>Take the outcomes 1, 2, 3, 4 and 40, and predict one number for all of them. The median is 3 and the mean is 10.</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Errors when predicting the median or the mean">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>One prediction for five outcomes</caption>
      <thead><tr><th scope="col">Prediction</th><th scope="col">MAE</th><th scope="col">RMSE</th></tr></thead>
      <tbody>
        <tr><th scope="row">3 (median)</th><td>8.2</td><td>16.6</td></tr>
        <tr><th scope="row">10 (mean)</th><td>12.0</td><td>15.0</td></tr>
      </tbody>
    </table>
  </div>

  <p>This holds in general: the expected squared error is smallest at the mean of the outcome, and the expected absolute error at its median. For skewed outcomes such as prices or waiting times the two targets differ. Decide first whether you want to predict the mean or the median, then choose the metric that fits (Gneiting, 2011).</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) Compare with a baseline</h2>
  </div>

  <p>An RMSE of 3 is good or bad only in comparison. R² on new data makes the comparison with a baseline that ignores the predictors:</p>

  <div class="card">
  \[
  R^2=1-\frac{\sum(y_i-\hat y_i)^2}{\sum(y_i-\bar y_{\text{train}})^2}
  \]
  </div>

  <p>Model A reaches 1 − 20/45 = 0.56, and model B reaches 1 − 49/45 = −0.09. On new data R² can be negative: the model then predicts worse than the baseline. Software often puts the mean of the test data in the denominator instead. The values are then 0.50 and −0.23, because the test mean of 14 fits the test data better than 15. Say which version you report.</p>

  <p>Be careful with percentage errors. Predicting 50 when the actual value is 100 gives an error of 50%. Predicting 100 when it is 50 gives 100%. The mean absolute percentage error therefore favors predictions that are too low, and it does not exist if an actual value is 0.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) In R and Python</h2>
  </div>

<div class="clab">
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code># Prices of five flats (thousand dollars) that no model has seen
actual &lt;- c(10, 12, 14, 16, 18)
a      &lt;- c(12, 10, 16, 14, 20)
b      &lt;- c(10, 12, 14, 16, 25)
base   &lt;- rep(15, 5)               # mean price in the training data

scores &lt;- function(actual, predicted, base) {
  e &lt;- actual - predicted
  c(MAE = mean(abs(e)), RMSE = sqrt(mean(e^2)),
    R2 = 1 - sum(e^2) / sum((actual - base)^2))
}
round(rbind(A = scores(actual, a, base),
            B = scores(actual, b, base),
            baseline = scores(actual, base, base)), 2)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>         MAE RMSE    R2
A        2.0 2.00  0.56
B        1.4 3.13 -0.09
baseline 2.6 3.00  0.00</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code># Prices of five flats (thousand dollars) that no model has seen
import numpy as np
from sklearn.metrics import mean_absolute_error, root_mean_squared_error

actual = np.array([10, 12, 14, 16, 18])
a = np.array([12, 10, 16, 14, 20])
b = np.array([10, 12, 14, 16, 25])
base = np.repeat(15, 5)            # mean price in the training data

for name, p in [("A", a), ("B", b), ("baseline", base)]:
    r2 = 1 - ((actual - p) ** 2).sum() / ((actual - base) ** 2).sum()
    print(f"{name:8} MAE {mean_absolute_error(actual, p):.2f}"
          f"  RMSE {root_mean_squared_error(actual, p):.2f}  R2 {r2:.2f}")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>A        MAE 2.00  RMSE 2.00  R2 0.56
B        MAE 1.40  RMSE 3.13  R2 -0.09
baseline MAE 2.60  RMSE 3.00  R2 0.00</code></pre>
  </div>
</div>
</div>
<script src="/js/code-lab.js" defer></script>

  <p>The output comes from R 4.3.3 and scikit-learn 1.9.1. Download: <a href="/machine-learning/evaluation-metrics/mae-and-rmse/metrics.R" download>metrics.R</a>, <a href="/machine-learning/evaluation-metrics/mae-and-rmse/metrics.py" download>metrics.py</a>.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>6) How sure is the difference?</h2>
  </div>

  <p>Five flats are enough to explain the metrics, not to choose a model. The MAE is a mean, so with n independent test cases its standard error is the standard deviation of the absolute errors divided by √n. The RMSE often depends on a few large errors and is then less stable.</p>

  <p>Compare two models on the same test cases and analyze the differences case by case, as in a <a href="/inference/classical-tests/paired-t-test/">paired comparison</a>.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>Reference</h2>
  </div>

  <p class="muted-mini">Gneiting, T. (2011). Making and evaluating point forecasts. Journal of the American Statistical Association, 106(494), 746–762.</p>

</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Calculate and interpret MAE and RMSE</li>
        <li>Match the metric to the target, the mean or the median</li>
        <li>Compare every model with a baseline</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next</h2>
      <p style="margin:0;">You have completed the block. Block 5 is the next published one.</p>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/machine-learning/cross-validation/">Block 5: Cross-Validation</a>
        <a class="btn btn-outline" href="/machine-learning/evaluation-metrics/">Back to the block overview</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">Previous</div>
        <div class="mini-body"><a href="/machine-learning/evaluation-metrics/roc-auc-and-thresholds/">Lesson 2: ROC, AUC and Choosing a Threshold</a></div>
      </div>
    </div>
  </div>
</section>
