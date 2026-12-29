---
layout: default
title: "Baselines: Better Than What?"
description: "Why every model needs a baseline: the majority class, the mean, the median and the last value, with an example where R² is 0.79 and the model still loses."
permalink: /machine-learning/model-comparison/baselines/
sidebar: false
learning_resource: true
translation_pair: ml-baselines
math: true
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">Machine Learning, Block 6</span>
        <span class="badge">Lesson 1</span>
        <span class="badge">Baselines</span>
        <span class="badge">R and Python</span>
      </div>
      <h1>Baselines: Better Than What?</h1>
      <p><a href="/ar/machine-learning/model-comparison/baselines/" lang="ar" dir="rtl">اقرأ بالعربية: خطوط الأساس: أفضل من ماذا؟</a></p>
      <noscript><p class="muted-mini">Without JavaScript the R and Python versions appear one below the other.</p></noscript>
      <p class="lead">An error of 6.5 is neither good nor bad. It becomes meaningful beside the error of the simplest method that could do the same job.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/machine-learning/model-comparison/">Back to the block</a>
        <a class="btn btn-outline" href="/machine-learning/">Machine Learning home</a>
      </div>
      <p class="muted-mini">The numbers in this lesson are invented so that you can check them by hand.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) What is a baseline?</h2>
  </div>

  <p>A <strong>baseline</strong> is a very simple prediction rule that you evaluate on the same cases and with the same metric as your model. It answers one question: how much does the model add?</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Common baselines">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">Task</th><th scope="col">Baseline</th></tr></thead>
      <tbody>
        <tr><th scope="row">Classification</th><td>Always predict the most common class</td></tr>
        <tr><th scope="row">Numerical outcome</th><td>Always predict the mean or the median of the training data</td></tr>
        <tr><th scope="row">Time series</th><td>Repeat the last value, or the value of the same season last year</td></tr>
        <tr><th scope="row">Any task</th><td>The rule or the simple model in use today</td></tr>
      </tbody>
    </table>
  </div>

  <p>The baseline must also learn from the training data only. If you compute the mean from the test cases, you give the baseline information that a real prediction would not have.</p>

  <p>For classification the point is familiar from <a href="/machine-learning/evaluation-metrics/confusion-matrix/">The Confusion Matrix</a>. If 8% of patients are ill, the rule “nobody is ill” is right in 92% of cases. A model with an accuracy of 91% is then worse than a rule that looks at nothing, at least by this metric. The rule finds no ill patient, so accuracy is probably the wrong metric here as well.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) The metric chooses the constant</h2>
  </div>

  <p>Which single number is the best prediction for every case? That depends on the metric. For the five values 2, 3, 3, 4 and 18 the mean is 6 and the median is 3:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Errors of two constant predictions">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">Prediction</th><th scope="col">Mean squared error</th><th scope="col">Mean absolute error</th></tr></thead>
      <tbody>
        <tr><th scope="row">Mean: 6</th><td>36.4</td><td>4.8</td></tr>
        <tr><th scope="row">Median: 3</th><td>45.4</td><td>3.4</td></tr>
      </tbody>
    </table>
  </div>

  <p>The mean has the smallest possible squared error, and the median the smallest possible absolute error. So compare a model judged by RMSE with the mean, and a model judged by MAE with the median. A model that beats only the wrong baseline has shown little. <a href="/machine-learning/evaluation-metrics/mae-and-rmse/">MAE, RMSE and R²</a> explains the two metrics.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) A high R² that loses to last month</h2>
  </div>

  <p>A shop sold 97 units in one month and between 100 and 146 in each of the next twelve. A model predicted these twelve months. Its R² is 0.79. Is it useful?</p>

  <p>R² compares the model with the mean of the twelve months. Sales grow steadily, so the mean is an easy opponent: it is too high at the start and too low at the end. The natural baseline is “the same as last month”. Its mean absolute error is 4.08 units, and that of the model is 6.50.</p>

  <p>A <strong>skill score</strong> puts this into one number:</p>

  <div class="card">
  \[
  \text{skill}=1-\frac{\text{error of the model}}{\text{error of the baseline}}
  \]
  </div>

  <p>Here it is 1 − 6.50/4.08 = −0.59. A value of 1 means no error, 0 means no better than the baseline, and a negative value means worse. With squared errors and the mean of the evaluated cases as the baseline, the skill score is R². Hyndman and Koehler (2006) recommend a similar comparison for forecasts: divide the errors by the average error of the last-value rule in the training data.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) The calculation in R and Python</h2>
  </div>

  <div class="clab"><div class="clab-tabs" data-label="Language">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code># Step 1: one constant for every case: the mean or the median?
y &lt;- c(2, 3, 3, 4, 18)
for (name in c("mean", "median")) {
  guess &lt;- match.fun(name)(y)
  cat(name, guess, sprintf("MSE %.1f", mean((y - guess)^2)),
      sprintf("MAE %.1f", mean(abs(y - guess))), "\n")
}

# Step 2: monthly sales, a model, and "same as last month"
sales &lt;- c(97, 100, 104, 109, 111, 116, 121, 123, 128, 134, 137, 141, 146)
model &lt;- c(106, 98, 115, 105, 122, 114, 130, 121, 140, 130, 148, 139)
actual &lt;- sales[-1]
last &lt;- sales[-length(sales)]
r2 &lt;- 1 - sum((actual - model)^2) / sum((actual - mean(actual))^2)
mae_model &lt;- mean(abs(actual - model))
mae_last &lt;- mean(abs(actual - last))
cat(sprintf("R2 %.2f", r2), sprintf("MAE model %.2f", mae_model), sprintf("MAE last month %.2f", mae_last), "\n")
cat(sprintf("skill %.2f", 1 - mae_model / mae_last), "\n")</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import numpy as np

# Step 1: one constant for every case: the mean or the median?
y = np.array([2, 3, 3, 4, 18])
for name, guess in (("mean", np.mean(y)), ("median", np.median(y))):
    print(name, guess, f"MSE {np.mean((y - guess)**2):.1f}", f"MAE {np.mean(np.abs(y - guess)):.1f}")

# Step 2: monthly sales, a model, and "same as last month"
sales = np.array([97, 100, 104, 109, 111, 116, 121, 123, 128, 134, 137, 141, 146])
model = np.array([106, 98, 115, 105, 122, 114, 130, 121, 140, 130, 148, 139])
actual, last = sales[1:], sales[:-1]
r2 = 1 - np.sum((actual - model)**2) / np.sum((actual - np.mean(actual))**2)
mae_model = np.mean(np.abs(actual - model))
mae_last = np.mean(np.abs(actual - last))
print(f"R2 {r2:.2f}", f"MAE model {mae_model:.2f}", f"MAE last month {mae_last:.2f}")
print(f"skill {1 - mae_model / mae_last:.2f}")</code></pre>
    </div>
  </div>
  <p class="clab-output-label">Output (Python; R prints the same values)</p>
<pre class="clab-output" tabindex="0"><code>mean 6.0 MSE 36.4 MAE 4.8
median 3.0 MSE 45.4 MAE 3.4
R2 0.79 MAE model 6.50 MAE last month 4.08
skill -0.59</code></pre></div>

  <p>Download the scripts: <a href="/machine-learning/model-comparison/baselines/baselines.R" download>baselines.R</a> and <a href="/machine-learning/model-comparison/baselines/baselines.py" download>baselines.py</a>.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) Two limits</h2>
  </div>

  <ul class="bullets">
    <li>Beating a baseline does not make a model useful. A small gain may not pay for the data, the maintenance and the loss of transparency.</li>
    <li>Losing to a baseline does not make the predictors useless. The model may be badly specified, or the sample too small for its complexity.</li>
  </ul>

  <div class="card"><strong>Report:</strong> the baseline, how it was computed, its error on the same cases, and the skill score or the difference.</div>

</section>

<section class="section">
  <div class="section-head">
    <h2>Reference</h2>
  </div>

  <ul class="bullets">
    <li><span dir="ltr">Hyndman RJ, Koehler AB (2006). Another look at measures of forecast accuracy. <em>International Journal of Forecasting</em> 22(4), 679–688.</span></li>
  </ul>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Choose a baseline that fits the task and the metric</li>
        <li>Explain why a high R² can hide a weak model</li>
        <li>Compute and read a skill score</li>
        <li>Report a model beside its baseline</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next</h2>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/machine-learning/model-comparison/paired-comparison/">Lesson 2: Comparing Two Models on the Same Cases</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">Previous</div>
        <div class="mini-body"><a href="/machine-learning/model-comparison/">Block 6: Model Comparison &amp; Baselines</a></div>
      </div>
    </div>
  </div>
</section>

<script src="/js/code-lab.js" defer></script>
