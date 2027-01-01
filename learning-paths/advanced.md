---
layout: default
title: Advanced Learning Path
description: Explore advanced statistical theory, machine learning, and high-level modeling techniques.
permalink: /learning-paths/advanced/
learning_resource: true
translation_pair: advanced-path-hub
---

<section class="hero hero-section">
  <div class="content-narrow">

    <h1>Advanced Learning Path</h1>
    <p><a href="/ar/learning-paths/advanced/" lang="ar" dir="rtl">اقرأ بالعربية: المسار المتقدم</a></p>

    <p class="lead">
      This path focuses on deep theory, advanced modeling, and machine learning.
      It connects statistical foundations with modern data science.
    </p>

    <div class="hero-actions">
      <a class="btn" href="#start">Start Advanced Path</a>
      <a class="btn btn-outline" href="/learning-paths/">View All Paths</a>
    </div>

    <div class="note">
      <strong>Prerequisite:</strong> Strong understanding of inference and regression.
    </div>

  </div>
</section>

---

<section class="section" id="start">
  <div class="section-head">
    <h2>Learning Steps</h2>
    <p>Focus on theory, complexity, and advanced applications.</p>
  </div>

  <div class="grid grid-3">

    <!-- STEP 1 -->
    <div class="card">
      <div class="pill">Step 1</div>
      <h3>Mathematical Statistics</h3>
      <p class="muted-mini">Curriculum overview: seven theory blocks with 35 published lessons.</p>
      <p>Understand the theory behind statistical methods.</p>

      <ul class="bullets">
        <li>Estimation theory</li>
        <li>Distributions</li>
        <li>Theoretical properties</li>
      </ul>

      <p class="esa-advanced-study"><strong>Study:</strong> <a href="/mathematical-statistics/maximum-likelihood-estimation/definition-of-mle/">maximum likelihood estimation</a>, <a href="/mathematical-statistics/likelihood-and-log-likelihood/score-function/">the score function</a>, <a href="/mathematical-statistics/fisher-information-and-efficiency/cramer-rao-lower-bound/">the Cramér–Rao bound</a>, and <a href="/mathematical-statistics/asymptotic-theory/delta-method/">the delta method</a>.</p>
      <p><strong>Checkpoint:</strong> Explain when an estimator is unbiased or asymptotically normal, and why the Cramér–Rao bound requires regularity conditions.</p>

      <a class="card-foot" href="/mathematical-statistics/">View theory overview →</a>
    </div>

    <!-- STEP 2 -->
    <div class="card">
      <div class="pill">Step 2</div>
      <h3>Advanced Modeling</h3>
      <p>Work with more complex models and methods.</p>

      <ul class="bullets">
        <li>Model selection</li>
        <li>Regularization</li>
        <li>Complex regression</li>
      </ul>

      <p class="esa-advanced-study"><strong>Study:</strong> <a href="/modeling/extensions/logistic-regression/">logistic regression</a>, <a href="/modeling/extensions/interpreting-logistic-coefficients/">odds-ratio interpretation</a>, and <a href="/modeling/extensions/glm/">generalized linear models</a>. Then follow the <a href="/modeling/case-study/">case study with penguin data</a>.</p>
      <p><strong>Checkpoint:</strong> Explain why logistic coefficients are log-odds effects rather than changes in probability.</p>

      <a class="card-foot" href="/modeling/extensions/">Explore modeling extensions →</a>
    </div>

    <!-- STEP 3 -->
    <div class="card">
      <div class="pill">Step 3</div>
      <h3>Machine Learning</h3>
      <p class="muted-mini">Curriculum overview: four blocks with 3 lessons each are published; more are planned.</p>
      <p>Learn statistical foundations of ML methods.</p>

      <ul class="bullets">
        <li>Supervised learning</li>
        <li>Unsupervised learning</li>
        <li>Model evaluation</li>
      </ul>

      <p class="esa-advanced-study"><strong>Study now:</strong> <a href="/modeling/model-fit-comparison/train-vs-test/">training versus test evaluation</a> and <a href="/modeling/model-fit-comparison/overfitting/">overfitting</a> (published). Then study <a href="/machine-learning/split-and-leakage/">data splitting and leakage</a> (3 lessons), <a href="/machine-learning/evaluation-metrics/">evaluation metrics</a> (3 lessons), <a href="/machine-learning/cross-validation/">cross-validation</a> (3 lessons) and <a href="/machine-learning/model-comparison/">model comparison</a> (3 lessons). Lessons on supervised and unsupervised methods remain planned.</p>
      <p><strong>Checkpoint:</strong> Identify why tuning and evaluating on the same test data can lead to optimistic performance estimates.</p>

      <a class="card-foot" href="/machine-learning/">View curriculum overview →</a>
    </div>

    <!-- STEP 4 -->
    <div class="card">
      <div class="pill">Step 4</div>
      <h3>Data Mining</h3>
      <p class="muted-mini">Curriculum overview; detailed lessons are planned.</p>
      <p>Discover patterns and structure in data.</p>

      <ul class="bullets">
        <li>Clustering</li>
        <li>Association rules</li>
        <li>Anomaly detection</li>
      </ul>

      <p class="esa-advanced-study"><strong>Study now:</strong> <a href="/applied-statistics/study-design/bias-confounding/">bias and confounding</a> (published). Detailed clustering, association-rule and anomaly-detection lessons remain planned.</p>
      <p><strong>Checkpoint:</strong> Explain why finding a pattern in observational data does not by itself establish a causal mechanism.</p>

      <a class="card-foot" href="/data-mining/">View curriculum overview →</a>
    </div>

    <!-- STEP 5 -->
    <div class="card">
      <div class="pill">Step 5</div>
      <h3>Evaluation & Strategy</h3>
      <p>Understand limitations and choose the right methods.</p>

      <ul class="bullets">
        <li>Bias vs variance</li>
        <li>Model comparison</li>
        <li>Practical decision-making</li>
      </ul>

      <p class="esa-advanced-study"><strong>Study:</strong> <a href="/modeling/model-fit-comparison/aic-bic/">AIC and BIC</a>, <a href="/modeling/diagnostics/residual-plots/">residual diagnostics</a>, and <a href="/modeling/diagnostics/cooks-distance/">Cook's distance</a>.</p>
      <p><strong>Checkpoint:</strong> Distinguish predictive performance, model-selection criteria and influential-observation diagnostics.</p>

      <a class="card-foot" href="/modeling/model-fit-comparison/">Explore model evaluation →</a>
    </div>

    <!-- PRACTICE -->
    <div class="card card-highlight">
      <div class="pill">Practice</div>
      <h3>Advanced Workflows</h3>
      <p class="muted-mini">Software curriculum overview; eight introductory guides exist, advanced tutorials are planned.</p>
      <p>Combine theory and implementation.</p>

      <ul class="bullets">
        <li>End-to-end ML pipelines</li>
        <li>Advanced coding workflows</li>
        <li>Real-world datasets</li>
      </ul>

      <p class="esa-advanced-study"><strong>Practice now:</strong> Work through the <a href="/applied-statistics/practice/">published applied-statistics practice overview</a>; advanced software tutorials and complete ML workflows are planned.</p>
      <p><strong>Checkpoint:</strong> Outline a defensible workflow from research design through diagnostics, model comparison and reporting.</p>

      <a class="card-foot" href="/software/">View software overview →</a>
    </div>

  </div>
</section>

---

<section class="section section-soft">
  <div class="callout">
    <div class="callout-copy">
      <h2>What defines this level</h2>
      <ul class="bullets">
        <li>You understand why methods work, not just how</li>
        <li>You choose methods based on context</li>
        <li>You connect statistics with machine learning</li>
      </ul>
    </div>

    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">Important</div>
        <div class="mini-body">
          Always question model assumptions and limitations.
        </div>
      </div>

      <div class="mini">
        <div class="mini-title">Tip</div>
        <div class="mini-body">
          Focus on insight, not complexity.
        </div>
      </div>
    </div>
  </div>
</section>