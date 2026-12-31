---
layout: default
title: "K-Fold Cross-Validation"
description: "How k-fold cross-validation works, what it estimates, why fewer folds give a larger error, and the shortcut for leave-one-out. With R and Python code."
permalink: /machine-learning/cross-validation/k-fold-cross-validation/
sidebar: false
learning_resource: true
translation_pair: k-fold-cross-validation
math: true
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">Machine Learning, Block 5</span>
        <span class="badge">Lesson 1</span>
        <span class="badge">Folds</span>
        <span class="badge">R and Python</span>
      </div>
      <h1>K-Fold Cross-Validation</h1>
      <p><a href="/ar/machine-learning/cross-validation/k-fold-cross-validation/" lang="ar" dir="rtl">اقرأ بالعربية: التحقق المتقاطع بعدد k من الطيات</a></p>
      <p class="lead">Cross-validation lets every case test the model once, without ever testing a model that has seen it.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/machine-learning/cross-validation/">Back to the block</a>
        <a class="btn btn-outline" href="/machine-learning/">Machine Learning home</a>
      </div>
      <p class="muted-mini">Before you start: <a href="/modeling/model-fit-comparison/train-vs-test/">Train vs Test Performance</a>.</p>
      <noscript><p class="muted-mini">Without JavaScript the R and Python versions appear one below the other.</p></noscript>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) The procedure</h2>
  </div>

  <p>A single test set wastes data: the cases in it do not help to fit the model, and the result depends on which cases ended up there. Cross-validation uses all cases for both purposes, but never at the same time.</p>

  <ol class="bullets">
    <li>Divide the cases at random into k groups of about equal size, the <strong>folds</strong>.</li>
    <li>Leave out the first fold. Fit the model to the other folds and predict the cases that were left out.</li>
    <li>Repeat this for every fold. Each case is now predicted once.</li>
    <li>Average the errors of all cases.</li>
    <li>Fit the model to all cases. This is the model you use.</li>
  </ol>

  <p>The k models from step 2 are only a tool for measuring. They are thrown away.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) An example with ten cases</h2>
  </div>

  <p>We compare a straight line, a parabola and a cubic curve for ten points. The programs calculate three mean squared errors: on the training data, by 5-fold cross-validation, and by leaving out one case at a time.</p>

<div class="clab">

<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>x &lt;- 1:10
y &lt;- c(2.1, 3.9, 5.2, 7.4, 7.9, 9.6, 9.8, 11.4, 11.1, 12.0)
fold &lt;- rep(1:5, 2)   # with real data: sample(rep(1:5, length.out = n))

for (degree in 1:3) {
  X &lt;- outer(x, 0:degree, "^")   # columns 1, x, x^2, ...
  fit &lt;- lm.fit(X, y)
  error &lt;- numeric(10)
  for (f in 1:5) {
    test &lt;- fold == f
    b &lt;- lm.fit(X[!test, ], y[!test])$coefficients
    error[test] &lt;- y[test] - X[test, ] %*% b
  }
  h &lt;- hat(X, intercept = FALSE)
  cat(degree, sprintf("%.3f", c(mean(fit$residuals^2), mean(error^2),
                                mean((fit$residuals / (1 - h))^2))), "\n")
}</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>1 0.526 0.819 0.920 
2 0.104 0.194 0.177 
3 0.104 0.329 0.264 </code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import numpy as np

x = np.arange(1, 11)
y = np.array([2.1, 3.9, 5.2, 7.4, 7.9, 9.6, 9.8, 11.4, 11.1, 12.0])
fold = np.tile(range(1, 6), 2)   # with real data: rng.permutation(np.arange(n) % 5)

for degree in (1, 2, 3):
    X = np.vander(x, degree + 1, increasing=True)   # columns 1, x, x^2, ...
    residual = y - X @ np.linalg.lstsq(X, y)[0]
    error = np.empty(10)
    for f in range(1, 6):
        test = fold == f
        b = np.linalg.lstsq(X[~test], y[~test])[0]
        error[test] = y[test] - X[test] @ b
    h = np.diag(X @ np.linalg.pinv(X))
    print(degree, *(f"{np.mean(e**2):.3f}" for e in (residual, error, residual / (1 - h))))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>1 0.526 0.819 0.920
2 0.104 0.194 0.177
3 0.104 0.329 0.264</code></pre>
  </div>
</div>

</div>
<script src="/js/code-lab.js" defer></script>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Three mean squared errors for three curves">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Mean squared error</caption>
      <thead><tr><th scope="col">Curve</th><th scope="col">Training</th><th scope="col">5 folds</th><th scope="col">Leave one out</th></tr></thead>
      <tbody>
        <tr><th scope="row">Line</th><td>0.526</td><td>0.819</td><td>0.920</td></tr>
        <tr><th scope="row">Parabola</th><td>0.104</td><td>0.194</td><td>0.177</td></tr>
        <tr><th scope="row">Cubic</th><td>0.104</td><td>0.329</td><td>0.264</td></tr>
      </tbody>
    </table>
  </div>

  <p>The training error cannot tell the parabola from the cubic curve. Cross-validation prefers the parabola: the cubic curve has the larger error in both versions.</p>
  <p>Ten points are few, and the choice can be wrong. We simulated 200,000 data sets of this kind in which the parabola is the true curve. In 20% of them, 5-fold cross-validation still preferred the cubic curve. Read the result as evidence, not as proof.</p>

  <p>Download: <a href="/machine-learning/cross-validation/k-fold-cross-validation/cv.R" download>cv.R</a>, <a href="/machine-learning/cross-validation/k-fold-cross-validation/cv.py" download>cv.py</a>.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) Leaving out one case at a time</h2>
  </div>

  <p>If k equals the number of cases, every fold contains one case. For models fitted by least squares this needs no repeated fitting. With the residual eᵢ and the leverage hᵢ of the model fitted once to all n cases,</p>

  <div class="card">
  \[
  \text{CV}=\frac{1}{n}\sum_{i=1}^{n}\left(\frac{e_i}{1-h_i}\right)^2
  \]
  </div>

  <p>The programs above use this formula. It shows why the training error is too small: a case with high <a href="/modeling/diagnostics/leverage/">leverage</a> pulls the curve towards itself, and its residual shrinks.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) How many folds?</h2>
  </div>

  <p>Each of the k models is fitted to fewer cases than the final model, so its predictions are a little worse. Cross-validation therefore tends to give an error that is slightly too large. For a linear regression with 10 normally distributed predictors, 50 cases and error variance 1, the expected errors can be calculated exactly:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Expected squared prediction error by number of folds">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Expected squared error on new cases</caption>
      <thead><tr><th scope="col">Folds</th><th scope="col">Cases for fitting</th><th scope="col">Expected error</th></tr></thead>
      <tbody>
        <tr><th scope="row">2</th><td>25</td><td>1.840</td></tr>
        <tr><th scope="row">5</th><td>40</td><td>1.391</td></tr>
        <tr><th scope="row">10</th><td>45</td><td>1.332</td></tr>
        <tr><th scope="row">50</th><td>49</td><td>1.296</td></tr>
        <tr><th scope="row">Final model</th><td>50</td><td>1.288</td></tr>
      </tbody>
    </table>
  </div>

  <p>Two folds are clearly too few here. With 5 or 10 folds the exaggeration is small, and both are common choices. Leaving out one case has almost no such bias, but it needs n fits when there is no shortcut, and it cannot keep related cases together. In this example the training error would be about 0.78, far below all of them.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) What does the number describe?</h2>
  </div>

  <p>It is natural to read the result as the error of the final model. Bates, Hastie and Tibshirani (2024) proved for linear regression that this is not quite right. Cross-validation estimates the <strong>average</strong> error of models fitted in the same way to other samples of this size. It says little about whether your own sample was a lucky one.</p>

  <div class="card"><strong>Rule.</strong> Cross-validation judges the whole recipe: the preparation of the data, the choices and the fitting. Every step that learns from the data must be repeated in every fold.</div>

  <p>What happens otherwise is shown in <a href="/machine-learning/split-and-leakage/preprocessing-inside-the-split/">Preprocessing Inside the Split</a>.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>References</h2>
  </div>

  <ul class="bullets">
    <li><span dir="ltr">Bates S, Hastie T, Tibshirani R (2024). Cross-validation: what does it estimate and how well does it do it? <em>Journal of the American Statistical Association</em> 119(546), 1434–1445.</span></li>
    <li><span dir="ltr">Stone M (1974). Cross-validatory choice and assessment of statistical predictions. <em>Journal of the Royal Statistical Society, Series B</em> 36(2), 111–147.</span></li>
  </ul>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Carry out k-fold cross-validation</li>
        <li>Use the leave-one-out formula for least squares</li>
        <li>Explain why few folds exaggerate the error</li>
        <li>Say what the result estimates</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next</h2>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/machine-learning/cross-validation/repeated-and-grouped-cross-validation/">Lesson 2: Repeated, Stratified and Grouped Cross-Validation</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">Previous</div>
        <div class="mini-body"><a href="/machine-learning/evaluation-metrics/">Block 3: Evaluation Metrics</a></div>
      </div>
    </div>
  </div>
</section>
