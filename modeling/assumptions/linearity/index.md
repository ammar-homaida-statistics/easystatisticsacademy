---
layout: default
title: Linearity
seo_title: "The Linearity Assumption in Regression"
description: Learn what the linearity assumption in regression means, why a model linear in its coefficients can still fit curves, and how to check the assumption.
permalink: /modeling/assumptions/linearity/
sidebar: false
learning_resource: true
translation_pair: assumption-linearity
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_modeling_assumptions_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/modeling/assumptions/linearity/",
    label: "Linearity",
    ts: Date.now()
  }));
  } catch (_) {
    // A blocked storage permission must not break lesson navigation.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Modeling</span>
      <span class="badge">Block 4</span>
      <span class="badge">Assumptions</span>
      <span class="badge">Linearity</span>
    </div>

    <h1>Linearity</h1>
    <p><a href="/ar/modeling/assumptions/linearity/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: الخطية</a></p>

    <p class="lead">
      The first major regression assumption concerns the shape of the relationship between predictors and the outcome.
    </p>

    <p class="lead">
      Regression assumes that predictors are related to the outcome through a linear pattern, meaning that equal steps in a predictor go with equal changes in the expected outcome.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/modeling/assumptions/why-assumptions/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/modeling/assumptions/independence/">
         Next: Independence →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>What Is the Linearity Assumption?</h2>

    <p>
      A linear regression model assumes that the expected outcome is a sum of coefficients multiplied by the predictors entered in the model.
    </p>

    <p>
      If a predictor X is entered as it is, this means that the expected outcome changes along a straight line in X while the other predictors stay fixed.
    </p>

    <div class="concept-box">

      <strong>Main idea:</strong>

      <p>
        The linearity assumption states that the mean of the outcome has the form the model gives it. With untransformed predictors, that form is a straight line.
      </p>

    </div>

    <h2>What "Linear" Really Means</h2>

    <p>
      Many students assume linearity means all variables must form a perfect straight line.
    </p>

    <p>
      This is not true.
    </p>

    <p>
      Real data always contain variability and noise.
    </p>

    <p>
      Linearity concerns the average pattern rather than every individual observation.
    </p>

    <h2>A Simple Example</h2>

    <p>
      Suppose study hours predict exam scores.
    </p>

    <p>
      A linear relationship suggests that each additional hour of study produces roughly the same expected increase in score.
    </p>

    <p>
      The relationship may not be perfect, but it follows an approximately straight-line pattern.
    </p>

    <h2>Why Linearity Matters</h2>

    <p>
      Regression coefficients are interpreted as constant effects.
    </p>

    <p>
      For example:
    </p>

    <div class="example-box">

      <p>
        One additional study hour increases expected score by 4 points.
      </p>
    </div>

    <p>
      This interpretation only makes sense if the relationship is approximately linear.
    </p>

    <p>
      If the effect changes dramatically across values of the predictor, the interpretation becomes misleading.
    </p>

    <h2>Linearity and the Regression Equation</h2>

    <p>
      A simple regression model takes the form:
    </p>

    \[
    Y = \beta_0 + \beta_1 X + \varepsilon
    \]

    <p>
      Equivalently, the mean of Y is a straight-line function of X: E(Y | X) = β₀ + β₁X.
    </p>

    <p>
      This equation assumes a constant slope across all values of the predictor. Equal steps in X give equal changes in the mean of Y. The mean of Y is not proportional to X unless β₀ = 0: with E(Y | X) = 50 + 4X, doubling X from 5 to 10 raises the mean from 70 to 90, which is not double.
    </p>

    <p>
      The same basic principle applies in multiple regression.
    </p>

    <h2>Examples of Nonlinear Relationships</h2>

    <p>
      Many real-world relationships are not perfectly linear.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">

      <li>Growth curves</li>

      <li>Diminishing returns</li>

      <li>Learning curves</li>

      <li>Saturation effects</li>

      <li>Threshold effects</li>

    </ul>

    <p>
      In these situations, a straight line may not adequately describe the relationship.
    </p>

    <h2>Diminishing Returns Example</h2>

    <p>
      Consider study time and exam performance.
    </p>

    <p>
      The first few hours of study may greatly improve performance.
    </p>

    <p>
      Additional hours may still help but by progressively smaller amounts.
    </p>

    <p>
      This pattern creates curvature rather than a straight line.
    </p>

    <p>
      A model such as E(Y | X) = 40 + 15 ln(X) describes it. Going from 1 to 2 hours adds 15 ln(2) = 10.4 points, while going from 10 to 11 hours adds only 15 ln(1.1) = 1.4 points.
    </p>

    <h2>What Happens When Linearity Fails?</h2>

    <p>
      When the relationship is strongly nonlinear:
    </p>

    <ul class="bullets">

      <li>Coefficient interpretations become inaccurate</li>

      <li>Predictions may become biased</li>

      <li>Residual patterns may appear systematic</li>

      <li>Model fit may deteriorate</li>

    </ul>

    <p>
      The model is attempting to fit a straight line to a curved relationship.
    </p>

    <div class="concept-box">

      <strong>Important warning:</strong>

      <p>
        A linear model can provide misleading results when the true relationship contains substantial curvature.
      </p>

    </div>

    <h2>Residual Plots and Linearity</h2>

    <p>
      One of the most important diagnostic tools is the residual plot.
    </p>

    <p>
      If linearity is reasonable:
    </p>

    <ul class="bullets">

      <li>Residuals appear randomly scattered around zero</li>

      <li>No obvious pattern is visible</li>

    </ul>

    <p>
      This suggests the model has captured the main relationship adequately.
    </p>

    <h2>Signs of Nonlinearity</h2>

    <p>
      Residual plots may reveal:
    </p>

    <ul class="bullets">

      <li>Curved patterns</li>

      <li>U-shaped patterns</li>

      <li>Inverted U-shapes</li>

      <li>Systematic trends</li>

    </ul>

    <p>
      Such patterns often indicate that the linearity assumption is questionable.
    </p>

    <h2>Scatterplots as a Diagnostic Tool</h2>

    <p>
      Scatterplots are often the first step in assessing linearity.
    </p>

    <p>
      Analysts look for:
    </p>

    <ul class="bullets">

      <li>Approximately straight trends</li>

      <li>Curvature</li>

      <li>Clusters</li>

      <li>Unusual patterns</li>

    </ul>

    <p>
      Visual inspection frequently provides valuable information before formal modeling begins.
    </p>

    <h2>Linearity Does Not Mean Simplicity</h2>

    <p>
      The term "linear" in linear regression refers to the coefficients, not to the raw variables.
    </p>

    <p>
      So there are two different questions, and it helps to keep them apart:
    </p>

    <div class="table-wrap" tabindex="0" role="region" aria-label="Linear in the coefficients and straight in X">

      <table style="display:table;min-width:0;white-space:normal">
<caption>Linear in the coefficients and straight in X</caption>

        <thead>
          <tr>
            <th scope="col">Mean of Y</th>
            <th scope="col">Linear in the coefficients?</th>
            <th scope="col">Straight line in X?</th>
          </tr>
        </thead>

        <tbody>
          <tr><th scope="row">β₀ + β₁X</th><td>Yes</td><td>Yes</td></tr>
          <tr><th scope="row">β₀ + β₁X + β₂X²</th><td>Yes</td><td>No</td></tr>
          <tr><th scope="row">β₀ + β₁ ln(X)</th><td>Yes</td><td>No</td></tr>
          <tr><th scope="row">β₀ exp(β₁X)</th><td>No</td><td>No</td></tr>
        </tbody>

      </table>

    </div>

    <p>
      Ordinary least squares can fit the first three models. The second and third describe curves. The last one needs nonlinear least squares, or a model for the logarithm of Y, which makes a different assumption about the errors.
    </p>

    <h2>Possible Solutions</h2>

    <p>
      When nonlinearity is detected, several approaches may help:
    </p>

    <ul class="bullets">

      <li>Transform variables</li>

      <li>Add polynomial terms</li>

      <li>Add an interaction term, if the slope of one predictor depends on another</li>

      <li>Fit alternative models</li>

    </ul>

    <p>
      The appropriate solution depends on the nature of the relationship.
    </p>

    <h2>How Serious Is Nonlinearity?</h2>

    <p>
      Small deviations from linearity are often acceptable.
    </p>

    <p>
      Regression methods are frequently robust to minor imperfections.
    </p>

    <p>
      Severe curvature is more concerning because it can undermine interpretation and prediction.
    </p>

    <h2>Linearity and Prediction</h2>

    <p>
      Even if prediction is the primary goal, strong nonlinearity can reduce predictive accuracy.
    </p>

    <p>
      Capturing the correct shape of the relationship often improves forecasts substantially.
    </p>

    <p>
      This is one reason model diagnostics remain important in predictive settings.
    </p>

    <h2>Linearity in Multiple Regression</h2>

    <p>
      In multiple regression, the linearity assumption applies to each predictor's contribution after accounting for the other predictors.
    </p>

    <p>
      Analysts therefore evaluate linearity within the broader multivariable context rather than examining predictors in isolation.
    </p>

    <h2>The Bigger Picture</h2>

    <p>
      Linearity is one of the foundational assumptions of regression analysis.
    </p>

    <p>
      It allows coefficients to be interpreted as constant effects and supports the mathematical framework underlying regression models.
    </p>

    <p>
      Evaluating linearity helps ensure that the model captures the essential structure of the data rather than forcing a straight line onto a fundamentally curved relationship.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        The linearity assumption states that the mean of the outcome has the form written in the model. The model must be linear in its coefficients, but transformed predictors let it follow curves. When strong curvature is ignored, coefficient interpretations and predictions may become unreliable.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      Another important regression assumption concerns independence.
    </p>

    <p>
      Regression generally assumes that observations provide separate pieces of information rather than being strongly dependent on one another.
    </p>

    <p>
      The next lesson explores the independence assumption and explains why dependent observations can create problems for statistical inference.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>The linearity assumption concerns the average relationship between predictors and the outcome</li>

        <li>Linear regression is linear in the coefficients, so terms such as X² or ln(X) are allowed</li>

        <li>With an untransformed predictor, equal steps in X give equal changes in the mean of Y</li>

        <li>Strong nonlinear relationships can distort interpretation and prediction</li>

        <li>Residual plots are key tools for assessing linearity</li>

        <li>Curved residual patterns often indicate nonlinearity</li>

        <li>Scatterplots provide useful visual evidence about relationship shape</li>

        <li>Minor deviations from linearity are often acceptable</li>

        <li>Evaluating linearity helps ensure the regression model appropriately represents the data</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/modeling/assumptions/why-assumptions/">
         ← Previous: Why Assumptions Matter
      </a>

      <a class="btn"
         href="/modeling/assumptions/independence/">
         Next: Independence →
      </a>

    </div>

  </div>

</section>