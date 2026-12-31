---
layout: default
title: Outliers and Influential Observations
description: Learn how to identify outliers in regression diagnostics, understand their effects on models, and distinguish unusual observations from influential ones.
permalink: /modeling/diagnostics/outliers/
sidebar: false
learning_resource: true
translation_pair: diagnosing-outliers
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_modeling_diagnostics_lesson_v0";

  try {
  localStorage.setItem(KEY, JSON.stringify({
    url: "/modeling/diagnostics/outliers/",
    label: "Outliers and Influential Observations",
    ts: Date.now()
  }));
  } catch (_) {
    // Lesson navigation works when browser storage is unavailable.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Modeling</span>
      <span class="badge">Block 5</span>
      <span class="badge">Diagnostics</span>
      <span class="badge">Outliers</span>
    </div>

    <h1>Outliers and Influential Observations</h1>

    <p><a href="/ar/modeling/diagnostics/outliers/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: القيم الشاذة والمشاهدات المؤثرة</a></p>

    <p class="lead">
      Some observations differ substantially from the rest of the dataset.
    </p>

    <p class="lead">
      These unusual observations can affect regression models, alter conclusions, and reveal important information about the data-generating process.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/modeling/diagnostics/heteroscedasticity/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/modeling/diagnostics/leverage/">
         Next: Leverage →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>What Is an Outlier?</h2>

    <p>
      An outlier is an observation that differs noticeably from the general pattern of the data.
    </p>

    <p>
      Outliers may occur because of unusual circumstances, measurement errors, data entry mistakes, or genuinely rare events.
    </p>

    <p>
      Not every outlier is problematic.
    </p>

    <div class="concept-box">

      <strong>Main idea:</strong>

      <p>
        Outliers are observations that stand apart from the majority of the data and deserve careful investigation.
      </p>

    </div>

    <h2>Why Outliers Matter</h2>

    <p>
      Regression models attempt to represent the overall relationship in a dataset.
    </p>

    <p>
      A small number of unusual observations can sometimes pull the model away from the dominant pattern.
    </p>

    <p>
      This can affect:
    </p>

    <ul class="bullets">

      <li>Coefficient estimates</li>

      <li>Predictions</li>

      <li>Confidence intervals</li>

      <li>Hypothesis tests</li>

    </ul>

    <h2>A Simple Example</h2>

    <p>
      Imagine a scatterplot where nearly all observations follow a clear upward trend.
    </p>

    <p>
      One point appears far above the rest.
    </p>

    <p>
      Depending on its location, that single observation may noticeably alter the fitted regression line.
    </p>

    <h2>Outliers in the Outcome Variable</h2>

    <p>
      Some observations have unusual outcome values.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">

      <li>Exceptionally high income</li>

      <li>Extreme medical measurements</li>

      <li>Unusually large sales figures</li>

    </ul>

    <p>
      These observations often produce large residuals.
    </p>

    <h2>Outliers in Predictor Variables</h2>

    <p>
      Other observations have unusual predictor values.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">

      <li>Extremely old participants</li>

      <li>Very large organizations</li>

      <li>Exceptionally expensive properties</li>

    </ul>

    <p>
      Such observations often play an important role in regression diagnostics.
    </p>

    <h2>Outliers vs Influential Observations</h2>

    <p>
      These concepts are related but not identical.
    </p>

    <div class="table-wrap">

      <table>
<caption>Outliers and influential observations</caption>

        <thead>
          <tr>
            <th scope="col">Concept</th>
            <th scope="col">Meaning</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>Outlier</td>
            <td>Observation that differs substantially from the rest</td>
          </tr>

          <tr>
            <td>Influential Observation</td>
            <td>Observation that meaningfully changes model results</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      Some outliers have little influence, while some influential observations may not appear visually extreme.
    </p>

    <h2>Residuals Help Identify Outliers</h2>

    <p>
      One of the simplest ways to detect outliers is through residual analysis.
    </p>

    <p>
      Large residuals indicate observations that the model predicts poorly.
    </p>

    <p>
      These observations often warrant further investigation.
    </p>

    <div class="concept-box">

      <strong>Key insight:</strong>

      <p>
        Observations with unusually large residuals are often among the first candidates for outlier investigation.
      </p>

    </div>

    <h2>Standardized Residuals</h2>

    <p>
      Because residuals depend on the scale of the outcome variable, analysts often examine standardized residuals.
    </p>

    <p>
      Standardization makes observations easier to compare.
    </p>

    <p>
      Large absolute standardized residuals may indicate potential outliers.
    </p>

    <h2>Why Raw Residuals Can Hide an Outlier</h2>

    <p>
      An observation with unusual predictor values pulls the fitted line toward itself. With constant error variance \(\sigma^2\), its residual has variance \(\sigma^2(1-h_{ii})\), where \(h_{ii}\) is its <a href="/modeling/diagnostics/leverage/">leverage</a>. The higher the leverage, the smaller the raw residual tends to be, even for a genuine outlier.
    </p>

    <p>
      Two rescaled residuals correct for this. They differ in the estimate of the error standard deviation:
    </p>

    <ul class="bullets">

      <li><strong>Internally studentized</strong> (R: <code>rstandard()</code>) uses s from the fit to all observations.</li>

      <li><strong>Externally studentized</strong> (R: <code>rstudent()</code>) uses \(s_{(i)}\) from the fit without observation i, so an outlier cannot inflate its own yardstick.</li>

    </ul>

    \[
r_i=\frac{e_i}{s\sqrt{1-h_{ii}}}
\]

    \[
t_i=\frac{e_i}{s_{(i)}\sqrt{1-h_{ii}}}
\]

    <div class="table-wrap" tabindex="0" role="region" aria-label="Eight observations">
      <table>
        <caption>Eight observations; the last one has an unusual x and breaks the trend</caption>
        <tbody>
          <tr><th scope="row">x</th><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>15</td></tr>
          <tr><th scope="row">y</th><td>2.1</td><td>3.9</td><td>6.2</td><td>7.8</td><td>10.1</td><td>12.0</td><td>13.9</td><td>12.0</td></tr>
        </tbody>
      </table>
    </div>

    <p>
      The first seven points lie almost exactly on y = 2x; the eighth, at x = 15, does not. The line fitted to all eight points is ŷ = 4.726 + 0.702x, and it leaves these residuals:
    </p>

    <div class="table-wrap" tabindex="0" role="region" aria-label="Three residuals for three observations">
      <table>
        <caption>Raw and studentized residuals of three of the eight observations</caption>
        <thead><tr><th scope="col">x</th><th scope="col">Raw residual</th><th scope="col">Leverage</th><th scope="col">Internally studentized</th><th scope="col">Externally studentized</th></tr></thead>
        <tbody>
          <tr><th scope="row">1</th><td>−3.33</td><td>0.268</td><td>−1.25</td><td>−1.33</td></tr>
          <tr><th scope="row">7</th><td>4.26</td><td>0.145</td><td>1.48</td><td>1.70</td></tr>
          <tr><th scope="row">15</th><td>−3.26</td><td>0.817</td><td>−2.45</td><td>−51.10</td></tr>
        </tbody>
      </table>
    </div>

    <p>
      By raw residual, the outlier ranks only third. The externally studentized residual exposes it at once.
    </p>

    <p>
      If the model is correct with independent normal errors, \(t_i\) follows a t distribution with n − p − 1 degrees of freedom, where p is the number of coefficients. That applies to an observation chosen in advance. When you scan all n observations for the largest \(|t_i|\), adjust for multiple testing, for example with a Bonferroni correction.
    </p>

    <h2>Visual Diagnostics</h2>

    <p>
      Graphical tools are often the first step in identifying unusual observations.
    </p>

    <p>
      Common visualizations include:
    </p>

    <ul class="bullets">

      <li>Scatterplots</li>

      <li>Residual plots</li>

      <li>Boxplots</li>

      <li>Histograms</li>

    </ul>

    <p>
      Visual inspection frequently reveals observations that deserve closer examination.
    </p>

    <h2>Outliers Can Be Valuable</h2>

    <p>
      Analysts should not automatically remove outliers.
    </p>

    <p>
      An unusual observation may represent:
    </p>

    <ul class="bullets">

      <li>A valid rare event</li>

      <li>A new scientific discovery</li>

      <li>An important subgroup</li>

      <li>A meaningful exception to the general pattern</li>

    </ul>

    <p>
      Outliers sometimes contain the most interesting information in a dataset.
    </p>

    <div class="concept-box">

      <strong>Important warning:</strong>

      <p>
        Outliers should only be removed when there is a clear and defensible reason, such as a documented measurement or recording error.
      </p>

    </div>

    <h2>When Outliers Cause Problems</h2>

    <p>
      Certain outliers can create substantial difficulties.
    </p>

    <p>
      Potential consequences include:
    </p>

    <ul class="bullets">

      <li>Biased coefficients</li>

      <li>Distorted predictions</li>

      <li>Reduced model accuracy</li>

      <li>Misleading statistical inference</li>

    </ul>

    <p>
      The impact depends on both the size and location of the observation.
    </p>

    <h2>Investigating Unusual Observations</h2>

    <p>
      When a potential outlier is detected, analysts often ask:
    </p>

    <ul class="bullets">

      <li>Is the observation valid?</li>

      <li>Was there a measurement error?</li>

      <li>Does it belong to the target population?</li>

      <li>Does it reveal missing structure in the model?</li>

    </ul>

    <p>
      These questions help determine the appropriate response.
    </p>

    <h2>Outliers and Assumption Violations</h2>

    <p>
      Outliers can contribute to:
    </p>

    <ul class="bullets">

      <li>Non-normal residuals</li>

      <li>Heteroscedasticity</li>

      <li>Poor model fit</li>

      <li>Misleading diagnostics</li>

    </ul>

    <p>
      As a result, outlier analysis is closely connected to assumption checking.
    </p>

    <h2>Influence Requires More Than Large Residuals</h2>

    <p>
      A large residual alone does not guarantee influence.
    </p>

    <p>
      Influence depends on how much an observation changes the fitted model.
    </p>

    <p>
      Some unusual observations have surprisingly little effect on results.
    </p>

    <h2>Diagnostic Measures</h2>

    <p>
      Analysts often use additional statistics to evaluate influence.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">

      <li>Cook's Distance</li>

      <li>DFBETAs</li>

      <li>DFFITS</li>

      <li>Leverage measures</li>

    </ul>

    <p>
      These diagnostics provide deeper insight than residuals alone.
    </p>

    <h2>Outliers and Model Improvement</h2>

    <p>
      Unusual observations sometimes reveal weaknesses in the model.
    </p>

    <p>
      They may suggest:
    </p>

    <ul class="bullets">

      <li>Missing predictors</li>

      <li>Nonlinear relationships</li>

      <li>Population subgroups</li>

      <li>Alternative modeling approaches</li>

    </ul>

    <p>
      Careful investigation often leads to stronger models.
    </p>

    <h2>The Bigger Picture</h2>

    <p>
      Outliers are a normal feature of real-world data.
    </p>

    <p>
      Some are errors, some are rare observations, and some provide valuable information.
    </p>

    <p>
      Effective analysts identify unusual observations, investigate their causes, and evaluate their impact before deciding how to proceed.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        Outliers are unusual observations that may affect model performance and interpretation. Detecting and understanding them is a critical part of regression diagnostics and model evaluation.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      Some observations have an especially large potential to influence regression models because their predictor values are far from the rest of the data.
    </p>

    <p>
      This property is known as leverage.
    </p>

    <p>
      The next lesson examines leverage and explains why observations with unusual predictor values deserve special attention in regression diagnostics.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Outliers are observations that differ substantially from the general data pattern</li>

        <li>Large residuals often help identify potential outliers</li>

        <li>Outliers and influential observations are not identical concepts</li>

        <li>Some outliers are valid and scientifically important</li>

        <li>Automatic removal of outliers is poor statistical practice</li>

        <li>Outliers can affect coefficients, predictions, and inference</li>

        <li>Graphical diagnostics are useful for identifying unusual observations</li>

        <li>Careful investigation helps determine the appropriate response to outliers</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/modeling/diagnostics/heteroscedasticity/">
         ← Previous: Diagnosing Heteroscedasticity
      </a>

      <a class="btn"
         href="/modeling/diagnostics/leverage/">
         Next: Leverage →
      </a>

    </div>

  </div>

</section>