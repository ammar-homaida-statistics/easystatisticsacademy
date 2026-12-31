---
layout: default
title: Prediction vs Explanation
description: Learn the difference between predictive and explanatory modeling and why the purpose of a model influences how it is built, evaluated, and interpreted.
permalink: /modeling/foundations/prediction-vs-explanation/
sidebar: false
learning_resource: true
translation_pair: found-prediction-vs-explanation
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {
  "use strict";
  try {
    localStorage.setItem("esa_continue_modeling_foundations_lesson_v0", JSON.stringify({
      url: "/modeling/foundations/prediction-vs-explanation/",
      label: "Prediction vs Explanation",
      ts: Date.now()
    }));
  } catch (_) {
    // Reading remains possible when localStorage is unavailable.
  }
})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Modeling</span>
      <span class="badge">Block 1</span>
      <span class="badge">Foundations</span>
      <span class="badge">Model Goals</span>
    </div>

    <h1>Prediction vs Explanation</h1>
{% include lab-noscript.html %}
    <p><a href="/ar/modeling/foundations/prediction-vs-explanation/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: التنبؤ مقابل التفسير</a></p>

    <p class="lead">
      Not all statistical models are built for the same purpose.
    </p>

    <p class="lead">
      Some models are designed to explain relationships and generate understanding, while others are designed primarily to make accurate predictions.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/modeling/foundations/parameters/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/modeling/simple-linear-regression/">
         Continue to Simple Linear Regression →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>Why This Distinction Matters</h2>

    <p>
      Two models can analyze the same data yet pursue entirely different objectives.
    </p>

    <p>
      One model may focus on understanding why an outcome occurs.
    </p>

    <p>
      Another may focus only on accurately predicting future outcomes.
    </p>

    <div class="concept-box">

      <strong>Main idea:</strong>

      <p>
        Explanation seeks understanding, while prediction seeks accuracy.
      </p>

    </div>

    <h2>What Is Explanatory Modeling?</h2>

    <p>
      Explanatory models aim to understand relationships among variables.
    </p>

    <p>
      Analysts often ask questions such as:
    </p>

    <ul class="bullets">

      <li>Does education affect income?</li>

      <li>Does smoking affect health outcomes?</li>

      <li>Does advertising influence sales?</li>

      <li>Which factors drive customer satisfaction?</li>

    </ul>

    <p>
      The emphasis is on understanding mechanisms and relationships.
    </p>

    <h2>Goals of Explanation</h2>

    <p>
      Explanatory modeling typically focuses on:
    </p>

    <ul class="bullets">

      <li>Understanding relationships</li>

      <li>Estimating effects</li>

      <li>Testing theories</li>

      <li>Supporting scientific interpretation</li>

    </ul>

    <p>
      Interpretability is often extremely important.
    </p>

    <h2>What Is Predictive Modeling?</h2>

    <p>
      Predictive models focus on forecasting outcomes for new observations.
    </p>

    <p>
      Typical questions include:
    </p>

    <ul class="bullets">

      <li>What will tomorrow's sales be?</li>

      <li>Will a customer churn?</li>

      <li>What house price should we expect?</li>

      <li>Will a loan default?</li>

    </ul>

    <p>
      The primary objective is accurate prediction rather than explanation.
    </p>

    <h2>Goals of Prediction</h2>

    <p>
      Predictive modeling generally focuses on:
    </p>

    <ul class="bullets">

      <li>Forecast accuracy</li>

      <li>Generalization to new data</li>

      <li>Reducing prediction error</li>

      <li>Operational decision-making</li>

    </ul>

    <p>
      Understanding the underlying mechanism may be secondary.
    </p>

    <h2>A Simple Example</h2>

    <p>
      Imagine a company wants to understand employee turnover.
    </p>

    <p>
      An explanatory analysis might ask:
    </p>

    <div class="example-box">

      <p>
        Which workplace factors contribute to employee resignations?
      </p>
    </div>

    <p>
      A predictive analysis might ask:
    </p>

    <div class="example-box">

      <p>
        Which employees are most likely to resign next month?
      </p>
    </div>

    <p>
      Both questions involve the same outcome but different objectives.
    </p>

    <h2>Interpretability vs Accuracy</h2>

    <p>
      Explanation often values interpretability.
    </p>

    <p>
      Prediction often values accuracy.
    </p>

    <div class="table-wrap">

      <table>
<caption>Priorities in explanation and in prediction</caption>

        <thead>
          <tr>
            <th scope="col">Priority</th>
            <th scope="col">Explanation</th>
            <th scope="col">Prediction</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>Interpretability</td>
            <td>High</td>
            <td>May be less important</td>
          </tr>

          <tr>
            <td>Prediction Accuracy</td>
            <td>Important but secondary</td>
            <td>Primary objective</td>
          </tr>

          <tr>
            <td>Theory Testing</td>
            <td>Often central</td>
            <td>Often unnecessary</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>Different Models for Different Goals</h2>

    <p>
      The best explanatory model is not always the best predictive model.
    </p>

    <p>
      For example:
    </p>

    <ul class="bullets">

      <li>A simple model may be easy to interpret</li>

      <li>A more complex model may predict more accurately</li>

      <li>The preferred choice depends on the objective</li>

    </ul>

    <h2>A Wrong Model Can Predict Better</h2>

    <p>Suppose the outcome really depends on two predictors, with β₁ = 1 and β₂ = 0.5. The correlation between X₁ and X₂ is 0.8, both have variance 1, and the errors have standard deviation 2. One analyst fits both predictors. Another leaves out X₂, so this second model is wrong.</p>

    <p>Which model predicts new outcomes better? The table shows the expected squared prediction error for new cases with the same predictor values:</p>

    <div class="table-wrap" tabindex="0" role="region" aria-label="Expected squared prediction error of the full and the smaller model at three sample sizes">
      <table style="display:table;min-width:0;white-space:normal">
        <caption>Expected squared prediction error</caption>
        <thead><tr><th scope="col">n</th><th scope="col">Full</th><th scope="col">Smaller</th></tr></thead>
        <tbody>
          <tr><th scope="row">20</th><td>4.60</td><td>4.49</td></tr>
          <tr><th scope="row">50</th><td>4.24</td><td>4.25</td></tr>
          <tr><th scope="row">100</th><td>4.12</td><td>4.17</td></tr>
        </tbody>
      </table>
    </div>

    <p>With 20 cases the wrong model wins. Estimating a third coefficient adds sampling error to every prediction, and here that costs more than leaving out a weak predictor. With 50 or more cases the full model wins.</p>

    <p>The rule is exact for this design. The smaller model predicts better on average when β₂ is smaller in size than its own standard error in the full model:</p>

    \[
    |\beta_2| < \frac{\sigma}{\sqrt{n(1-\rho^2)}}
    \]

    <p>For explanation the smaller model is a poor choice at every sample size. X₁ takes over part of the effect of X₂, so its slope estimates 1 + 0.8 × 0.5 = 1.4 instead of 1. More data does not repair this.</p>

    <div class="concept-box" id="esa-small-lab" aria-labelledby="esa-small-title" style="min-width:0;overflow-wrap:anywhere">
      <h3 id="esa-small-title">Interactive Explorer: Should You Leave Out a Real Predictor?</h3>
      <p>The explorer fits both models to 2,000 simulated samples and tests each one on new outcomes. The true slope of X₁ is always 1.</p>
      <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
        <label style="flex:1 1 130px">True β₂
          <input id="esa-small-beta" type="number" min="0" max="2" step="0.1" value="0.5" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 130px">Correlation of X₁ and X₂
          <input id="esa-small-rho" type="number" min="0" max="0.95" step="0.05" value="0.8" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 130px">Error SD σ
          <input id="esa-small-sigma" type="number" min="0.5" max="5" step="0.5" value="2" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 130px">Cases n
          <input id="esa-small-n" type="number" min="10" max="200" step="1" value="20" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 130px">Seed
          <input id="esa-small-seed" type="number" min="1" max="999999" step="1" value="124" style="width:100%;max-width:130px"></label>
        <button type="button" class="btn" id="esa-small-new">New seed</button>
        <button type="button" class="btn btn-outline" id="esa-small-reset">Reset</button>
      </div>
      <p id="esa-small-status" role="status" aria-live="polite"></p>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Results of the full and the smaller model">
        <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
          <caption>Results over 2,000 samples</caption>
          <thead><tr><th scope="col">Result</th><th scope="col">Full</th><th scope="col">Smaller</th></tr></thead>
          <tbody id="esa-small-table"></tbody>
        </table>
      </div>
      <figure style="margin:0;max-width:420px">
        <svg id="esa-small-chart" viewBox="0 0 360 230" role="img" aria-label="Prediction error of the two models as β₂ changes" style="width:100%;height:auto"></svg>
        <figcaption>Expected squared prediction error. Solid blue line: full model. Dashed orange curve: smaller model. The dots mark your β₂.</figcaption>
      </figure>
      <p><strong>Try this:</strong></p>
      <ul class="bullets">
        <li>Raise n to 100. The full model now predicts better, but the slope of the smaller model is still wrong.</li>
        <li>Set the correlation to 0. The smaller model now has the right slope, yet the full model predicts better.</li>
        <li>Raise σ to 4. Noisier data favour the smaller model.</li>
      </ul>
    </div>
    <script src="/js/smaller-model-lab.js" defer></script>

    <p>The advantage of the smaller model is modest here, about 2% with 20 cases. In practice β₂ and σ are unknown, so compare the models on new data instead of using the rule directly.</p>

    <p><small>Reference: Shmueli, G. (2010). To explain or to predict? <em>Statistical Science</em>, 25(3), 289–310. The appendix discusses the same question for a regression with two predictors.</small></p>

    <h2>Prediction Without Explanation</h2>

    <p>
      A model can make accurate predictions even when the underlying reasons are not fully understood.
    </p>

    <p>
      Many machine learning systems operate in this way.
    </p>

    <p>
      They may identify useful patterns without providing simple explanations.
    </p>

    <h2>Explanation Without Strong Prediction</h2>

    <p>
      Conversely, a model may reveal meaningful relationships while having only modest predictive performance.
    </p>

    <p>
      Scientific research often prioritizes understanding mechanisms rather than maximizing forecast accuracy.
    </p>

    <h2>The Role of Causality</h2>

    <p>
      Explanatory modeling frequently involves causal questions.
    </p>

    <p>
      Researchers may wish to determine whether changes in one variable actually influence another.
    </p>

    <p>Prediction alone does not establish causation.</p>

    <p>Choosing variables by predictive gain can also damage an explanation. A variable affected by the cause may improve prediction and yet hide the effect that the analyst wants to estimate.</p>

    <div class="concept-box">

      <strong>Important distinction:</strong>

      <p>
        A variable can improve prediction without being the cause of the outcome.
      </p>

    </div>

    <h2>Evaluating Explanatory Models</h2>

    <p>
      Explanatory models are often evaluated based on:
    </p>

    <ul class="bullets">

      <li>Interpretability</li>

      <li>Theoretical consistency</li>

      <li>Parameter estimates</li>

      <li>Uncertainty of the estimates, shown by confidence intervals</li>

      <li>Scientific plausibility</li>

    </ul>

    <h2>Evaluating Predictive Models</h2>

    <p>
      Predictive models are often evaluated based on:
    </p>

    <ul class="bullets">

      <li>Prediction error</li>

      <li>Forecast accuracy</li>

      <li>Performance on unseen data</li>

      <li>Generalization ability</li>

    </ul>

    <p>
      The emphasis is on future performance rather than interpretation.
    </p>

    <h2>Can a Model Do Both?</h2>

    <p>
      Some models provide both explanatory insight and predictive value.
    </p>

    <p>
      However, there is often a trade-off.
    </p>

    <p>
      Improving one objective may sometimes reduce the other.
    </p>

    <h2>Why Purpose Comes First</h2>

    <p>
      Before building a model, analysts should ask:
    </p>

    <div class="example-box">

      <p>
        Are we trying to understand the world or predict the world?
      </p>
    </div>

    <p>
      The answer influences:
    </p>

    <ul class="bullets">

      <li>Variable selection</li>

      <li>Model complexity</li>

      <li>Evaluation metrics</li>

      <li>Interpretation strategy</li>

    </ul>

    <h2>Real-World Examples</h2>

    <div class="table-wrap">

      <table>
<caption>Problems and their primary goal</caption>

        <thead>
          <tr>
            <th scope="col">Problem</th>
            <th scope="col">Primary Goal</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>Testing a scientific theory</td>
            <td>Explanation</td>
          </tr>

          <tr>
            <td>Predicting loan defaults</td>
            <td>Prediction</td>
          </tr>

          <tr>
            <td>Studying disease mechanisms</td>
            <td>Explanation</td>
          </tr>

          <tr>
            <td>Forecasting product demand</td>
            <td>Prediction</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>The Bigger Picture</h2>

    <p>
      Statistical modeling serves multiple purposes.
    </p>

    <p>
      Some models help us understand relationships and mechanisms.
    </p>

    <p>
      Others help us forecast outcomes and make decisions.
    </p>

    <p>
      Recognizing the distinction between explanation and prediction helps ensure that models are built and evaluated appropriately.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        Explanatory models aim to understand relationships and mechanisms, while predictive models aim to forecast future outcomes accurately. The purpose of a model should guide how it is designed, interpreted, and evaluated.
      </p>

    </div>

    <h2>Completing the Foundations Block</h2>

    <p>
      You have now completed the Foundations block.
    </p>

    <p>
      This block introduced the core concepts underlying all statistical modeling, including models, variables, signal and noise, parameters, and the distinction between explanation and prediction.
    </p>

    <p>
      These ideas provide the conceptual framework needed for understanding more advanced modeling techniques.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Explanation focuses on understanding relationships and mechanisms</li>

        <li>Prediction focuses on forecasting future outcomes accurately</li>

        <li>The same data can support both explanatory and predictive analyses</li>

        <li>Interpretability is often more important for explanation</li>

        <li>Accuracy is often more important for prediction</li>

        <li>Prediction does not imply causation</li>
        <li>A model that leaves out a real predictor can predict better in small samples, but its other coefficients can be biased</li>

        <li>Different goals require different evaluation criteria</li>

        <li>The purpose of a model should guide its design and interpretation</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/modeling/foundations/parameters/">
         ← Previous: Parameters
      </a>

      <a class="btn"
         href="/modeling/simple-linear-regression/">
         Continue to Simple Linear Regression →
      </a>

    </div>

  </div>

</section>