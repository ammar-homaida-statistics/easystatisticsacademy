---
layout: default
title: Interactions
seo_title: "Interactions in Multiple Regression"
description: Learn how interaction effects allow the relationship between a predictor and an outcome to depend on another predictor.
permalink: /modeling/multiple-regression/interactions/
sidebar: false
math: true
learning_resource: true
translation_pair: mr-interactions
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_modeling_multiple_regression_lesson_v0";

  try {
  localStorage.setItem(KEY, JSON.stringify({
    url: "/modeling/multiple-regression/interactions/",
    label: "Interactions",
    ts: Date.now()
  }));
  } catch (_) {
    // A blocked browser storage API must not interrupt this lesson.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Modeling</span>
      <span class="badge">Block 3</span>
      <span class="badge">Multiple Regression</span>
      <span class="badge">Interactions</span>
    </div>

    <h1>Interactions</h1>
    <p><a href="/ar/modeling/multiple-regression/interactions/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: التفاعلات</a></p>

    <p class="lead">
      A regression model without interaction terms assumes that the effect of a predictor is the same at every value of the other predictors.
    </p>

    <p class="lead">
      Interaction effects allow relationships to vary, making regression models flexible enough to capture more realistic patterns in data.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/modeling/multiple-regression/dummy-variables/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/modeling/multiple-regression/model-building/">
         Next: Model Building →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>Why Interactions Matter</h2>

    <p>
      Many relationships in the real world are not constant.
    </p>

    <p>
      The effect of one variable may depend on the value of another variable.
    </p>

    <p>
      For example, a training program might improve performance more for beginners than for experts.
    </p>

    <div class="concept-box">

      <strong>Main idea:</strong>

      <p>
        An interaction occurs when the effect of one predictor on the outcome depends on the value of another predictor.
      </p>

    </div>

    <h2>Main Effects vs Interaction Effects</h2>

    <p>
      A model without interactions contains only main effects. Each coefficient is then one slope that applies at every value of the other predictors.
    </p>

    <p>
      Once the product X₁X₂ is in the model, the coefficient of X₁ changes its meaning. It becomes the slope of X₁ when X₂ = 0. It is not an average effect.
    </p>

    <p>
      The interaction coefficient describes how that slope changes as X₂ changes.
    </p>

    <div class="table-wrap">

      <table>
<caption>Meaning of the coefficients in a model with an interaction</caption>

        <thead>
          <tr>
            <th scope="col">Coefficient</th>
            <th scope="col">Meaning when X₁X₂ is in the model</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>β₁ (X₁)</td>
            <td>Slope of X₁ when X₂ = 0</td>
          </tr>

          <tr>
            <td>β₂ (X₂)</td>
            <td>Slope of X₂ when X₁ = 0</td>
          </tr>

          <tr>
            <td>β₃ (X₁X₂)</td>
            <td>Change in the slope of X₁ for each one-unit increase in X₂</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>A Study Hours Example</h2>

    <p>
      Suppose exam scores depend on:
    </p>

    <ul class="bullets">

      <li>Study hours</li>

      <li>Attendance rate</li>

    </ul>

    <p>
      A standard model assumes each additional study hour has the same effect regardless of attendance.
    </p>

    <p>
      However, study time might be more effective for students who attend class regularly.
    </p>

    <p>
      In that case, an interaction may exist.
    </p>

    <h2>The Idea Behind an Interaction Term</h2>

    <p>
      To model interactions, regression includes an additional predictor formed by multiplying two variables together.
    </p>

    <p>
      For predictors X₁ and X₂:
    </p>

    <div class="example-box">

      <p>
        Interaction = X₁ × X₂
      </p>
    </div>

    <p>
      This new variable allows the effect of one predictor to change as the other predictor changes.
    </p>

    <h2>The Interaction Model</h2>

    <p>
      A simple interaction model can be written as:
    </p>

    <div class="example-box">

      <p>
        Y = β₀ + β₁X₁ + β₂X₂ + β₃(X₁X₂) + ε
      </p>
    </div>

    <p>
      The coefficient β₃ represents the interaction effect. Collecting the terms that contain X₁ gives its slope at a chosen value of X₂:
    </p>

    \[
\text{slope of } X_1 = \beta_1 + \beta_3 X_2
\]

    <h2>Interpreting the Interaction Coefficient</h2>

    <p>
      The interaction coefficient describes how the effect of one predictor changes as another predictor changes.
    </p>

    <p>
      It is a difference between slopes: when X₂ rises by one unit, the slope of X₁ changes by β₃. The relation is symmetric, so β₃ is also the change in the slope of X₂ for each unit of X₁.
    </p>

    <p>
      Read β₁, β₂ and β₃ together. β₁ alone answers a question about X₂ = 0, which may lie outside the data.
    </p>

    <div class="concept-box">

      <strong>Key insight:</strong>

      <p>
        An interaction coefficient tells us whether the effect of one predictor depends on another predictor.
      </p>

    </div>

    <h2>A Worked Example</h2>

    <p>
      Suppose the fitted model for an exam score uses study hours H and attendance A, in percent:
    </p>

    <div class="example-box">

      <p>
        Predicted score = 40 + 2H + 0.1A + 0.03(H × A)
      </p>
    </div>

    <p>
      The slope of study hours is 2 + 0.03A, so it depends on attendance:
    </p>

    <div class="table-wrap" tabindex="0" role="region" aria-label="Slope of study hours at three attendance rates">
      <table style="display:table;min-width:0;white-space:normal">
        <caption>Expected points per extra study hour</caption>
        <thead><tr><th scope="col">A</th><th scope="col">Calculation</th><th scope="col">Slope</th></tr></thead>
        <tbody>
          <tr><th scope="row">0%</th><td>2 + 0.03 × 0</td><td>2.0</td></tr>
          <tr><th scope="row">50%</th><td>2 + 0.03 × 50</td><td>3.5</td></tr>
          <tr><th scope="row">90%</th><td>2 + 0.03 × 90</td><td>4.7</td></tr>
        </tbody>
      </table>
    </div>

    <p>
      The coefficient 2 describes a student who never attends. If nobody in the data has attendance near 0%, it describes nobody.
    </p>

    <h2>Centering Makes the Coefficients Easier to Read</h2>

    <p>
      Measure attendance from a typical value, for example C = A − 80. The same model becomes:
    </p>

    <div class="example-box">

      <p>
        Predicted score = 48 + 4.4H + 0.1C + 0.03(H × C)
      </p>
    </div>

    <p>
      The coefficient of H is now 4.4, the slope at 80% attendance. The interaction coefficient is still 0.03, and every predicted score is unchanged. Centering changes which question β₁ answers. It does not change the model.
    </p>

    <p>
      For the same reason, the p-value of β₁ depends on where X₂ is centered. The p-value of β₃ does not. A large p-value for β₁ is therefore not a reason to drop X₁ while X₁X₂ stays in the model.
    </p>

    <h2>Uncertainty of a Slope</h2>

    <p>
      The slope at X₂ = x₂ is estimated by b₁ + b₃x₂. Its variance involves both estimates and their covariance:
    </p>

    <div class="example-box">

      <p>
        Var(b₁ + b₃x₂) = Var(b₁) + x₂² Var(b₃) + 2x₂ Cov(b₁, b₃)
      </p>
    </div>

    <p>
      The square root of the estimated variance is the standard error. Report the slope with a confidence interval at a few meaningful values of X₂, not only the p-value of β₃.
    </p>

    <h2>Graphical Interpretation</h2>

    <p>
      Interactions are often easiest to understand visually.
    </p>

    <p>
      Without an interaction:
    </p>

    <ul class="bullets">

      <li>Regression lines remain parallel</li>

    </ul>

    <p>
      With an interaction:
    </p>

    <ul class="bullets">

      <li>Regression lines may diverge</li>

      <li>Regression lines may converge</li>

      <li>Regression lines may cross</li>

    </ul>

    <p>
      Lines fitted to a sample are almost never exactly parallel, even without an interaction. The confidence interval for β₃ shows whether the difference in slopes is larger than sampling variation would explain.
    </p>

    <h2>Interactions with Dummy Variables</h2>

    <p>
      Interactions frequently involve categorical variables represented by dummy variables.
    </p>

    <p>
      Example:
    </p>

    <ul class="bullets">

      <li>Study Hours</li>

      <li>Treatment Group</li>

    </ul>

    <p>
      The interaction asks:
    </p>

    <div class="example-box">

      <p>
        Does the effect of study hours differ between groups?
      </p>
    </div>

    <p>
      This is one of the most common uses of interaction terms.
    </p>

    <h2>A Marketing Example</h2>

    <p>
      Suppose sales depend on:
    </p>

    <ul class="bullets">

      <li>Advertising spending</li>

      <li>Region</li>

    </ul>

    <p>
      The effectiveness of advertising may differ across regions.
    </p>

    <p>
      An interaction term allows the model to capture these differences.
    </p>

    <h2>When Interactions Are Important</h2>

    <p>
      Interactions are useful when theory or experience suggests that effects vary across situations.
    </p>

    <p>
      Common examples include:
    </p>

    <ul class="bullets">

      <li>Treatment effects varying by age</li>

      <li>Advertising effects varying by region</li>

      <li>Income effects varying by education level</li>

      <li>Exercise effects varying by health status</li>

    </ul>

    <p>
      Many scientific questions are fundamentally interaction questions.
    </p>

    <h2>When Interactions Are Unnecessary</h2>

    <p>
      Not every model requires interaction terms.
    </p>

    <p>
      Adding unnecessary interactions can:
    </p>

    <ul class="bullets">

      <li>Increase complexity</li>

      <li>Reduce interpretability</li>

      <li>Increase uncertainty</li>

      <li>Promote overfitting</li>

    </ul>

    <p>
      Interactions should generally be motivated by substantive reasoning or empirical evidence.
    </p>

    <h2>Main Effects Still Matter</h2>

    <p>
      Even when interactions are included, main effects usually remain part of the model.
    </p>

    <p>
      Removing main effects often makes interpretation difficult and can produce misleading results.
    </p>

    <p>
      Most interaction models include both the interaction term and the associated main effects.
    </p>

    <h2>Interactions Increase Model Flexibility</h2>

    <p>
      One reason interactions are valuable is that they allow regression models to move beyond simple additive relationships.
    </p>

    <p>
      An interaction does not mean that the predictors are correlated with each other. Correlated predictors may have no interaction, and uncorrelated predictors may have a strong one.
    </p>

    <p>
      This often produces more realistic models.
    </p>

    <h2>Interactions and Interpretation</h2>

    <p>
      Interaction models are often more difficult to interpret than ordinary regression models.
    </p>

    <p>
      Analysts frequently use:
    </p>

    <ul class="bullets">

      <li>Plots</li>

      <li>Predicted values</li>

      <li>Marginal effects</li>

      <li>Scenario comparisons</li>

    </ul>

    <p>
      to communicate interaction effects clearly.
    </p>

    <h2>The Bigger Picture</h2>

    <p>
      Multiple regression allows analysts to move beyond simple one-variable-at-a-time relationships.
    </p>

    <p>
      Interaction terms provide a framework for studying situations where effects change across groups, contexts, or conditions.
    </p>

    <p>
      This flexibility makes regression a powerful tool for understanding complex systems.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        An interaction effect occurs when the relationship between a predictor and an outcome depends on another predictor. Interaction terms allow regression models to capture these changing relationships and represent more realistic patterns in data.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      Building a regression model involves more than simply adding variables and interactions.
    </p>

    <p>
      Analysts must decide which predictors to include, how to balance complexity and interpretability, and how to evaluate model performance.
    </p>

    <p>
      The next lesson introduces model-building strategies and discusses how analysts construct useful regression models.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Interactions occur when one predictor's effect depends on another predictor</li>

        <li>With X₁X₂ in the model, β₁ is the slope of X₁ when X₂ = 0, not an average effect</li>

        <li>The slope of X₁ at a given X₂ is β₁ + β₃X₂</li>

        <li>Centering changes β₁ but not β₃ or the predictions</li>

        <li>Interaction terms are created by multiplying predictors together</li>

        <li>Interaction coefficients indicate whether effects vary across conditions</li>

        <li>Interactions are often visualized using nonparallel regression lines</li>

        <li>Dummy variables are commonly involved in interaction models</li>

        <li>Interactions increase model flexibility but also increase complexity</li>

        <li>Interaction terms help capture more realistic relationships in data</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/modeling/multiple-regression/dummy-variables/">
         ← Previous: Dummy Variables
      </a>

      <a class="btn"
         href="/modeling/multiple-regression/model-building/">
         Next: Model Building →
      </a>

    </div>

  </div>

</section>