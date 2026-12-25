---
layout: default
title: "Preprocessing Inside the Split"
description: "Why selecting predictors before cross-validation makes noise look predictive, with an interactive lab and correct code in R and Python."
permalink: /machine-learning/split-and-leakage/preprocessing-inside-the-split/
sidebar: false
learning_resource: true
translation_pair: preprocessing-inside-the-split
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">Machine Learning, Block 2</span>
        <span class="badge">Lesson 3</span>
        <span class="badge">Pipeline</span>
        <span class="badge">Interactive lab</span>
      </div>
      <h1>Preprocessing Inside the Split</h1>
{% include lab-noscript.html %}
      <p><a href="/ar/machine-learning/split-and-leakage/preprocessing-inside-the-split/" lang="ar" dir="rtl">اقرأ بالعربية: المعالجة المسبقة داخل التقسيم</a></p>
      <p class="lead">Every step that learns something from the data is part of the model. It must be repeated in each training part and must never see the test cases.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/machine-learning/split-and-leakage/">Back to the block</a>
        <a class="btn btn-outline" href="/machine-learning/">Machine Learning home</a>
      </div>
      <p class="muted-mini">The rule applies to a single split and to every fold of cross-validation.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Which steps learn from the data?</h2>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Preparation steps and what they learn from the data">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Common preparation steps</caption>
      <thead><tr><th scope="col">Step</th><th scope="col">Learns</th><th scope="col">Uses the outcome?</th></tr></thead>
      <tbody>
        <tr><th scope="row">Scaling</th><td>means and standard deviations</td><td>no</td></tr>
        <tr><th scope="row">Filling in missing values</th><td>replacement values</td><td>sometimes</td></tr>
        <tr><th scope="row">Selecting predictors by their relation to the outcome</th><td>which predictors to keep</td><td>yes</td></tr>
        <tr><th scope="row">Tuning a setting</th><td>the best value</td><td>yes</td></tr>
        <tr><th scope="row">Copying cases of a rare class</th><td>nothing, but it creates copies</td><td>yes</td></tr>
      </tbody>
    </table>
  </div>

  <p>Steps that use the outcome are the dangerous ones. Scaling with all rows usually changes the result only a little, because it passes on no information about the outcomes of the test cases. It is still wrong, and doing it correctly costs nothing. Changing units or taking a logarithm learns nothing and may be done at any time.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) Why selection is so harmful</h2>
  </div>

  <p>Take 50 cases and 1,000 predictors that are pure noise. At the 5% level about 1,000 × 0.05 = 50 of them look significant by chance. The ten strongest of these separate the two classes well <strong>in these 50 cases</strong>. If the cases are divided into folds only afterwards, every test fold has already helped to choose the predictors.</p>

  <p>Ambroise and McLachlan (2002) described this selection bias for gene-expression data, where thousands of genes are measured on a few dozen patients.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) Interactive lab</h2>
  </div>

  <p>Each dataset has two classes of equal size. The lab keeps the predictors with the largest t statistics and assigns a case to the class with the nearer mean. It compares two ways of 5-fold cross-validation with the exact accuracy on new cases. If you enter a difference above 0, the first five predictors differ between the classes by that many standard deviations.</p>

  <div class="card" id="esa-leak-lab" aria-labelledby="esa-leak-title" style="min-width:0;overflow-wrap:anywhere">
    <h3 id="esa-leak-title">Selection before or inside the split</h3>
    <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
      <label style="flex:1 1 130px">Cases
        <input id="esa-leak-n" type="number" min="20" max="100" step="10" value="50" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">Predictors
        <input id="esa-leak-p" type="number" min="10" max="2000" step="1" value="1000" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">Selected
        <input id="esa-leak-k" type="number" min="1" max="20" step="1" value="10" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">Difference in SD
        <input id="esa-leak-effect" type="number" min="0" max="1.5" step="any" value="0" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">Seed
        <input id="esa-leak-seed" type="number" min="1" max="999999" step="1" value="140" style="display:block;width:100%;max-width:130px"></label>
      <button type="button" class="btn" id="esa-leak-new">New datasets</button>
      <button type="button" class="btn btn-outline" id="esa-leak-reset">Reset</button>
    </div>
    <p id="esa-leak-status" role="status" aria-live="polite"></p>
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Mean accuracy over 50 datasets</caption>
      <thead><tr><th scope="col">Approach</th><th scope="col">Accuracy</th></tr></thead>
      <tbody id="esa-leak-table"></tbody>
    </table>
    <figure style="margin:0;max-width:420px">
      <svg id="esa-leak-chart" viewBox="0 0 360 134" role="img" aria-label="Mean accuracy of the three approaches" style="width:100%;height:auto"></svg>
      <figcaption>Bars in the order of the table. Dashed line: 50%, pure guessing.</figcaption>
    </figure>
    <p><strong>Try this:</strong></p>
    <ul class="bullets">
      <li>Start with the default values. No predictor is related to the outcome, and yet selection before the split reports 87.2%.</li>
      <li>Set the number of predictors to 10. All of them are kept, nothing is selected, and the first two results are equal.</li>
      <li>Reset and set the difference to 1. Five predictors now carry real information. Selection before the split still promises too much: 92.3% against a true 73.1%.</li>
      <li>Now set the cases to 100. The gap becomes smaller but does not vanish.</li>
    </ul>
  </div>
  <script src="/js/leakage-selection-lab.js" defer></script>

  <p>Selection inside each fold can fall slightly below the true accuracy: each fold trains on 80% of the cases, while the final model uses all of them.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) Wrong and right in code</h2>
  </div>

  <p>Both programs create one dataset of pure noise. The true accuracy is 50%. The results differ between the languages because the random numbers differ.</p>

<div class="clab">
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>set.seed(140)
x &lt;- matrix(rnorm(50 * 1000), 50)   # 1000 predictors, all noise
y &lt;- rep(0:1, each = 25)
fold &lt;- c(sample(rep(1:5, 5)), sample(rep(1:5, 5)))

top10 &lt;- function(x, y) {
  t &lt;- apply(x, 2, function(v) abs(t.test(v ~ y, var.equal = TRUE)$statistic))
  order(-t)[1:10]
}
classify &lt;- function(train, y, new) {   # nearest class mean
  a &lt;- colMeans(train[y == 0, ])
  b &lt;- colMeans(train[y == 1, ])
  as.integer(colSums((t(new) - b)^2) &lt; colSums((t(new) - a)^2))
}</code></pre>
<pre class="r" tabindex="0"><code># Wrong: the ten predictors are chosen with all 50 outcomes
s &lt;- top10(x, y)
hit &lt;- logical(50)
for (f in 1:5) {
  te &lt;- fold == f
  hit[te] &lt;- classify(x[!te, s], y[!te], x[te, s]) == y[te]
}
mean(hit)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>[1] 0.8</code></pre>
<pre class="r" tabindex="0"><code># Right: the choice is repeated in every training part
for (f in 1:5) {
  te &lt;- fold == f
  s &lt;- top10(x[!te, ], y[!te])
  hit[te] &lt;- classify(x[!te, s], y[!te], x[te, s]) == y[te]
}
mean(hit)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>[1] 0.42</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.naive_bayes import GaussianNB
from sklearn.pipeline import make_pipeline

rng = np.random.default_rng(140)
X = rng.normal(size=(50, 1000))   # 1000 predictors, all noise
y = np.repeat([0, 1], 25)
folds = StratifiedKFold(5, shuffle=True, random_state=140)</code></pre>
<pre class="python" tabindex="0"><code># Wrong: the ten predictors are chosen with all 50 outcomes
X10 = SelectKBest(f_classif, k=10).fit_transform(X, y)
print(cross_val_score(GaussianNB(), X10, y, cv=folds).mean())</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>0.8200000000000001</code></pre>
<pre class="python" tabindex="0"><code># Right: the choice is part of the model and is repeated in every training part
model = make_pipeline(SelectKBest(f_classif, k=10), GaussianNB())
print(cross_val_score(model, X, y, cv=folds).mean())</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>0.52</code></pre>
  </div>
</div>
</div>
<script src="/js/code-lab.js" defer></script>

  <p>The honest results, 0.42 and 0.52, vary around 0.50 because one dataset of 50 cases gives a noisy estimate. The output comes from R 4.3.3 and scikit-learn 1.10.0. Download: <a href="/machine-learning/split-and-leakage/preprocessing-inside-the-split/leakage.R" download>leakage.R</a>, <a href="/machine-learning/split-and-leakage/preprocessing-inside-the-split/leakage.py" download>leakage.py</a>.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) Choosing settings is also learning</h2>
  </div>

  <p>How many predictors should be kept: 5, 10 or 20? If you try all three and report the best cross-validated result, that result is again too optimistic. Choose the number inside each training part, by a second cross-validation there. This is called <strong>nested</strong> cross-validation. A separate test set, used once, serves the same purpose.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>6) What this does not repair</h2>
  </div>

  <p>A correct pipeline does not remove target leakage, copies or shared patients. It also does not make a small sample informative. It only ensures that the estimate describes the whole procedure honestly.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>Reference</h2>
  </div>

  <p class="muted-mini">Ambroise, C. and McLachlan, G. J. (2002). Selection bias in gene extraction on the basis of microarray gene-expression data. Proceedings of the National Academy of Sciences, 99(10), 6562–6566.</p>

</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Tell which preparation steps learn from the data</li>
        <li>Explain why noise can appear to predict well</li>
        <li>Repeat selection and tuning inside every training part</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next</h2>
      <p style="margin:0;">You have completed the block. The next one shows how to measure the quality of predictions.</p>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/machine-learning/evaluation-metrics/">Next: Block 3 — Evaluation Metrics</a>
        <a class="btn btn-outline" href="/machine-learning/split-and-leakage/">Back to the block overview</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">Previous</div>
        <div class="mini-body"><a href="/machine-learning/split-and-leakage/types-of-data-leakage/">Lesson 2: Types of Data Leakage</a></div>
      </div>
    </div>
  </div>
</section>
