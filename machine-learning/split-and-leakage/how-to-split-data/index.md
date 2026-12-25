---
layout: default
title: "How to Split Data"
description: "Choose a data split that imitates how the model will be used: random, stratified, by group or by time, with the precision of a test set in numbers."
permalink: /machine-learning/split-and-leakage/how-to-split-data/
sidebar: false
learning_resource: true
translation_pair: how-to-split-data
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">Machine Learning, Block 2</span>
        <span class="badge">Lesson 1</span>
        <span class="badge">Training and test</span>
        <span class="badge">Groups and time</span>
      </div>
      <h1>How to Split Data</h1>
      <p><a href="/ar/machine-learning/split-and-leakage/how-to-split-data/" lang="ar" dir="rtl">اقرأ بالعربية: كيف نقسم البيانات؟</a></p>
      <p class="lead">A test set is useful only if it resembles the cases the model will meet later. The way you split the data decides which question the test answers.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/machine-learning/split-and-leakage/">Back to the block</a>
        <a class="btn btn-outline" href="/machine-learning/">Machine Learning home</a>
      </div>
      <p class="muted-mini">The lesson assumes that you know why training error is too optimistic.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Three jobs for the data</h2>
  </div>

  <p>The lesson <a href="/modeling/model-fit-comparison/train-vs-test/">Train vs Test Performance</a> explains why a model must be judged on data it has not seen. In practice the data have three jobs:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Roles of training, validation and test data">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>What each part is used for</caption>
      <thead><tr><th scope="col">Part</th><th scope="col">Used to</th><th scope="col">How often</th></tr></thead>
      <tbody>
        <tr><th scope="row">Training</th><td>fit the model</td><td>many times</td></tr>
        <tr><th scope="row">Validation</th><td>choose between models and settings</td><td>many times</td></tr>
        <tr><th scope="row">Test</th><td>estimate the performance of the final model</td><td>once</td></tr>
      </tbody>
    </table>
  </div>

  <p>Cross-validation often replaces the separate validation part. If you use the test data to choose a model, they have become validation data, and you no longer have a test.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) How precise is a test set?</h2>
  </div>

  <p>An accuracy measured on n independent test cases is a sample proportion. Its standard error is</p>

  <div class="card">
  \[
  \sqrt{\frac{p(1-p)}{n}}.
  \]
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Standard error of a measured accuracy by test set size">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>True accuracy 80%</caption>
      <thead><tr><th scope="col">Test cases</th><th scope="col">Standard error</th></tr></thead>
      <tbody>
        <tr><th scope="row">50</th><td>5.7 points</td></tr>
        <tr><th scope="row">100</th><td>4.0 points</td></tr>
        <tr><th scope="row">200</th><td>2.8 points</td></tr>
        <tr><th scope="row">1,000</th><td>1.3 points</td></tr>
      </tbody>
    </table>
  </div>

  <p>With 80 correct predictions out of 100, the 95% Wilson interval runs from 71.1% to 86.7%. A difference of 2 points between two models on such a test set says very little.</p>

  <p>A larger test set leaves fewer cases for training. No percentage is right for every study: 20% of a million cases is far more than needed, and 20% of 60 cases is only 12. With few cases, cross-validation uses the data better.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) Random and stratified splits</h2>
  </div>

  <p>A random split is suitable if the rows are independent and future cases come from the same population. A <strong>stratified</strong> split also keeps the share of each class equal in all parts.</p>

  <div class="card"><strong>Example.</strong> Of 1,000 cases, 50 have the event, and 200 cases are drawn for the test set. A random split puts 10 events in the test set on average, with a standard deviation of 2.8. In about 10% of the splits there are 5 or fewer, or 15 or more. A stratified split always gives exactly 10.</div>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) Several rows from the same unit</h2>
  </div>

  <p>If a patient, a school or a machine contributes several rows, those rows resemble each other. A random split of rows then puts the same patient on both sides, and the model can score by recognizing the patient.</p>

  <div class="card"><strong>Simulated example.</strong> There are 100 patients with 5 records each. The outcome belongs to the patient and was assigned by chance, so no model can do better than 50% on new patients. The ten measurements of a record vary around the patient’s own level. A rule that copies the outcome of the most similar training record reaches about 89% with a random split of rows, and about 50% when whole patients are kept together (averages over 4,000 simulated datasets).</div>

  <p>Split by patient, not by row, whenever the model will be used for new patients. This is called a <strong>group</strong> split.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) Data ordered in time</h2>
  </div>

  <p>A forecast may use only the past. With a random split, the days just before and just after a test day are in the training data, so the model fills a gap instead of forecasting.</p>

  <p>Take a series that changes every day by an independent step with mean 0 and variance 1. The mean squared error of the best prediction is:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Mean squared error of three predictions of a random walk">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>A series with independent daily steps</caption>
      <thead><tr><th scope="col">Task</th><th scope="col">Mean squared error</th></tr></thead>
      <tbody>
        <tr><th scope="row">Fill one missing day from both neighbors</th><td>0.5</td></tr>
        <tr><th scope="row">Forecast the next day</th><td>1</td></tr>
        <tr><th scope="row">Forecast 10 days ahead</th><td>10</td></tr>
      </tbody>
    </table>
  </div>

  <p>Train on the earlier period and test on the later one, at the same distance into the future as in real use.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>6) Which split do I need?</h2>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Choosing a split by the intended use of the model">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Imitate the intended use</caption>
      <thead><tr><th scope="col">The model will predict</th><th scope="col">Split</th></tr></thead>
      <tbody>
        <tr><th scope="row">new, independent cases</th><td>random, stratified by class</td></tr>
        <tr><th scope="row">new patients, schools or sites</th><td>by group</td></tr>
        <tr><th scope="row">the future</th><td>by time</td></tr>
        <tr><th scope="row">the future of new patients</th><td>by group and by time</td></tr>
      </tbody>
    </table>
  </div>

  <p>Split before you look for patterns in the data, record the seed, and store which rows are in the test set.</p>

</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Name the jobs of training, validation and test data</li>
        <li>Attach a standard error to a measured accuracy</li>
        <li>Choose between random, stratified, group and time splits</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next</h2>
      <p style="margin:0;">Even a good split fails if information crosses it. The next lesson names the ways this happens.</p>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/machine-learning/split-and-leakage/types-of-data-leakage/">Lesson 2: Types of Data Leakage →</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">Previous</div>
        <div class="mini-body"><a href="/machine-learning/split-and-leakage/">Block 2: Split and Leakage</a></div>
      </div>
    </div>
  </div>
</section>
