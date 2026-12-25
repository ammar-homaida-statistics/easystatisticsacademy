---
layout: default
title: "Types of Data Leakage"
description: "What data leakage is and how it enters a model: predictors from the future, copies and groups, repeated use of the test set, with worked numbers and checks."
permalink: /machine-learning/split-and-leakage/types-of-data-leakage/
sidebar: false
learning_resource: true
translation_pair: types-of-data-leakage
math: true
---
<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">Machine Learning, Block 2</span>
        <span class="badge">Lesson 2</span>
        <span class="badge">Leakage</span>
        <span class="badge">Checks</span>
      </div>
      <h1>Types of Data Leakage</h1>
      <p><a href="/ar/machine-learning/split-and-leakage/types-of-data-leakage/" lang="ar" dir="rtl">اقرأ بالعربية: أنواع تسرب البيانات</a></p>
      <p class="lead">Leakage means that a model is built or judged with information it will not have when it is used. The reported performance is then better than the real one.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/machine-learning/split-and-leakage/">Back to the block</a>
        <a class="btn btn-outline" href="/machine-learning/">Machine Learning home</a>
      </div>
      <p class="muted-mini">Leakage is an error of design. A better algorithm does not repair it.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) A predictor that comes after the outcome</h2>
  </div>

  <p>This is called <strong>target leakage</strong>. The predictor is a consequence of the outcome, or was recorded after it.</p>

  <p>Invented example: a hospital wants to predict pneumonia at admission. The file has 1,000 patients and a column “antibiotic given during the stay”.</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Pneumonia and antibiotics in the invented file">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Number of patients</caption>
      <thead><tr><th scope="col">Diagnosis</th><th scope="col">Antibiotic</th><th scope="col">No antibiotic</th></tr></thead>
      <tbody>
        <tr><th scope="row">Pneumonia</th><td>90</td><td>10</td></tr>
        <tr><th scope="row">No pneumonia</th><td>45</td><td>855</td></tr>
      </tbody>
    </table>
  </div>

  <p>The rule “antibiotic, therefore pneumonia” is correct for 90 + 855 = 945 patients, an accuracy of 94.5%, and it finds 90 of the 100 cases. A random test set confirms this, because it has the same column.</p>

  <p>At admission, however, nobody has received an antibiotic yet. The rule then finds 0 of the 100 cases. Its accuracy is still 90%, which also shows that accuracy alone says little about a rare outcome.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) Copies on both sides</h2>
  </div>

  <p>Suppose the outcome is pure chance with two equally likely classes, and 20% of the rows have an exact copy elsewhere in the file. If 200 of 1,000 rows are drawn for the test set, a copied test row has its copy in the training data with probability 800/999 = 0.801. A rule that looks up identical rows and guesses otherwise reaches</p>

  <div class="card">
  \[
  0.5 + 0.5(0.20)(0.801) = 0.58,
  \]
  </div>

  <p>that is 58% where only 50% is possible for new cases. Remove copies before the split. Rows from the same person are a weaker form of the same problem and need the group split of the previous lesson.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) Information from the future</h2>
  </div>

  <p>A predictor may be correct and still use later data: the average of the whole year in a forecast for March, or a value that was revised months afterwards. Ask of every column: would I have known this number at the moment of prediction?</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) The test set used many times</h2>
  </div>

  <p>Compare 20 useless models, each with a true accuracy of 50%, on the same 100 test cases. If their results are independent, the best of them shows 59% on average. The number describes the luck of the winner, not its quality. Choose with validation data or cross-validation, and use the test set once.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) Preparation steps that see the test data</h2>
  </div>

  <p>Selecting predictors, filling in missing values or scaling with all rows lets the test data influence the model. The next lesson shows how large this effect can be and how to avoid it.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>6) How to look for leakage</h2>
  </div>

  <div class="card">
    <ul class="bullets">
      <li><strong>Dates:</strong> note for every predictor when it becomes known.</li>
      <li><strong>One dominant predictor:</strong> a single column that predicts almost perfectly should be treated with suspicion until you know why it works.</li>
      <li><strong>Copies and identifiers:</strong> count duplicate rows and check that no unit is on both sides.</li>
      <li><strong>A stricter split:</strong> if performance falls sharply with a split by group or by time, find out why.</li>
      <li><strong>New data:</strong> cases collected later, elsewhere, are the strongest check.</li>
    </ul>
  </div>

  <p>None of these checks proves that there is no leakage. The problem is common: Kapoor and Narayanan (2023) collected earlier reviews that found it in 294 papers from 17 fields.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>References</h2>
  </div>

  <p class="muted-mini">Kapoor, S. and Narayanan, A. (2023). Leakage and the reproducibility crisis in machine-learning-based science. Patterns, 4(9), 100804.</p>

  <p class="muted-mini">Kaufman, S., Rosset, S., Perlich, C. and Stitelman, O. (2012). Leakage in data mining: formulation, detection, and avoidance. ACM Transactions on Knowledge Discovery from Data, 6(4), article 15.</p>

</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Define leakage and name its common forms</li>
        <li>Explain why a random test set does not reveal target leakage</li>
        <li>Check a dataset for copies, shared units and late predictors</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next</h2>
      <p style="margin:0;">The most frequent hidden form comes from preparing the data before the split.</p>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/machine-learning/split-and-leakage/preprocessing-inside-the-split/">Lesson 3: Preprocessing Inside the Split →</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">Previous</div>
        <div class="mini-body"><a href="/machine-learning/split-and-leakage/how-to-split-data/">Lesson 1: How to Split Data</a></div>
      </div>
    </div>
  </div>
</section>
