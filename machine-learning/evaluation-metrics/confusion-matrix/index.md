---
layout: default
title: "The Confusion Matrix and Prevalence"
description: "Sensitivity, specificity, precision and accuracy from four counts, why accuracy misleads with rare events, and how precision depends on prevalence."
permalink: /machine-learning/evaluation-metrics/confusion-matrix/
sidebar: false
learning_resource: true
translation_pair: confusion-matrix-and-prevalence
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">Machine Learning, Block 3</span>
        <span class="badge">Lesson 1</span>
        <span class="badge">Classification</span>
        <span class="badge">Rare events</span>
      </div>
      <h1>The Confusion Matrix and Prevalence</h1>
      <p><a href="/ar/machine-learning/evaluation-metrics/confusion-matrix/" lang="ar" dir="rtl">اقرأ بالعربية: مصفوفة الالتباس والانتشار</a></p>
      <p class="lead">One model can be 90% accurate and still raise mostly false alarms. Four counts show why.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/machine-learning/evaluation-metrics/">Back to the block</a>
        <a class="btn btn-outline" href="/machine-learning/">Machine Learning home</a>
      </div>
      <p class="muted-mini">The numbers are an invented example.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Four counts</h2>
  </div>

  <p>A model screens 1,000 people for a disease. Of these, 50 are ill, so the <strong>prevalence</strong> is 5%. The model flags some people as positive. Four things can happen:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Confusion matrix for 1,000 people">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Confusion matrix</caption>
      <thead><tr><th scope="col">Truth</th><th scope="col">Flagged</th><th scope="col">Not flagged</th></tr></thead>
      <tbody>
        <tr><th scope="row">Ill</th><td>40 true positives (TP)</td><td>10 false negatives (FN)</td></tr>
        <tr><th scope="row">Healthy</th><td>95 false positives (FP)</td><td>855 true negatives (TN)</td></tr>
      </tbody>
    </table>
  </div>

  <p>Every metric in this lesson is calculated from these four counts. Report them, and readers can calculate the rest themselves.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) Each metric answers its own question</h2>
  </div>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Five metrics with their question, formula and value">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Metrics of the example</caption>
      <thead><tr><th scope="col">Metric</th><th scope="col">Question</th><th scope="col">Value</th></tr></thead>
      <tbody>
        <tr><th scope="row">Sensitivity (recall)</th><td>Which share of the ill is found?</td><td>40/50 = 80%</td></tr>
        <tr><th scope="row">Specificity</th><td>Which share of the healthy is left in peace?</td><td>855/950 = 90%</td></tr>
        <tr><th scope="row">Precision (positive predictive value)</th><td>Which share of the flagged is really ill?</td><td>40/135 = 29.6%</td></tr>
        <tr><th scope="row">Negative predictive value</th><td>Which share of the others is really healthy?</td><td>855/865 = 98.8%</td></tr>
        <tr><th scope="row">Accuracy</th><td>Which share of all decisions is right?</td><td>895/1000 = 89.5%</td></tr>
      </tbody>
    </table>
  </div>

  <p>Sensitivity and precision both start from the 40 people found, but they divide by different groups: by everyone who is ill, or by everyone who was flagged. Confusing them is the error described in <a href="/probability/conditional/base-rate-neglect-and-fallacies/">Base-Rate Neglect</a>.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) Why accuracy misleads with rare events</h2>
  </div>

  <p>A “model” that never flags anyone is right for all 950 healthy people. Its accuracy is 95%, higher than the 89.5% of the real model, and it finds nobody.</p>

  <div class="card"><strong>Rule.</strong> Always compare accuracy with the share of the most common class. Below that value, accuracy alone gives no reason to use the model.</div>

  <p>Accuracy treats a missed patient and a false alarm as equally bad. If they are not, look at sensitivity and specificity separately, or use costs as in the next lesson.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) Precision depends on prevalence</h2>
  </div>

  <p>With sensitivity Se, specificity Sp and prevalence π, Bayes’ theorem gives</p>

  <div class="card">
  \[
  \text{PPV}=\frac{\pi\,Se}{\pi\,Se+(1-\pi)(1-Sp)}
  \]
  </div>

  <p>Keep the sensitivity at 80% and the specificity at 90%, and change only the prevalence:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Precision and accuracy at four prevalences">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Same model, different populations</caption>
      <thead><tr><th scope="col">Prevalence</th><th scope="col">Precision</th><th scope="col">Accuracy</th></tr></thead>
      <tbody>
        <tr><th scope="row">50%</th><td>88.9%</td><td>85.0%</td></tr>
        <tr><th scope="row">20%</th><td>66.7%</td><td>88.0%</td></tr>
        <tr><th scope="row">5%</th><td>29.6%</td><td>89.5%</td></tr>
        <tr><th scope="row">1%</th><td>7.5%</td><td>89.9%</td></tr>
      </tbody>
    </table>
  </div>

  <p>This is why a precision measured on a test set with equal classes says nothing direct about use in a population where the event is rare. If the test set was balanced on purpose, recalculate the precision with the real prevalence.</p>

  <p>The formula also assumes that sensitivity and specificity stay the same. They can change too, for example if the patients in the new population are less severely ill.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) The F1 score</h2>
  </div>

  <p>F1 is the harmonic mean of precision and sensitivity:</p>

  <div class="card">
  \[
  F_1=\frac{2\,TP}{2\,TP+FP+FN}=\frac{80}{185}=0.432
  \]
  </div>

  <p>It ignores the true negatives, and because it contains precision, it changes with the prevalence. Two F1 scores are comparable only on the same test data. Use it if finding events matters and correct rejections do not, and report precision and sensitivity next to it.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>6) How precise are these numbers?</h2>
  </div>

  <p>The test set has 1,000 people, but the sensitivity rests on only 50 of them. The 95% Wilson interval for 40 out of 50 runs from 67.0% to 88.8%. For the specificity, 855 out of 950, it runs from 87.9% to 91.7%.</p>

  <p>With rare events, plan the test set by the number of events, not by the number of rows. The lesson <a href="/machine-learning/split-and-leakage/how-to-split-data/">How to Split Data</a> shows how precision grows with the number of cases.</p>

</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Read a confusion matrix</li>
        <li>Tell sensitivity from precision</li>
        <li>Compare accuracy with the most common class</li>
        <li>Recalculate precision for another prevalence</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next</h2>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/machine-learning/evaluation-metrics/roc-auc-and-thresholds/">Lesson 2: ROC, AUC and Choosing a Threshold</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">Previous</div>
        <div class="mini-body"><a href="/machine-learning/split-and-leakage/">Block 2: Train/Test Split and Leakage</a></div>
      </div>
    </div>
  </div>
</section>
