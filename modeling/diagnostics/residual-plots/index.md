---
layout: default
title: Residual Plots
seo_title: "Residual Plots in Regression Diagnostics"
description: Learn how residual plots help diagnose regression models by revealing patterns, assumption violations, and opportunities for model improvement.
permalink: /modeling/diagnostics/residual-plots/
sidebar: false
learning_resource: true
translation_pair: residual-plots
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_modeling_diagnostics_lesson_v0";

  try {
  localStorage.setItem(KEY, JSON.stringify({
    url: "/modeling/diagnostics/residual-plots/",
    label: "Residual Plots",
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
      <span class="badge">Residual Analysis</span>
    </div>

    <h1>Residual Plots</h1>

    {% include lab-noscript.html %}

    <p><a href="/ar/modeling/diagnostics/residual-plots/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: مخططات البواقي</a></p>

    <p class="lead">
      Residuals contain valuable information about how well a regression model fits the data.
    </p>

    <p class="lead">
      Residual plots visualize those residuals and are among the most powerful diagnostic tools available to analysts.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/modeling/diagnostics/residuals/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/modeling/diagnostics/nonlinearity/">
         Next: Nonlinearity →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>What Is a Residual Plot?</h2>

    <p>
      A residual plot is a graph that displays residuals against fitted values or predictor values.
    </p>

    <p>
      Instead of focusing on the regression line itself, the plot focuses on the model's prediction errors.
    </p>

    <p>
      This often reveals problems that are difficult to detect from coefficients alone.
    </p>

    <div class="concept-box">

      <strong>Main idea:</strong>

      <p>
        Residual plots help analysts determine whether regression assumptions appear reasonable and whether the model adequately captures the structure of the data.
      </p>

    </div>

    <h2>Why Residual Plots Matter</h2>

    <p>
      A regression line may appear to fit the data well while still violating important assumptions.
    </p>

    <p>
      Residual plots help identify:
    </p>

    <ul class="bullets">

      <li>Nonlinearity</li>

      <li>Heteroscedasticity</li>

      <li>Outliers</li>

      <li>Model misspecification</li>

    </ul>

    <p>
      They do not reliably show influential observations. A point with unusual predictor values can pull the line toward itself and end up with an ordinary residual. Use <a href="/modeling/diagnostics/leverage/">leverage</a> and <a href="/modeling/diagnostics/cooks-distance/">Cook's Distance</a> for that.
    </p>

    <p>
      For this reason, residual plots are a standard part of regression diagnostics.
    </p>

    <h2>The Most Common Residual Plot</h2>

    <p>
      The most frequently used diagnostic plot displays:
    </p>

    <ul class="bullets">

      <li>Horizontal axis: fitted values (ŷ)</li>

      <li>Vertical axis: residuals (e)</li>

    </ul>

    <p>
      This plot allows analysts to examine how prediction errors behave across the range of model predictions.
    </p>

    <h2>What a Good Residual Plot Looks Like</h2>

    <p>
      When assumptions are reasonably satisfied, residuals should appear:
    </p>

    <ul class="bullets">

      <li>Randomly scattered</li>

      <li>Centered around zero</li>

      <li>Roughly evenly spread</li>

      <li>Without visible patterns</li>

    </ul>

    <p>
      Random scatter suggests that the model has captured the major relationships in the data.
    </p>

    <div class="concept-box">

      <strong>Key insight:</strong>

      <p>
        The best residual plot often looks boring. Random scatter is usually a sign that the model is working appropriately.
      </p>

    </div>

    <h2>Visualizing an Ideal Residual Pattern</h2>

    <p>
      In an ideal residual plot:
    </p>

    <ul class="bullets">

      <li>Points appear above and below zero</li>

      <li>No systematic shape emerges</li>

      <li>Residual spread remains relatively constant</li>

    </ul>

    <p>
      Such a pattern supports key regression assumptions.
    </p>

    <h2>Example of Random Scatter</h2>

    <p>
      The explorer below starts with data for which every regression assumption holds. Its
      residual plot shows the random scatter described above. Switch the scenario to see how a
      curve, a funnel or heavy tails change the picture.
    </p>

    <!-- RESIDUAL PATTERN EXPLORER -->
    <div class="concept-box" id="esa-rp-lab" aria-labelledby="esa-rp-title" style="min-width:0;overflow-wrap:anywhere">
      <h3 id="esa-rp-title">Interactive Explorer: Residual Plot Patterns</h3>
      <p>The explorer simulates n observations with x drawn uniformly at random between 0 and 10 and fits the straight line ŷ = b₀ + b₁x by least squares. In every scenario the underlying line is 2 + 0.5x; the scenarios differ only in what is added to it: standard normal errors (<strong>linear</strong>), the same errors plus a curve 0.15(x − 5)² (<strong>curved</strong>), normal errors whose SD grows from 0.2 to 2.7 as x goes from 0 to 10 (<strong>funnel</strong>), or Student t errors with 3 degrees of freedom, rescaled to SD 1 (<strong>heavy tails</strong>). The plot shows each residual against its fitted value. Black squares joined by a line are the mean residual in each fifth of the fitted values. The same seed always gives the same data.</p>
      <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
        <label style="flex:1 1 180px">Scenario
          <select id="esa-rp-scenario" style="width:100%;max-width:260px">
            <option value="linear" selected>Linear (assumptions hold)</option>
            <option value="curved">Curved (nonlinear relationship)</option>
            <option value="funnel">Funnel (non-constant variance)</option>
            <option value="heavy">Heavy tails (t with 3 df)</option>
          </select></label>
        <label style="flex:1 1 110px">Sample size n
          <input id="esa-rp-n" type="number" min="20" max="500" step="1" value="60" dir="ltr" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 110px">Seed
          <input id="esa-rp-seed" type="number" min="1" max="999999" step="1" value="114" dir="ltr" style="width:100%;max-width:130px"></label>
        <button type="button" class="btn" id="esa-rp-run">Calculate</button>
        <button type="button" class="btn btn-outline" id="esa-rp-new">New seed</button>
        <button type="button" class="btn btn-outline" id="esa-rp-reset">Reset</button>
      </div>
      <p id="esa-rp-status" role="status" aria-live="polite"></p>
      <figure style="margin:0;max-width:420px">
        <svg id="esa-rp-chart" viewBox="0 0 360 220" role="img" aria-label="Residuals versus fitted values" dir="ltr" style="width:100%;height:auto"></svg>
        <figcaption>Blue dots: residuals against fitted values. Dashed line: zero. Black squares joined by a line: mean residual in each fifth of the fitted values.</figcaption>
      </figure>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Fitted line and Breusch–Pagan test">
        <table style="min-width:260px;width:100%">
          <caption>Least-squares fit and Koenker's studentized Breusch–Pagan test</caption>
          <thead><tr><th scope="col">Quantity</th><th scope="col">Value</th></tr></thead>
          <tbody id="esa-rp-stats" dir="ltr"></tbody>
        </table>
      </div>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Residuals in each fifth of the fitted values">
        <table style="min-width:420px;width:100%">
          <caption>Residuals by fifth of the fitted values (equal-count groups)</caption>
          <thead><tr><th scope="col">Group</th><th scope="col">Fitted range</th><th scope="col">Count</th><th scope="col">Mean residual</th><th scope="col">Residual SD</th></tr></thead>
          <tbody id="esa-rp-bins" dir="ltr"></tbody>
        </table>
      </div>
      <p>The <strong>Breusch–Pagan test</strong> (in Koenker's studentized form) regresses the squared residuals on x and compares n × R² of that regression with a chi-square distribution with 1 degree of freedom. A small p-value is evidence that the residual variance changes with x. It is a test for a funnel only: it is not designed to detect curvature or heavy tails.</p>
      <p>With the default seed (114) and n = 60, the linear scenario gives ŷ = 2.006 + 0.535x with a Breusch–Pagan p-value of 0.656, and the residuals form a patternless band around zero. In the curved scenario the group means trace a U: +1.34 and +1.14 in the outer fifths against −0.94 in the middle, while the Breusch–Pagan p-value is 0.902. In the funnel scenario the residual SD grows from 0.44 in the lowest fifth to 3.41 in the highest, and the test gives LM = 15.03, p &lt; 0.001. In the heavy-tailed scenario two residuals lie more than 3 residual SDs from zero (the largest in the linear scenario is 2.76 SDs), but the band has no shape and p = 0.885.</p>
      <p>Over seeds 1 to 1000 with n = 60, the test rejected at the 5% level for 4.4% of the linear datasets, 4.5% of the heavy-tailed datasets and 97.9% of the funnel datasets. It rejected only 3.5% of the curved datasets, even though the outer fifths had a higher mean residual than the middle fifth in all 1000 of them (and in 48.6% to 50.5% of the datasets in the other scenarios). Curvature is visible in the plot and in the group means, not in this test. Heavy tails are best checked with a normal Q–Q plot (see <a href="/modeling/assumptions/normality/">Normality</a>). Every fit, test statistic and p-value was checked against statsmodels and SciPy.</p>
    </div>
    <script src="/js/residual-pattern-lab.js" defer></script>

    <p>
      Random scatter like that of the linear scenario shows no sign of a wrong form or a changing variance.
    </p>

    <h2>Looking for Patterns</h2>

    <p>
      Residual plots become useful when patterns appear.
    </p>

    <p>
      Visible structure often indicates that the model is missing something important.
    </p>

    <p>
      The goal is to identify these signals before drawing conclusions.
    </p>

    <h2>Curved Patterns</h2>

    <p>
      A curved pattern in residuals often suggests nonlinearity.
    </p>

    <p>
      This means the relationship between predictors and the outcome may not be adequately represented by a straight line.
    </p>

    <p>
      The model may be systematically underpredicting in some regions and overpredicting in others.
    </p>

    <h2>Funnel Patterns</h2>

    <p>
      A funnel-shaped residual plot often indicates heteroscedasticity.
    </p>

    <p>
      Residual variability changes across the range of fitted values.
    </p>

    <p>
      This violates the constant variance assumption.
    </p>

    <h2>Clusters</h2>

    <p>
      Residual plots sometimes reveal distinct clusters.
    </p>

    <p>
      Clustering may suggest:
    </p>

    <ul class="bullets">

      <li>Missing predictors</li>

      <li>Subgroups in the data</li>

      <li>Important categorical variables</li>

    </ul>

    <p>
      The model may not be accounting for meaningful differences among observations.
    </p>

    <h2>Outliers in Residual Plots</h2>

    <p>
      Points far from the bulk of residuals may be outliers.
    </p>

    <p>
      These observations often deserve additional investigation.
    </p>

    <p>
      Large residuals can indicate unusual observations or model weaknesses.
    </p>

    <h2>Residuals Around Zero</h2>

    <p>
      The horizontal line at zero plays an important role.
    </p>

    <p>
      Residuals should fluctuate around zero rather than remaining consistently positive or negative.
    </p>

    <p>
      Look at this region by region. When the model has an intercept, least squares forces the residuals to average exactly zero overall, so only a local run above or below zero is a sign of systematic bias.
    </p>

    <h2>Residual Plots and Assumption Checking</h2>

    <p>
      Residual plots help assess several assumptions simultaneously:
    </p>

    <div class="table-wrap">

      <table>
<caption>Patterns in residual plots and what they may mean</caption>

        <thead>
          <tr>
            <th scope="col">Pattern</th>
            <th scope="col">Possible Interpretation</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>Random scatter</td>
            <td>No sign of curvature or changing variance</td>
          </tr>

          <tr>
            <td>Curved pattern</td>
            <td>Nonlinearity</td>
          </tr>

          <tr>
            <td>Funnel shape</td>
            <td>Heteroscedasticity</td>
          </tr>

          <tr>
            <td>Large isolated points</td>
            <td>Outliers</td>
          </tr>

          <tr>
            <td>Clusters</td>
            <td>Missing structure in the model</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      One assumption is missing from the table: independence. Random scatter in this plot does not show that the observations are independent. Judge that from the study design and, for data with a time order, from a plot of the residuals in that order. See <a href="/modeling/assumptions/independence/">Independence</a>.
    </p>

    <h2>Residuals Versus Predictors</h2>

    <p>
      Analysts sometimes plot residuals against individual predictors instead of fitted values.
    </p>

    <p>
      This can reveal whether a particular predictor contributes to assumption violations or unexplained patterns.
    </p>

    <p>
      Different plots may reveal different problems.
    </p>

    <h2>Residual Plots and Model Improvement</h2>

    <p>
      Diagnostics are not merely about identifying problems.
    </p>

    <p>
      Residual plots often suggest ways to improve a model.
    </p>

    <p>
      Potential responses include:
    </p>

    <ul class="bullets">

      <li>Adding predictors</li>

      <li>Including interaction terms</li>

      <li>Applying transformations</li>

      <li>Using alternative models</li>

    </ul>

    <p>
      The plots help guide model refinement.
    </p>

    <h2>Residual Analysis Is an Ongoing Process</h2>

    <p>
      Analysts often fit a model, examine residual plots, revise the model, and then examine residuals again.
    </p>

    <p>
      This cycle shows what a model misses. But every revision guided by the data changes the meaning of the final p-values and intervals, so do not repeat it until the plot looks good. Report the revisions, and confirm important results with new data. See <a href="/modeling/multiple-regression/model-building/">Model Building</a>.
    </p>

    <p>
      Residual plots therefore play a central role throughout model development.
    </p>

    <div class="concept-box">

      <strong>Important perspective:</strong>

      <p>
        Residual plots transform prediction errors into diagnostic information that helps analysts evaluate and improve models.
      </p>

    </div>

    <h2>The Bigger Picture</h2>

    <p>
      Residual plots are among the most valuable tools in regression analysis.
    </p>

    <p>
      They reveal patterns that numerical summaries often hide and provide direct evidence about whether assumptions appear reasonable.
    </p>

    <p>
      Learning to interpret residual plots is a fundamental skill for statistical modeling.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        Residual plots visualize prediction errors and help analysts evaluate model assumptions, detect problems, and improve model quality. Random scatter generally supports model adequacy, while visible patterns often signal violations or missing structure.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      One of the most common patterns observed in residual plots is curvature.
    </p>

    <p>
      Curved residual patterns often indicate that a linear regression model is attempting to fit a relationship that is not truly linear.
    </p>

    <p>
      The next lesson focuses specifically on diagnosing nonlinearity and understanding its consequences for regression analysis.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Residual plots display prediction errors graphically</li>

        <li>Random scatter generally indicates a satisfactory model</li>

        <li>Curved patterns often suggest nonlinearity</li>

        <li>Funnel patterns often indicate heteroscedasticity</li>

        <li>Large isolated residuals may indicate outliers</li>

        <li>Clusters may reveal missing variables or subgroup structure</li>

        <li>Residual plots support assumption checking and model improvement</li>

        <li>Residual analysis is one of the most important parts of regression diagnostics</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/modeling/diagnostics/residuals/">
         ← Previous: Residuals
      </a>

      <a class="btn"
         href="/modeling/diagnostics/nonlinearity/">
         Next: Nonlinearity →
      </a>

    </div>

  </div>

</section>