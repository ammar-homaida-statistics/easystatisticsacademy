---
layout: default
title: Machine Learning
description: Core ML ideas with correct evaluation—training, testing, bias/variance, and model validation.
permalink: /machine-learning/
sidebar: false
learning_resource: true
translation_pair: machine-learning-section
---

<!-- HERO -->
<section class="hero hero-section">
  <div class="hero-card hero-split">

    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">Supervised learning</span>
        <span class="badge">Evaluation</span>
        <span class="badge">Validation</span>
        <span class="badge">Generalization</span>
      </div>

      <h1>Machine Learning</h1>
      <p><a href="/ar/machine-learning/" lang="ar" dir="rtl">اقرأ هذا القسم بالعربية</a></p>

      <p class="lead">
        Learn machine learning with strong statistical thinking —
        focusing on evaluation, validation, and avoiding misleading results.
      </p>

      <p class="muted-mini">
        4 of 6 blocks available • Evaluation-first • Built on modeling
      </p>

      <div class="hero-actions">
        <a class="btn" href="#blocks">Start Learning</a>
        <a class="btn btn-outline" href="/data-mining/">Next: Data Mining</a>
      </div>

      <div style="background:#fff3cd; border:1px solid #ffeeba; padding:12px 14px; margin:14px 0; border-radius:8px;">
        <strong>⚠️ Important</strong> — This section emphasizes correct evaluation and interpretation.
        Machine learning without proper validation leads to misleading conclusions.
      </div>

    </div>

    <div class="hero-panel">
      <div class="panel-card">

        <h2 class="panel-title">Suggested learning order</h2>

        <ol class="quickstart">
          <li>ML vs statistics</li>
          <li><a href="/machine-learning/split-and-leakage/">Train/test split</a></li>
          <li><a href="/machine-learning/evaluation-metrics/">Evaluation metrics</a></li>
          <li>Bias–variance</li>
          <li><a href="/machine-learning/cross-validation/">Cross-validation</a></li>
          <li>Model comparison</li>
        </ol>

      </div>
    </div>

  </div>
</section>

<!-- BLOCKS -->
<section class="section" id="blocks">

  <div class="section-head">
    <h2>Blocks (Unit Structure)</h2>
    <p>
      This unit focuses on learning machine learning correctly —
      especially how models are evaluated and validated.
    </p>
  </div>

  <div class="grid grid-2">

    <!-- BLOCK 1 -->
    <div class="card lesson-card">
      <h3>Block 1 — ML vs Statistics</h3>
      <p>
        Understand prediction vs inference, modeling goals,
        and why evaluation is central in machine learning.
      </p>
      <span class="pill">Coming soon</span>
    </div>

    <!-- BLOCK 2 -->
    <div class="card lesson-card">
      <h3>Block 2 — Train/Test Split & Leakage</h3>
      <p>
        Learn how to split data correctly and avoid data leakage
        that invalidates model performance.
      </p>
      <a class="btn btn-outline" href="/machine-learning/split-and-leakage/">Open the block: 3 lessons</a>
    </div>

    <!-- BLOCK 3 -->
    <div class="card lesson-card">
      <h3>Block 3 — Evaluation Metrics</h3>
      <p>
        Classification and regression metrics: accuracy, precision/recall,
        ROC-AUC, MAE, RMSE, and when each is appropriate.
      </p>
      <a class="btn btn-outline" href="/machine-learning/evaluation-metrics/">Open the block: 3 lessons</a>
    </div>

    <!-- BLOCK 4 -->
    <div class="card lesson-card">
      <h3>Block 4 — Bias–Variance Tradeoff</h3>
      <p>
        Understand underfitting vs overfitting and how model complexity
        affects generalization.
      </p>
      <span class="pill">Coming soon</span>
    </div>

    <!-- BLOCK 5 -->
    <div class="card lesson-card">
      <h3>Block 5 — Cross-Validation</h3>
      <p>
        k-fold and repeated validation techniques for reliable
        model selection and evaluation.
      </p>
      <a class="btn btn-outline" href="/machine-learning/cross-validation/">Open the block: 3 lessons</a>
    </div>

    <!-- BLOCK 6 -->
    <div class="card lesson-card">
      <h3>Block 6 — Model Comparison & Baselines</h3>
      <p>
        Compare models correctly, use baselines, and avoid
        false improvements from complex models.
      </p>
      <a class="btn btn-outline" href="/machine-learning/model-comparison/">Open the block: 3 lessons</a>
    </div>

  </div>
</section>

<!-- GOAL -->
<section class="section section-slim">
  <div class="callout">

    <div class="callout-copy">
      <h2>Goal of this unit</h2>
      <ul class="bullets">
        <li>Understand machine learning as prediction under uncertainty</li>
        <li>Evaluate models correctly</li>
        <li>Avoid data leakage and overfitting</li>
        <li>Build reliable and reproducible workflows</li>
      </ul>
    </div>

    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">Next</div>
        <div class="mini-body">
          Continue to <strong>Data Mining</strong>
        </div>
      </div>
      <div class="mini">
        <div class="mini-title">Important</div>
        <div class="mini-body">
          Evaluation is more important than the model itself
        </div>
      </div>
    </div>

  </div>
</section>
