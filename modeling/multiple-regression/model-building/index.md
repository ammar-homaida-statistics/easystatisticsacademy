---
layout: default
title: Model Building
description: Learn how regression models are constructed, how predictors are selected, and how analysts balance simplicity, interpretability, and predictive performance.
permalink: /modeling/multiple-regression/model-building/
sidebar: false
math: true
learning_resource: true
translation_pair: mr-model-building
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_modeling_multiple_regression_lesson_v0";

  try {
  localStorage.setItem(KEY, JSON.stringify({
    url: "/modeling/multiple-regression/model-building/",
    label: "Model Building",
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
      <span class="badge">Model Building</span>
    </div>

    <h1>Model Building</h1>
    <p><a href="/ar/modeling/multiple-regression/model-building/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: بناء النموذج</a></p>
    {% include lab-noscript.html %}

    <p class="lead">
      Building a regression model involves more than fitting an equation to data.
    </p>

    <p class="lead">
      Analysts must decide which predictors to include, how complex the model should be, and whether the model serves its intended purpose effectively.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/modeling/multiple-regression/interactions/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/modeling/assumptions/">
         Continue to Assumptions →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>What Is Model Building?</h2>

    <p>
      Model building is the process of selecting predictors, defining relationships, estimating parameters, and evaluating performance.
    </p>

    <p>
      The goal is not simply to maximize complexity.
    </p>

    <p>
      Instead, the goal is to develop a model that is useful, interpretable, and appropriate for the problem being studied.
    </p>

    <div class="concept-box">

      <strong>Main idea:</strong>

      <p>
        Good model building balances explanatory power, predictive performance, simplicity, and interpretability.
      </p>

    </div>

    <h2>Why Model Building Matters</h2>

    <p>
      Different modeling choices can lead to different conclusions.
    </p>

    <p>
      Decisions about which variables to include, how to represent them, and whether to add interaction terms all affect the final model.
    </p>

    <p>
      Thoughtful model building helps produce more reliable analyses.
    </p>

    <h2>Start With the Research Question</h2>

    <p>
      Effective model building begins with a clear objective.
    </p>

    <p>
      Common goals include:
    </p>

    <ul class="bullets">

      <li>Prediction</li>

      <li>Explanation</li>

      <li>Policy evaluation</li>

      <li>Causal investigation</li>

      <li>Scientific understanding</li>

    </ul>

    <p>
      Different objectives often require different modeling strategies.
    </p>

    <h2>Selecting Predictors</h2>

    <p>
      One of the first decisions involves determining which variables should be included.
    </p>

    <p>
      Candidate predictors often come from:
    </p>

    <ul class="bullets">

      <li>Subject-matter knowledge</li>

      <li>Previous research</li>

      <li>Theoretical reasoning</li>

      <li>Exploratory analysis</li>

    </ul>

    <p>
      Predictor selection should not rely solely on automated procedures.
    </p>

    <div class="concept-box">

      <strong>Important principle:</strong>

      <p>
        Statistical significance alone should not determine which variables belong in a model.
      </p>

    </div>

    <h2>Including Relevant Variables</h2>

    <p>
      What an omitted predictor does depends on its role:
    </p>

    <ul class="bullets">

      <li>Leaving out a confounder biases the slope of the predictor you care about</li>

      <li>Leaving out a predictor of the outcome that is unrelated to the others does not bias their slopes, but it leaves more unexplained variation and usually larger standard errors</li>

      <li>Either omission can make predictions less accurate</li>

    </ul>

    <p>
      Adding a variable can also do harm. If the goal is the total effect of a predictor, do not adjust for a mediator, which lies between the predictor and the outcome, or for a collider, which both of them influence. The <a href="/modeling/multiple-regression/confounding/">Confounding</a> lesson shows the size of the bias.
    </p>

    <h2>Avoiding Irrelevant Variables</h2>

    <p>
      Adding predictors that contribute little useful information can:
    </p>

    <ul class="bullets">

      <li>Increase complexity</li>

      <li>Reduce interpretability</li>

      <li>Increase uncertainty</li>

      <li>Encourage overfitting</li>

    </ul>

    <p>
      More variables do not automatically produce a better model.
    </p>

    <h2>The Simplicity Principle</h2>

    <p>
      Analysts often prefer simpler models when performance is similar.
    </p>

    <p>
      Simpler models are usually:
    </p>

    <ul class="bullets">

      <li>Easier to interpret</li>

      <li>Easier to communicate</li>

      <li>Easier to maintain</li>

      <li>Less prone to overfitting</li>

    </ul>

    <p>
      This idea is sometimes associated with Occam's Razor.
    </p>

    <h2>Balancing Complexity and Performance</h2>

    <p>
      Increasing model complexity often improves fit to the observed data.
    </p>

    <p>
      However, improvements on training data do not always translate to future data.
    </p>

    <p>
      Analysts must balance:
    </p>

    <ul class="bullets">

      <li>Model fit</li>

      <li>Generalization</li>

      <li>Interpretability</li>

    </ul>

    <p>
      This trade-off is central to statistical modeling.
    </p>

    <h2>Considering Interactions</h2>

    <p>
      Interaction terms should be included when theory or evidence suggests that effects vary across conditions.
    </p>

    <p>
      Unnecessary interactions can complicate interpretation without improving usefulness.
    </p>

    <p>
      Interactions should be purposeful rather than automatic.
    </p>

    <h2>Considering Categorical Variables</h2>

    <p>
      Dummy variables allow categorical information to be incorporated into regression models.
    </p>

    <p>
      Choices regarding reference categories and coding schemes affect interpretation.
    </p>

    <p>
      These decisions are part of the model-building process.
    </p>

    <h2>Evaluating Model Fit</h2>

    <p>
      Once a model is estimated, analysts evaluate how well it performs.
    </p>

    <p>
      Common evaluation tools include:
    </p>

    <ul class="bullets">

      <li>Residual analysis</li>

      <li>R-squared</li>

      <li>Prediction accuracy measures</li>

      <li>Validation procedures</li>

    </ul>

    <p>
      No single metric provides a complete assessment.
    </p>

    <h2>Checking Assumptions</h2>

    <p>
      A model may appear successful while violating important assumptions.
    </p>

    <p>
      Analysts therefore examine:
    </p>

    <ul class="bullets">

      <li>Linearity</li>

      <li>Independence</li>

      <li>Variance assumptions</li>

      <li>Residual behavior</li>

    </ul>

    <p>
      Assumption checking is a critical stage of model building.
    </p>

    <h2>Overfitting</h2>

    <p>
      Overfitting occurs when a model becomes excessively tailored to a particular dataset.
    </p>

    <p>
      Such models may:
    </p>

    <ul class="bullets">

      <li>Fit training data extremely well</li>

      <li>Perform poorly on new data</li>

    </ul>

    <p>
      Good model building seeks patterns that generalize beyond the observed sample.
    </p>

    <h2>Model Building Is Iterative</h2>

    <p>
      Regression modeling is rarely a one-step process.
    </p>

    <p>
      Analysts often:
    </p>

    <ul class="bullets">

      <li>Fit an initial model</li>

      <li>Evaluate diagnostics</li>

      <li>Revise predictors</li>

      <li>Reassess performance</li>

    </ul>

    <p>
      This cycle is useful for finding out what a model misses. It should not run until the results look satisfactory, because every choice guided by the data changes what the final p-values and intervals mean.
    </p>

    <h2>The Price of Choosing with the Same Data</h2>

    <p>
      An ordinary p-value or confidence interval assumes that the model was chosen before anyone looked at the data. If the same data also chose the predictor, that promise no longer holds.
    </p>

    <p>
      Suppose none of k independent candidate predictors is related to the outcome. You test each one and report the strongest. The chance that its p-value is below 0.05 is then:
    </p>

    \[
1-0.95^k
\]

    <div class="table-wrap" tabindex="0" role="region" aria-label="Chance that the strongest of k unrelated predictors looks significant">

      <table style="display:table;min-width:0;white-space:normal">
<caption>Chance that the strongest of k unrelated predictors looks significant</caption>

        <thead>
          <tr>
            <th scope="col">Candidates k</th>
            <th scope="col">Strongest has p &lt; 0.05</th>
            <th scope="col">Its 95% interval contains 0</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <th scope="row">1</th>
            <td>5.0%</td>
            <td>95.0%</td>
          </tr>

          <tr>
            <th scope="row">5</th>
            <td>22.6%</td>
            <td>77.4%</td>
          </tr>

          <tr>
            <th scope="row">10</th>
            <td>40.1%</td>
            <td>59.9%</td>
          </tr>

          <tr>
            <th scope="row">20</th>
            <td>64.2%</td>
            <td>35.8%</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      With ten candidates, four studies out of ten would report a "significant" predictor although nothing is there. Its interval is still labelled 95% but contains the true value only 59.9% of the time.
    </p>

    <p>
      Real effects are affected too. A predictor is more likely to be chosen in samples that happen to exaggerate its slope, so the slopes that get reported tend to be too large in size.
    </p>

    <div class="concept-box" id="esa-sel-lab" aria-labelledby="esa-sel-title" style="min-width:0;overflow-wrap:anywhere">
      <h3 id="esa-sel-title">Interactive Explorer: Choose First, Test Later</h3>
      <p>The explorer creates 2,000 samples with k candidate predictors. Only X₁ can have a real effect. In every sample it reports one simple regression slope in three ways: for X₁, fixed in advance; for the candidate with the largest |t|, using the same data; and for the candidate chosen in the first half of the data, tested in the second half.</p>
      <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
        <label style="flex:1 1 130px">Candidates k
          <input id="esa-sel-k" type="number" min="1" max="20" step="1" value="10" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 130px">True slope of X₁
          <input id="esa-sel-beta" type="number" min="0" max="1" step="0.1" value="0" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 130px">Sample size n (even)
          <input id="esa-sel-n" type="number" min="20" max="100" step="2" value="50" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 130px">Seed
          <input id="esa-sel-seed" type="number" min="1" max="999999" step="1" value="121" style="width:100%;max-width:130px"></label>
        <button type="button" class="btn" id="esa-sel-new">New seed</button>
        <button type="button" class="btn btn-outline" id="esa-sel-reset">Reset</button>
      </div>
      <p id="esa-sel-status" role="status" aria-live="polite"></p>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Results of the three ways to choose">
        <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
          <caption>Results over 2,000 samples</caption>
          <thead><tr><th scope="col">Result</th><th scope="col">Fixed</th><th scope="col">Same data</th><th scope="col">Split</th></tr></thead>
          <tbody id="esa-sel-table"></tbody>
        </table>
      </div>
      <figure style="margin:0;max-width:420px">
        <svg id="esa-sel-chart" viewBox="0 0 360 230" role="img" aria-label="First 40 confidence intervals after choosing on the same data" style="width:100%;height:auto"></svg>
        <figcaption>The first 40 intervals after choosing on the same data, shown as distance from the true slope. Thin blue intervals contain it. Thick orange intervals miss it.</figcaption>
      </figure>
      <p><strong>Try this:</strong></p>
      <ul class="bullets">
        <li>Set k to 1. With nothing to choose from, choosing on the same data is as good as fixing the predictor in advance.</li>
        <li>Set the slope to 0.3. The average reported slope after choosing on the same data is larger than for X₁ fixed in advance.</li>
        <li>Look at the split column. Its intervals keep their 95%, but with half the data they find a real effect less often.</li>
      </ul>
      <p>The candidates are independent, the errors are normal and only one predictor is reported. Real searches also try transformations, interactions and exclusions, so their effect can be larger.</p>
    </div>
    <script src="/js/post-selection-lab.js" defer></script>

    <h3>What You Can Do</h3>

    <ul class="bullets">

      <li>Write down the model before looking at the outcome, based on subject knowledge.</li>

      <li>If you need a search, choose with one part of the data and test with another, or use a method built for inference after selection.</li>

      <li>For prediction, repeat the whole selection inside each cross-validation fold. Selecting first and validating afterwards gives results that are too good.</li>

      <li>Report every model you tried and the rule you used, and call the results exploratory.</li>

    </ul>

    <p>
      <small>References: Berk, R., Brown, L., Buja, A., Zhang, K., &amp; Zhao, L. (2013). Valid post-selection inference. <em>The Annals of Statistics</em>, 41(2), 802–837. Heinze, G., Wallisch, C., &amp; Dunkler, D. (2018). Variable selection – A review and recommendations for the practicing statistician. <em>Biometrical Journal</em>, 60(3), 431–449.</small>
    </p>

    <h2>Different Models for Different Goals</h2>

    <p>
      A model optimized for prediction may differ from a model optimized for explanation.
    </p>

    <p>
      Predictive models prioritize future performance.
    </p>

    <p>
      Explanatory models prioritize interpretation and understanding.
    </p>

    <p>
      The intended purpose should guide modeling decisions.
    </p>

    <div class="concept-box">

      <strong>Key insight:</strong>

      <p>
        There is rarely a single "best" model. The best model depends on the goals of the analysis.
      </p>

    </div>

    <h2>Common Mistakes in Model Building</h2>

    <ul class="bullets">

      <li>Including variables without substantive justification</li>

      <li>Ignoring confounding variables</li>

      <li>Overfitting the data</li>

      <li>Relying exclusively on automated selection procedures</li>

      <li>Reporting ordinary p-values after a data-driven search as if the model had been fixed in advance</li>

      <li>Ignoring assumption violations</li>

    </ul>

    <p>
      Careful model construction helps avoid these problems.
    </p>

    <h2>The Bigger Picture</h2>

    <p>
      Multiple regression provides a flexible framework for understanding relationships and making predictions.
    </p>

    <p>
      However, useful results depend on thoughtful model building rather than blindly fitting equations.
    </p>

    <p>
      Good models balance complexity, interpretability, performance, and scientific reasoning.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        Model building is the process of selecting variables, defining relationships, evaluating performance, and checking assumptions. Effective models balance predictive ability, interpretability, simplicity, and relevance to the research question.
      </p>

    </div>

    <h2>Completing the Multiple Regression Block</h2>

    <p>
      You have now completed the Multiple Regression block.
    </p>

    <p>
      This block introduced the structure of multiple regression, adjusted effects, confounding, coefficient interpretation, multicollinearity, dummy variables, interactions, and model-building principles.
    </p>

    <p>
      These concepts form the foundation for understanding more advanced regression methods and applied statistical modeling.
    </p>

    <p>
      Before exploring additional modeling techniques, it is important to understand the assumptions that make regression analysis trustworthy.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Model building balances performance, interpretability, and simplicity</li>

        <li>Predictor selection should be guided by theory and subject knowledge</li>

        <li>Confounders should be included to reduce bias, while mediators and colliders can add bias</li>

        <li>Irrelevant variables can increase complexity and overfitting</li>

        <li>Model evaluation requires multiple diagnostic tools</li>

        <li>Assumption checking is a critical component of model building</li>

        <li>Model development is typically iterative, but p-values and intervals do not account for the search</li>

        <li>If the strongest of k unrelated, independent predictors is reported, it looks significant with probability 1 − 0.95<sup>k</sup></li>

        <li>The best model depends on the goals of the analysis</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/modeling/multiple-regression/interactions/">
         ← Previous: Interactions
      </a>

      <a class="btn"
         href="/modeling/assumptions/">
         Continue to Assumptions →
      </a>

    </div>

  </div>

</section>