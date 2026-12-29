---
layout: default
title: "Fair Comparisons and the One-Standard-Error Rule"
seo_title: "One-Standard-Error Rule and Fair Model Comparison"
description: "How unequal tuning creates a winner, how the one-standard-error rule prefers simple models, and a checklist for comparing models, with R and Python code."
permalink: /machine-learning/model-comparison/fair-comparison/
sidebar: false
learning_resource: true
translation_pair: ml-fair-comparison
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">Machine Learning, Block 6</span>
        <span class="badge">Lesson 3</span>
        <span class="badge">Model choice</span>
        <span class="badge">R and Python</span>
      </div>
      <h1>Fair Comparisons and the One-Standard-Error Rule</h1>
      <p><a href="/ar/machine-learning/model-comparison/fair-comparison/" lang="ar" dir="rtl">اقرأ بالعربية: المقارنة المنصفة وقاعدة الخطأ المعياري الواحد</a></p>
      <noscript><p class="muted-mini">Without JavaScript the R and Python versions appear one below the other.</p></noscript>
      <p class="lead">A new method wins against an old one. Before you believe it, ask whether both had the same chance.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/machine-learning/model-comparison/">Back to the block</a>
        <a class="btn btn-outline" href="/machine-learning/">Machine Learning home</a>
      </div>
      <p class="muted-mini">The example uses the speeds and stopping distances of 50 cars, a data set that is built into R.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) More attempts, more luck</h2>
  </div>

  <p>Suppose methods A and B are equally good. A is tried once with its default settings. B is tried with 50 settings, and its best result is reported. If the 51 results are independent and each has the same distribution without ties, B wins with probability 50/51, or 98%. Nothing about B is better, except the number of attempts.</p>

  <p>The size of the false gain is easy to compute. With a true accuracy of 80% and 500 validation cases, each result has a standard error of 1.8 points:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Expected accuracy of the best of several equal models">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">Independent attempts</th><th scope="col">Expected best accuracy</th></tr></thead>
      <tbody>
        <tr><th scope="row">1</th><td>80.0%</td></tr>
        <tr><th scope="row">5</th><td>82.1%</td></tr>
        <tr><th scope="row">20</th><td>83.3%</td></tr>
        <tr><th scope="row">50</th><td>83.9%</td></tr>
      </tbody>
    </table>
  </div>

  <p>Real settings give correlated results, so the gain is usually smaller, but it does not vanish. The remedy is to give both methods the same search effort, and to compare them on data that played no part in the search. <a href="/machine-learning/cross-validation/nested-cross-validation/">Nested cross-validation</a> does both.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) The one-standard-error rule</h2>
  </div>

  <p>Several models often have almost the same error, and the smallest value is partly luck. Breiman and colleagues (1984) therefore proposed a rule for decision trees that is now used widely:</p>

  <ol class="bullets">
    <li>Find the model with the smallest cross-validation error.</li>
    <li>Add one standard error of its error. This is the limit.</li>
    <li>Take the simplest model whose error is not above the limit.</li>
  </ol>

  <p>For the 50 cars, polynomials of degree 1 to 6 predict the stopping distance (in feet) from the speed, with the same ten folds:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Cross-validation errors of six polynomials">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">Degree</th><th scope="col">Error</th><th scope="col">Standard error</th><th scope="col">Error minus best</th><th scope="col">Its standard error</th></tr></thead>
      <tbody>
        <tr><th scope="row">1</th><td>235.0</td><td>59.9</td><td>2.9</td><td>13.4</td></tr>
        <tr><th scope="row">2</th><td>232.0</td><td>61.4</td><td>0.0</td><td>—</td></tr>
        <tr><th scope="row">3</th><td>241.4</td><td>64.3</td><td>9.3</td><td>5.5</td></tr>
        <tr><th scope="row">4</th><td>246.2</td><td>59.3</td><td>14.2</td><td>14.4</td></tr>
        <tr><th scope="row">5</th><td>281.1</td><td>64.8</td><td>49.0</td><td>36.2</td></tr>
        <tr><th scope="row">6</th><td>325.4</td><td>84.6</td><td>93.3</td><td>72.5</td></tr>
      </tbody>
    </table>
  </div>

  <p>Degree 2 has the smallest error. The limit is 232.0 + 61.4 = 293.4, and the straight line stays far below it. The rule chooses degree 1.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) What the rule can and cannot do</h2>
  </div>

  <ul class="bullets">
    <li>It is a convention, not a test. Degree 5 is also below the limit, although its error is a fifth larger than the smallest.</li>
    <li>Its standard error describes one model, not a difference. All six models have trouble with the same cars, as in Lesson 2, so the paired column is more informative: the line and the parabola differ by 2.9, with a standard error of 13.4.</li>
    <li>Both standard errors are rough, because the folds share training cases.</li>
    <li>Do not use the rule when prediction error is all that matters. The model with the smallest error is then the natural choice, and simplicity has no value of its own.</li>
  </ul>

  <p>Subject knowledge comes first. Physics suggests that the braking distance grows with the square of the speed, and that is a better reason for a curve than a difference of 2.9.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) The calculation in R and Python</h2>
  </div>

  <div class="clab"><div class="clab-tabs" data-label="Language">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>speed &lt;- cars$speed
dist &lt;- cars$dist
fold &lt;- rep(1:10, 5)               # the same ten folds for every model
x &lt;- (speed - 15) / 10

mse &lt;- matrix(NA, 10, 6)           # one row per fold, one column per degree
for (degree in 1:6) {
  X &lt;- outer(x, 0:degree, "^")
  for (f in 1:10) {
    test &lt;- fold == f
    b &lt;- lm.fit(X[!test, ], dist[!test])$coefficients
    mse[f, degree] &lt;- mean((dist[test] - X[test, ] %*% b)^2)
  }
}

error &lt;- colMeans(mse)
se &lt;- apply(mse, 2, sd) / sqrt(10)
best &lt;- which.min(error)
limit &lt;- error[best] + se[best]
gap &lt;- mse - mse[, best]           # differences from the best model, fold by fold
se_gap &lt;- apply(gap, 2, sd) / sqrt(10)
for (d in 1:6) {
  cat(d, sprintf("%.1f %.1f %.1f %.1f", error[d], se[d], mean(gap[, d]), se_gap[d]), "\n")
}
cat("best:", best, sprintf("limit: %.1f", limit), "chosen:", which(error &lt;= limit)[1], "\n")</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import numpy as np

# Speed (mph) and stopping distance (ft) of 50 cars
speed = np.repeat([4, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22, 23, 24, 25],
                  [2, 2, 1, 1, 3, 2, 4, 4, 4, 3, 2, 3, 4, 3, 5, 1, 1, 4, 1])
dist = np.array([2, 10, 4, 22, 16, 10, 18, 26, 34, 17, 28, 14, 20, 24, 28, 26, 34,
                 34, 46, 26, 36, 60, 80, 20, 26, 54, 32, 40, 32, 40, 50, 42, 56, 76,
                 84, 36, 46, 68, 32, 48, 52, 56, 64, 66, 54, 70, 92, 93, 120, 85])
fold = np.arange(50) % 10          # the same ten folds for every model
x = (speed - 15) / 10

mse = np.empty((10, 6))            # one row per fold, one column per degree
for degree in range(1, 7):
    X = np.vander(x, degree + 1, increasing=True)
    for f in range(10):
        test = fold == f
        b = np.linalg.lstsq(X[~test], dist[~test], rcond=None)[0]
        mse[f, degree - 1] = np.mean((dist[test] - X[test] @ b)**2)

error = mse.mean(axis=0)
se = mse.std(axis=0, ddof=1) / np.sqrt(10)
best = np.argmin(error)
limit = error[best] + se[best]
gap = mse - mse[:, [best]]         # differences from the best model, fold by fold
se_gap = gap.std(axis=0, ddof=1) / np.sqrt(10)
for d in range(6):
    print(d + 1, f"{error[d]:.1f} {se[d]:.1f} {gap[:, d].mean():.1f} {se_gap[d]:.1f}")
print("best:", best + 1, f"limit: {limit:.1f}", "chosen:", np.argmax(error &lt;= limit) + 1)</code></pre>
    </div>
  </div>
  <p class="clab-output-label">Output (Python; R prints the same values)</p>
<pre class="clab-output" tabindex="0"><code>1 235.0 59.9 2.9 13.4
2 232.0 61.4 0.0 0.0
3 241.4 64.3 9.3 5.5
4 246.2 59.3 14.2 14.4
5 281.1 64.8 49.0 36.2
6 325.4 84.6 93.3 72.5
best: 2 limit: 293.4 chosen: 1</code></pre></div>

  <p>The cars are sorted by speed, so the folds 1 to 10 in turn spread the speeds evenly. With your own data, assign the folds at random.</p>

  <p>Download the scripts: <a href="/machine-learning/model-comparison/fair-comparison/one-se.R" download>one-se.R</a> and <a href="/machine-learning/model-comparison/fair-comparison/one-se.py" download>one-se.py</a>.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) Checklist for a fair comparison</h2>
  </div>

  <ul class="bullets">
    <li>The same cases, the same split or folds, and the same metric for every model.</li>
    <li>The same information: no model sees a predictor that the others were denied, unless that is the question.</li>
    <li>The same search effort for settings, including for the baseline.</li>
    <li>Preprocessing inside the training part, as in <a href="/machine-learning/split-and-leakage/preprocessing-inside-the-split/">Preprocessing Inside the Split</a>.</li>
    <li>The difference with its uncertainty, not two separate values.</li>
    <li>The number of models and settings that were tried, including the failures.</li>
    <li>A judgement of whether the gain matters in practice.</li>
  </ul>

</section>

<section class="section">
  <div class="section-head">
    <h2>References</h2>
  </div>

  <ul class="bullets">
    <li><span dir="ltr">Breiman L, Friedman JH, Olshen RA, Stone CJ (1984). <em>Classification and Regression Trees</em>. Wadsworth.</span></li>
    <li><span dir="ltr">R documentation: ?cars (speed and stopping distances of cars).</span></li>
  </ul>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Recognise a comparison with unequal effort</li>
        <li>Apply the one-standard-error rule</li>
        <li>Name the limits of the rule</li>
        <li>Check a published comparison with a list</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next</h2>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/modeling/case-study/">Case study: a model tested on new nests</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">Previous</div>
        <div class="mini-body"><a href="/machine-learning/model-comparison/paired-comparison/">Lesson 2: Comparing Two Models on the Same Cases</a></div>
      </div>
    </div>
  </div>
</section>

<script src="/js/code-lab.js" defer></script>
