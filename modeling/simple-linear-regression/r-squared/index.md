---
layout: default
title: R-Squared
seo_title: R-Squared in Simple Linear Regression
description: Learn what R-squared measures, how it summarizes regression model fit, and how to interpret the proportion of variation explained by a regression model.
permalink: /modeling/simple-linear-regression/r-squared/
sidebar: false
math: true
learning_resource: true
translation_pair: slr-r-squared
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_modeling_simple_linear_regression_lesson_v0";

  try {
localStorage.setItem(KEY, JSON.stringify({
    url: "/modeling/simple-linear-regression/r-squared/",
    label: "R-Squared",
    ts: Date.now()
  }));
} catch (_) { /* Storage is optional. */ }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Modeling</span>
      <span class="badge">Block 2</span>
      <span class="badge">Simple Linear Regression</span>
      <span class="badge">Model Fit</span>
    </div>

    <h1>R-Squared</h1>
{% include lab-noscript.html %}
    <p><a href="/ar/modeling/simple-linear-regression/r-squared/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: معامل التحديد</a></p>

    <p class="lead">
      After fitting a regression model, an important question remains:
    </p>

    <p class="lead">
      How much of the variation in the outcome variable does the model actually explain?
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/modeling/simple-linear-regression/least-squares/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/modeling/simple-linear-regression/correlation-vs-regression/">
         Next: Correlation vs Regression →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>Why We Need a Measure of Fit</h2>

    <p>
      A regression line always exists once we fit a model.
    </p>

    <p>
      However, some regression lines explain a great deal of variation, while others explain very little.
    </p>

    <p>
      We need a way to quantify how useful the fitted line is.
    </p>

    <div class="concept-box">

      <strong>Main idea:</strong>

      <p>
        R-squared measures the proportion of variation in the outcome variable that is explained by the regression model.
      </p>

    </div>

    <h2>What Is R-Squared?</h2>

    <p>
      R-squared (R²) is one of the most commonly reported statistics in regression analysis.
    </p>

    <p>It compares the residual sum of squares (RSS) with the total sum of squares of the outcome around its mean (TSS):</p>

    \[
    R^2=1-\frac{\mathrm{RSS}}{\mathrm{TSS}}
    \]

    <p>
      R-squared is often called:
    </p>

    <ul class="bullets">

      <li>Coefficient of determination</li>

      <li>Proportion of explained variance</li>

      <li>Measure of model fit</li>

    </ul>

    <h2>The Core Interpretation</h2>

    <p>
      R-squared answers the question:
    </p>

    <div class="example-box">

      <p>
        What percentage of the variability in the outcome is explained by the predictor?
      </p>
    </div>

    <p>
      Larger values indicate that the regression model explains more of the observed variation.
    </p>

    <h2>The Range of R-Squared</h2>

    <p>
      In ordinary simple linear regression:
    </p>

    <div class="example-box">

      <p>
        0 ≤ R² ≤ 1
      </p>
    </div>

    <p>
      R-squared is often expressed as a proportion or percentage.
    </p>

    <div class="table-wrap">

      <table>
<caption>Meaning of values of R-squared</caption>

        <thead>
          <tr>
            <th scope="col">R² Value</th>
            <th scope="col">Interpretation</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>0</td>
            <td>Explains none of the variation</td>
          </tr>

          <tr>
            <td>0.25</td>
            <td>Explains 25% of the variation</td>
          </tr>

          <tr>
            <td>0.70</td>
            <td>Explains 70% of the variation</td>
          </tr>

          <tr>
            <td>1</td>
            <td>Explains all variation perfectly</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>An Example</h2>

    <p>
      Suppose a regression model predicts exam scores from study hours.
    </p>

    <p>
      The analysis produces:
    </p>

    <div class="example-box">

      <p>
        R² = 0.64
      </p>
    </div>

    <p>
      Interpretation:
    </p>

    <p>
      Approximately 64% of the variation in exam scores is explained by study hours.
    </p>

    <p>
      The remaining 36% is unexplained by the model.
    </p>

    <h2>Explained vs Unexplained Variation</h2>

    <p>R-squared splits the variation of the outcome in this dataset into two parts.</p>

    <p>It is a share, not an amount. The same error size can go with a high or a low R-squared, as shown below.</p>

    <div class="table-wrap">

      <table>
<caption>Explained and unexplained variation</caption>

        <thead>
          <tr>
            <th scope="col">Component</th>
            <th scope="col">Meaning</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>Explained Variation</td>
            <td>Captured by the regression model</td>
          </tr>

          <tr>
            <td>Unexplained Variation</td>
            <td>Left in the residuals</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      Higher R-squared values indicate that more variation is being explained.
    </p>

    <h2>Perfect Fit</h2>

    <p>
      If:
    </p>

    <div class="example-box">

      <p>
        R² = 1
      </p>
    </div>

    <p>
      every observation lies exactly on the regression line.
    </p>

    <p>
      In this case:
    </p>

    <ul class="bullets">

      <li>Residuals are zero</li>

      <li>The fitted values equal the observed values</li>

      <li>All variation in these data is explained</li>

    </ul>

    <p>
      This says nothing certain about new cases. Any two points with different x and y values give R² = 1, because a line always passes through both. If x and y are unrelated and normally distributed, R² is still 1/(n − 1) on average: 0.50 with 3 points, 0.25 with 5 and 0.11 with 10.
    </p>

    <h2>No Explanatory Power</h2>

    <p>
      If:
    </p>

    <div class="example-box">

      <p>
        R² = 0
      </p>
    </div>

    <p>
      the regression model explains none of the variation in the outcome.
    </p>

    <p>
      The predictor contributes no linear explanatory power.
    </p>

    <h2>R-Squared Is About Variation</h2>

    <p>
      A common misconception is that R-squared measures prediction accuracy directly.
    </p>

    <p>
      It does not.
    </p>

    <p>
      Instead, R-squared measures how much variation is explained.
    </p>

    <p>
      A model may have a high R-squared and still produce practically important prediction errors.
    </p>

    <div class="concept-box">

      <strong>Important distinction:</strong>

      <p>
        R-squared measures explained variation, not whether predictions are perfect.
      </p>

    </div>

    <h2>High R-Squared Is Not Always Better</h2>

    <p>
      A higher R-squared often indicates stronger explanatory power.
    </p>

    <p>
      However, extremely high values can sometimes indicate:
    </p>

    <ul class="bullets">

      <li>Overfitting</li>

      <li>Data leakage</li>

      <li>Artificial relationships</li>

    </ul>

    <p>
      R-squared should always be interpreted alongside other diagnostics.
    </p>

    <h2>Low R-Squared Does Not Always Mean Failure</h2>

    <p>
      Some fields naturally contain substantial randomness.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">

      <li>Human behavior</li>

      <li>Financial markets</li>

      <li>Social outcomes</li>

    </ul>

    <p>
      In these areas, even modest R-squared values can be scientifically useful.
    </p>

    <h2>R-Squared and Correlation</h2>

    <p>
      In simple linear regression, there is a special relationship:
    </p>

    <div class="example-box">

      <p>
        R² = r²
      </p>
    </div>

    <p>
      where r is the correlation coefficient between the predictor and outcome.
    </p>

    <p>
      This connection links regression and correlation closely together.
    </p>

    <h2>What R-Squared Does Not Tell Us</h2>

    <p>
      R-squared alone cannot determine:
    </p>

    <ul class="bullets">

      <li>Whether the relationship is causal</li>

      <li>Whether assumptions are satisfied</li>

      <li>Whether predictions generalize well</li>

      <li>Whether the model is appropriate</li>

    </ul>

    <p>
      Additional analyses are always necessary.
    </p>

    <h2>R-Squared and Residuals</h2>

    <p>If the total variation of the outcome stays the same, smaller residuals mean that:</p>

    <ul class="bullets">

      <li>Explained variation increases</li>

      <li>R-squared increases</li>

    </ul>

    <p>and larger residuals mean that:</p>

    <ul class="bullets">

      <li>Unexplained variation increases</li>

      <li>R-squared decreases</li>

    </ul>

    <p>When datasets differ in total variation, this link breaks. Equal residuals can then give different values of R-squared.</p>

    <h2>A Visual Intuition</h2>

    <p>
      Imagine a scatterplot:
    </p>

    <ul class="bullets">

      <li>Points close to the line compared with the overall spread of y → High R²</li>

      <li>Points scattered almost as widely as y itself → Low R²</li>

    </ul>

    <p>R-squared compares the scatter around the line with the spread of the outcome as a whole. Tight scatter alone is not enough: points close to a nearly flat line can still give a low R-squared.</p>

    <h2>R-Squared Depends on the Spread of X</h2>

    <p>Suppose the true line has slope β₁ and errors with variance σ². In a population where X has variance σ<sub>x</sub>², the proportion of explained variance is:</p>

    \[
    \frac{\beta_1^2\sigma_x^2}{\beta_1^2\sigma_x^2+\sigma^2}
    \]

    <p>The slope and the errors are only part of this formula. The spread of X matters just as much. Take exam scores that follow 30 + 4 × hours, with an error standard deviation of 8, and study three groups of students whose hours are spread evenly over different ranges:</p>

    <div class="table-wrap" tabindex="0" role="region" aria-label="R-squared for three ranges of study hours">
      <table style="display:table;min-width:0;white-space:normal">
        <caption>R-squared for three ranges of study hours</caption>
        <thead><tr><th scope="col">Study hours</th><th scope="col">Slope</th><th scope="col">Error SD</th><th scope="col">R²</th></tr></thead>
        <tbody>
          <tr><th scope="row">5 to 8</th><td>4</td><td>8</td><td>15.8%</td></tr>
          <tr><th scope="row">3 to 10</th><td>4</td><td>8</td><td>50.5%</td></tr>
          <tr><th scope="row">1 to 12</th><td>4</td><td>8</td><td>71.6%</td></tr>
        </tbody>
      </table>
    </div>

    <p>An extra hour is worth 4 points in every group, and predictions within each range miss by about 8 points. Only the variety of study hours differs. So a lower R-squared in one study than in another does not show that the relationship is weaker there.</p>

    <div class="concept-box" id="esa-rng-lab" aria-labelledby="esa-rng-title" style="min-width:0;overflow-wrap:anywhere">
      <h3 id="esa-rng-title">Interactive Explorer: Same Line, Different R²</h3>
      <p>The explorer draws n students with hours spread evenly at random around 6.5. One column uses the full range from 1 to 12, the other the range you choose. Both use the same random errors. The averages come from 2,000 simulated samples.</p>
      <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
        <label style="flex:1 1 130px">True slope β₁
          <input id="esa-rng-beta" type="number" min="-10" max="10" step="0.5" value="4" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 130px">Error SD σ
          <input id="esa-rng-sigma" type="number" min="0.5" max="20" step="0.5" value="8" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 130px">Sample size n
          <input id="esa-rng-n" type="number" min="10" max="200" step="1" value="60" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 130px">Seed
          <input id="esa-rng-seed" type="number" min="1" max="999999" step="1" value="122" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 100%">Range of study hours: <output id="esa-rng-wvalue" for="esa-rng-width">5.00 to 8.00</output>
          <input id="esa-rng-width" type="range" min="1" max="11" step="0.5" value="3" style="display:block;width:100%;max-width:420px;margin:0;box-sizing:border-box"></label>
        <button type="button" class="btn" id="esa-rng-new">New seed</button>
        <button type="button" class="btn btn-outline" id="esa-rng-reset">Reset</button>
      </div>
      <p id="esa-rng-status" role="status" aria-live="polite"></p>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Results for the full range and for your range">
        <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
          <caption>Same slope and errors, two ranges of X</caption>
          <thead><tr><th scope="col">Quantity</th><th scope="col">1 to 12</th><th scope="col">Your range</th></tr></thead>
          <tbody id="esa-rng-table"></tbody>
        </table>
      </div>
      <figure style="margin:0;max-width:420px">
        <svg id="esa-rng-chart" viewBox="0 0 360 240" role="img" aria-label="The sample inside your range with its fitted line" style="width:100%;height:auto"></svg>
        <figcaption>Dots: your sample. Shaded band: your range. Orange line: fitted line.</figcaption>
      </figure>
      <p><strong>Try this:</strong></p>
      <ul class="bullets">
        <li>Move the slider. R² changes a lot, while the average slope and the average residual standard error s stay almost the same.</li>
        <li>Set the slope to 0.5 and σ to 1 over the full range. The errors are small, yet the true R² is only 71.6%, the same as in the example, because only the ratio of slope to σ matters.</li>
        <li>Choose a narrow range and press New seed several times. The slope of a single sample now jumps around, because a narrow range tells us little about it.</li>
      </ul>
    </div>
    <script src="/js/r-squared-range-lab.js" defer></script>

    <p>Report the residual standard error s together with R-squared. It is in the units of the outcome and says how far predictions typically miss.</p>

    <h2>Why Analysts Report R-Squared</h2>

    <p>
      R-squared provides a simple summary of:
    </p>

    <ul class="bullets">

      <li>Model fit</li>

      <li>Explanatory power</li>

      <li>Amount of captured variation</li>

    </ul>

    <p>
      Because it is easy to interpret, it is one of the most commonly reported regression statistics.
    </p>

    <h2>The Bigger Picture</h2>

    <p>
      Regression attempts to explain variation in outcomes using predictors.
    </p>

    <p>
      R-squared measures how successful that effort has been by quantifying the proportion of variation captured by the model.
    </p>

    <p>
      While it is an important summary statistic, it should always be interpreted alongside residual analysis, assumptions, and substantive context.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        R-squared measures the proportion of variation in an outcome variable explained by a regression model. Larger values indicate stronger explanatory power, but R-squared alone does not determine whether a model is good, causal, or appropriate.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      Regression and correlation are closely related concepts, but they answer different questions.
    </p>

    <p>
      Correlation measures the strength of association, while regression models the relationship and enables prediction.
    </p>

    <p>
      The next lesson explores the similarities and differences between correlation and regression.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>R-squared measures the proportion of variation explained by a regression model</li>

        <li>R² ranges from 0 to 1 in ordinary simple linear regression</li>

        <li>Higher R² values indicate more explained variation</li>

        <li>R² = 0 means no explained variation</li>

        <li>R² = 1 means that the line passes through every point of these data, not that new cases will be predicted perfectly</li>

        <li>R-squared measures explained variation, not perfect prediction</li>

        <li>Low R² values may still be useful in noisy domains</li>

        <li>R² also depends on the spread of X, so it should not be compared across studies with different ranges</li>

        <li>The residual standard error shows the size of prediction errors in the units of the outcome</li>

        <li>In simple linear regression, R² equals the square of the correlation coefficient</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/modeling/simple-linear-regression/least-squares/">
         ← Previous: Least Squares
      </a>

      <a class="btn"
         href="/modeling/simple-linear-regression/correlation-vs-regression/">
         Next: Correlation vs Regression →
      </a>

    </div>

  </div>

</section>