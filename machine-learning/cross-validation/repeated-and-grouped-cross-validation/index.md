---
layout: default
title: "Repeated, Stratified and Grouped Cross-Validation"
description: "How to choose folds: repeat the division, balance rare classes, keep groups together and respect time. And why the usual interval is too narrow."
permalink: /machine-learning/cross-validation/repeated-and-grouped-cross-validation/
sidebar: false
learning_resource: true
translation_pair: repeated-and-grouped-cross-validation
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">Machine Learning, Block 5</span>
        <span class="badge">Lesson 2</span>
        <span class="badge">Groups</span>
        <span class="badge">Time</span>
      </div>
      <h1>Repeated, Stratified and Grouped Cross-Validation</h1>
      <p><a href="/ar/machine-learning/cross-validation/repeated-and-grouped-cross-validation/" lang="ar" dir="rtl">اقرأ بالعربية: التحقق المتقاطع المتكرر والطبقي وحسب المجموعات</a></p>
      <p class="lead">The folds must imitate the way the model will be used. A random division does this only if the cases are independent.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/machine-learning/cross-validation/">Back to the block</a>
        <a class="btn btn-outline" href="/machine-learning/">Machine Learning home</a>
      </div>
      <p class="muted-mini">The simulated numbers use 50 cases, 10 predictors without effect and error variance 1.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Repeating the division</h2>
  </div>

  <p>Another random division gives another result. <strong>Repeated</strong> cross-validation carries out the procedure many times and averages. We simulated how much this helps:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Standard deviation of the 5-fold cross-validation error">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Spread of the 5-fold result, whose mean is 1.39</caption>
      <thead><tr><th scope="col">Source</th><th scope="col">Standard deviation</th></tr></thead>
      <tbody>
        <tr><th scope="row">Other divisions of the same data</th><td>0.16</td></tr>
        <tr><th scope="row">New data, one division</th><td>0.36</td></tr>
        <tr><th scope="row">New data, average of 20 divisions</th><td>0.32</td></tr>
      </tbody>
    </table>
  </div>

  <p>Repeating removes the chance of the division. It does not remove the chance of the sample, and that is the larger part here. Twenty repetitions of 50 cases are not 1,000 cases.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) How uncertain is the result?</h2>
  </div>

  <p>A common shortcut treats the errors of the cases as independent and calculates the mean ± 1.96 standard errors. The errors are not independent: the models of different folds share most of their training cases. In our simulation with 10 folds, this “95%” interval contained the average error of such models in only 86% of the datasets, and the error of the final model in 84%.</p>

  <p>Bengio and Grandvalet (2004) proved that no unbiased estimator of the variance of k-fold cross-validation exists that works for every distribution. Report the result as an estimate, state the number of folds and repetitions, and call such an interval a rough guide.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) Rare classes</h2>
  </div>

  <p>Suppose 10 of 100 cases have the event, and you use 10 random folds. A given fold then contains no event at all with probability 0.33, and sensitivity cannot be calculated in it. <strong>Stratified</strong> folds are drawn separately within each class. Here every fold gets exactly one event.</p>

  <p>Even then one event per fold is little. Collect the predictions of all folds first and calculate sensitivity once from all 10 events.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) Groups stay together</h2>
  </div>

  <p>Now 20 people were measured 5 times each. With 5 random folds of 20 rows, a person’s other rows are almost always in the training part: all five rows fall into the same fold with probability 0.001. The model can recognize the person instead of learning the relationship.</p>

  <p>If the model is meant for <strong>new</strong> people, divide the people and not the rows. The same holds for patients of a hospital, pupils of a school or measurements at one place. Roberts and colleagues (2017) reviewed such structures in ecology and recommend folds made of blocks whenever cases depend on each other. The <a href="/modeling/case-study/">penguin case study</a> leaves out one nest at a time.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) Time runs forward</h2>
  </div>

  <p>A forecast may use the past only. Random folds would train on Friday to predict Wednesday. Let the training part grow and always test on what comes next:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Forward validation with eight months">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Forward validation</caption>
      <thead><tr><th scope="col">Step</th><th scope="col">Training months</th><th scope="col">Test month</th></tr></thead>
      <tbody>
        <tr><th scope="row">1</th><td>1 to 4</td><td>5</td></tr>
        <tr><th scope="row">2</th><td>1 to 5</td><td>6</td></tr>
        <tr><th scope="row">3</th><td>1 to 6</td><td>7</td></tr>
        <tr><th scope="row">4</th><td>1 to 7</td><td>8</td></tr>
      </tbody>
    </table>
  </div>

  <p>If you need a forecast three months ahead, leave a gap of two months between the training part and the test month.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>6) Which folds for which data?</h2>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Type of folds by structure of the data">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Choose the folds by the intended use</caption>
      <thead><tr><th scope="col">Data</th><th scope="col">Folds</th></tr></thead>
      <tbody>
        <tr><th scope="row">Independent cases</th><td>random, repeated if possible</td></tr>
        <tr><th scope="row">A rare class</th><td>stratified</td></tr>
        <tr><th scope="row">Several rows per person, place or family</th><td>whole groups</td></tr>
        <tr><th scope="row">Forecasts</th><td>forward in time</td></tr>
      </tbody>
    </table>
  </div>

</section>

<section class="section">
  <div class="section-head">
    <h2>References</h2>
  </div>

  <ul class="bullets">
    <li><span dir="ltr">Bengio Y, Grandvalet Y (2004). No unbiased estimator of the variance of k-fold cross-validation. <em>Journal of Machine Learning Research</em> 5, 1089–1105.</span></li>
    <li><span dir="ltr">Roberts DR, Bahn V, Ciuti S, et al. (2017). Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. <em>Ecography</em> 40(8), 913–929.</span></li>
  </ul>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Say what repetition improves and what it does not</li>
        <li>Treat cross-validation intervals with caution</li>
        <li>Keep related cases in the same fold</li>
        <li>Validate forecasts forward in time</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next</h2>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/machine-learning/cross-validation/nested-cross-validation/">Lesson 3: Choosing and Evaluating a Model: Nested Cross-Validation</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">Previous</div>
        <div class="mini-body"><a href="/machine-learning/cross-validation/k-fold-cross-validation/">Lesson 1: K-Fold Cross-Validation</a></div>
      </div>
    </div>
  </div>
</section>
