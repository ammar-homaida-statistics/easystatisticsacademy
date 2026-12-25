---
layout: default
title: "Block 2 — Train/Test Split and Leakage"
description: "Three lessons on honest evaluation: how to split data, how leakage enters a model, and why preprocessing belongs inside the split. With a lab."
permalink: /machine-learning/split-and-leakage/
sidebar: false
learning_resource: true
translation_pair: split-and-leakage-hub
---
<section class="hero hero-lesson">
  <div class="hero-card hero-split">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">Machine Learning</span>
        <span class="badge">Split</span>
        <span class="badge">Leakage</span>
      </div>
      <h1>Block 2 — Train/Test Split and Leakage</h1>
      <p><a href="/ar/machine-learning/split-and-leakage/" lang="ar" dir="rtl">اقرأ بالعربية: الوحدة 2 — تقسيم البيانات والتسرب</a></p>
      <p class="lead">A model is only as trustworthy as its evaluation. This block shows how to keep the test data independent of the model.</p>
      <div class="hero-actions">
        <a class="btn" href="/machine-learning/split-and-leakage/how-to-split-data/">Start with Lesson 1</a>
        <a class="btn btn-outline" href="/machine-learning/">Machine Learning home</a>
      </div>
      <p class="muted-mini">Before you start: <a href="/modeling/model-fit-comparison/train-vs-test/">Train vs Test Performance</a>.</p>
    </div>
    <div class="hero-panel">
      <div class="panel-card">
        <h2 class="panel-title">Recommended lesson order</h2>
        <ol class="quickstart">
          <li><a href="/machine-learning/split-and-leakage/how-to-split-data/">How to Split Data</a><span class="meta">Imitate the intended use</span></li>
          <li><a href="/machine-learning/split-and-leakage/types-of-data-leakage/">Types of Data Leakage</a><span class="meta">What must not cross the split</span></li>
          <li><a href="/machine-learning/split-and-leakage/preprocessing-inside-the-split/">Preprocessing Inside the Split</a><span class="meta">Interactive lab, R and Python</span></li>
        </ol>
      </div>
    </div>
  </div>
</section>

<section class="section" id="lessons">
  <div class="section-head">
    <h2>Lessons</h2>
    <p>Read them in order: each lesson uses the previous one.</p>
  </div>
  <div class="grid grid-2">
    <div class="card lesson-card">
      <h3><a href="/machine-learning/split-and-leakage/how-to-split-data/">How to Split Data</a></h3>
      <p>Random, stratified, group and time splits, and how precise a test set is.</p>
      <div class="pill-row"><a class="btn btn-outline" href="/machine-learning/split-and-leakage/how-to-split-data/">Open lesson</a></div>
    </div>
    <div class="card lesson-card">
      <h3><a href="/machine-learning/split-and-leakage/types-of-data-leakage/">Types of Data Leakage</a></h3>
      <p>Late predictors, copies, shared units and repeated use of the test set.</p>
      <div class="pill-row"><a class="btn btn-outline" href="/machine-learning/split-and-leakage/types-of-data-leakage/">Open lesson</a></div>
    </div>
    <div class="card lesson-card">
      <h3><a href="/machine-learning/split-and-leakage/preprocessing-inside-the-split/">Preprocessing Inside the Split</a></h3>
      <p>Why selection before cross-validation makes noise look predictive. With a lab and code.</p>
      <div class="pill-row"><a class="btn btn-outline" href="/machine-learning/split-and-leakage/preprocessing-inside-the-split/">Open lesson</a></div>
    </div>
  </div>
</section>
