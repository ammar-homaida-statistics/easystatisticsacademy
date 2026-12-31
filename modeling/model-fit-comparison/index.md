---
layout: default
title: Block 6 — Model Fit & Comparison
description: Learn how to evaluate model quality, interpret fit measures, compare competing models, avoid overfitting, and choose models that generalize well.
permalink: /modeling/model-fit-comparison/
sidebar: false
learning_resource: true
translation_pair: model-fit-comparison-hub
---

<!-- SAVE BLOCK PROGRESS -->
<script>
(function () {

  const KEY = "esa_continue_modeling_last_block_v0";

  try { localStorage.setItem(KEY, JSON.stringify({
    url: "/modeling/model-fit-comparison/",
    label: "Block 6 — Model Fit & Comparison",
    ts: Date.now()
  })); } catch (error) { /* Storage may be disabled. */ }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card hero-split">

    <!-- LEFT -->

    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">Modeling</span>
        <span class="badge">Block 6</span>
        <span class="badge">Model Fit</span>
        <span class="badge">Comparison</span>
      </div>

      <h1>Block 6 — Model Fit & Comparison</h1>

      <p><a href="/ar/modeling/model-fit-comparison/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذه الوحدة بالعربية</a></p>

      <p class="lead">
        Building a model is not enough—models must be evaluated.
      </p>

      <p class="lead">
        This block introduces the concepts and tools used to assess model quality,
        compare competing models,
        balance complexity against performance,
        and choose models that generalize well beyond the data used to build them.
      </p>

      <p class="muted-mini">
        9 lessons • Model evaluation • Builds on Diagnostics • Prepares for Extensions
      </p>

      <div class="hero-actions">

        <a class="btn" href="#lessons">
          Open Lessons
        </a>

        <a class="btn btn-outline" href="/modeling/">
          Back to Statistical Modeling
        </a>

      </div>

      <div class="hero-highlight">

        <div class="hero-highlight-icon">
          ⚖️
        </div>

        <div>

          <strong>Why this block matters</strong>

          <p>
            A model that fits existing data perfectly is not necessarily useful.
            Good modeling requires balancing fit,
            complexity,
            interpretability,
            and performance on future data.
          </p>

        </div>

      </div>

    </div>

    <!-- RIGHT -->

    <div class="hero-panel">

      <div class="panel-card">

        <h2 class="panel-title">Block overview</h2>

        <div class="mini">
          <div class="mini-title">Lessons</div>
          <div class="mini-body">9 structured lessons</div>
        </div>

        <div class="mini">
          <div class="mini-title">Level</div>
          <div class="mini-body">Model evaluation and selection</div>
        </div>

        <div class="mini">
          <div class="mini-title">Main skill</div>
          <div class="mini-body">
            Evaluate and compare statistical models
          </div>
        </div>

        <div class="mini">
          <div class="mini-title">Next block</div>
          <div class="mini-body">
            Extensions
          </div>
        </div>

      </div>

    </div>

  </div>

</section>

<!-- CONTINUE READING -->

<section
  class="section"
  id="continue-reading-modeling-fit"
  style="display:none;"
>

  <div class="callout">

    <div class="callout-copy">

      <h2>Continue reading</h2>

      <p
        id="continue-reading-modeling-fit-label"
        class="muted-mini"
      ></p>

      <a
        class="btn"
        id="continue-reading-modeling-fit-btn"
        href="#"
      >
        Continue
      </a>

    </div>

  </div>

</section>

<!-- LESSONS -->

<section class="section" id="lessons">

  <div class="section-head">

    <h2>Lessons</h2>

    <p>
      These lessons move from basic ideas of model fit
      to practical methods for comparing,
      selecting,
      and evaluating statistical models.
    </p>

  </div>

  <div class="grid grid-2">

    <!-- LESSON 1 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/model-fit-comparison/what-is-model-fit/">
          What Is Model Fit?
        </a>
      </h3>

      <p>
        Learn what it means for a model to fit data and why fit alone is not enough.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Model Fit</span>
        <span class="pill">Evaluation</span>
        <span class="pill">Performance</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/model-fit-comparison/what-is-model-fit/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 2 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/model-fit-comparison/r-squared/">
          R² (Coefficient of Determination)
        </a>
      </h3>

      <p>
        Understand explained variation and how R² summarizes model performance.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">R²</span>
        <span class="pill">Variation</span>
        <span class="pill">Fit</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/model-fit-comparison/r-squared/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 3 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/model-fit-comparison/adjusted-r-squared/">
          Adjusted R²
        </a>
      </h3>

      <p>
        Learn how adjusted R² accounts for model complexity and additional predictors.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Adjusted R²</span>
        <span class="pill">Complexity</span>
        <span class="pill">Comparison</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/model-fit-comparison/adjusted-r-squared/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 4 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/model-fit-comparison/overfitting/">
          Overfitting
        </a>
      </h3>

      <p>
        Understand why highly complex models may perform well on existing data but poorly on new data.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Overfitting</span>
        <span class="pill">Complexity</span>
        <span class="pill">Generalization</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/model-fit-comparison/overfitting/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 5 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/model-fit-comparison/underfitting/">
          Underfitting
        </a>
      </h3>

      <p>
        Learn how overly simple models fail to capture meaningful structure in data.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Underfitting</span>
        <span class="pill">Bias</span>
        <span class="pill">Structure</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/model-fit-comparison/underfitting/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 6 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/model-fit-comparison/train-vs-test/">
          Training vs Test Performance
        </a>
      </h3>

      <p>
        Understand why models must be evaluated using data that were not used to fit them.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Training</span>
        <span class="pill">Testing</span>
        <span class="pill">Validation</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/model-fit-comparison/train-vs-test/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 7 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/model-fit-comparison/model-comparison/">
          Comparing Models
        </a>
      </h3>

      <p>
        Learn systematic approaches for comparing competing models.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Comparison</span>
        <span class="pill">Evaluation</span>
        <span class="pill">Selection</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/model-fit-comparison/model-comparison/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 8 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/model-fit-comparison/aic-bic/">
          AIC and BIC
        </a>
      </h3>

      <p>
        Learn how information criteria balance model fit against model complexity.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">AIC</span>
        <span class="pill">BIC</span>
        <span class="pill">Selection</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/model-fit-comparison/aic-bic/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 9 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/model-fit-comparison/model-selection-thinking/">
          Model Selection Thinking
        </a>
      </h3>

      <p>
        Develop practical judgment for selecting useful models beyond simple metrics.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Selection</span>
        <span class="pill">Judgment</span>
        <span class="pill">Practice</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/model-fit-comparison/model-selection-thinking/">
         Open lesson
      </a>

    </div>

  </div>

</section>

<!-- BLOCK MAP -->

<section class="section section-slim">

  <div class="callout">

    <div class="callout-copy">

      <h2>How this block fits into modeling</h2>

      <p>
        Diagnostics identify problems within models.
        Model fit and comparison determine which model should ultimately be used.
        Together, these concepts form the foundation of responsible model selection.
      </p>

      <div class="table-wrap">

        <table>
<caption>Concepts of this block and why they matter later</caption>

          <thead>
            <tr>
              <th scope="col">Concept</th>
              <th scope="col">Why it matters later</th>
            </tr>
          </thead>

          <tbody>

            <tr>
              <td>R²</td>
              <td>Provides a basic measure of explained variation</td>
            </tr>

            <tr>
              <td>Adjusted R²</td>
              <td>Allows fairer comparison across models</td>
            </tr>

            <tr>
              <td>Overfitting</td>
              <td>Protects against poor future performance</td>
            </tr>

            <tr>
              <td>AIC & BIC</td>
              <td>Balance fit and complexity systematically</td>
            </tr>

            <tr>
              <td>Model Selection</td>
              <td>Supports evidence-based modeling decisions</td>
            </tr>

          </tbody>

        </table>

      </div>

    </div>

  </div>

</section>

<!-- GOALS -->

<section class="section section-slim">

  <div class="callout">

    <div class="callout-copy">

      <h2>Goal of this block</h2>

      <ul class="bullets">

        <li>Understand what model fit means</li>

        <li>Interpret R² and adjusted R² correctly</li>

        <li>Recognize overfitting and underfitting</li>

        <li>Understand training versus test performance</li>

        <li>Compare competing models systematically</li>

        <li>Use AIC and BIC appropriately</li>

        <li>Balance fit, complexity, and interpretability</li>

        <li>Develop sound model-selection judgment</li>

      </ul>

    </div>

    <div class="callout-side">

      <div class="mini">

        <div class="mini-title">Next block</div>

        <div class="mini-body">
          Continue to <strong>Extensions</strong>
        </div>

      </div>

      <div class="mini">

        <div class="mini-title">Core idea</div>

        <div class="mini-body">
          The best-fitting model is not always the best model.
        </div>

      </div>

      <div class="mini">

        <div class="mini-title">Big transition</div>

        <div class="mini-body">
          The next block extends modeling beyond standard linear regression.
        </div>

      </div>

    </div>

  </div>

</section>

<section class="section" id="self-check" aria-labelledby="esa-mfit-check-heading">
  <div class="content-narrow esa-self-check" id="esa-mfit-check" data-self-check>
    <h2 id="esa-mfit-check-heading">Check Your Understanding: Model Fit &amp; Comparison</h2>
    <p>Six questions about the lessons of this block. After each answer you get an explanation and a link to the lesson. Answers are not saved or transmitted.</p>
    <fieldset data-answer="c" data-lesson="/modeling/model-fit-comparison/r-squared/" data-title="R-Squared">
      <legend>1. A column of random numbers is added to a regression with an intercept. What happens to R² on the same data?</legend>
      <label><input type="radio" name="esa-mfit-check-1" value="a" data-why="Least squares can always ignore a column, so the fit never gets worse."> <span>It falls, because the column is useless.</span></label>
      <label><input type="radio" name="esa-mfit-check-1" value="b" data-why="By chance the column is almost always a little correlated with the outcome."> <span>It stays exactly the same.</span></label>
      <label><input type="radio" name="esa-mfit-check-1" value="c" data-why="So a higher R² alone is no reason to keep a predictor."> <span>It does not fall, and usually rises a little.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/modeling/model-fit-comparison/adjusted-r-squared/" data-title="Adjusted R-Squared">
      <legend>2. One predictor is added. When does adjusted R² rise?</legend>
      <label><input type="radio" name="esa-mfit-check-2" value="a" data-why="That is far weaker than significance at the 5% level."> <span>When its t statistic is above 1 or below −1</span></label>
      <label><input type="radio" name="esa-mfit-check-2" value="b" data-why="The limit is 1, not about 2."> <span>Only when it is significant at the 5% level</span></label>
      <label><input type="radio" name="esa-mfit-check-2" value="c" data-why="Adjusted R² charges for every parameter and can fall."> <span>Always, like R²</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="b" data-lesson="/modeling/model-fit-comparison/overfitting/" data-title="Overfitting">
      <legend>3. A polynomial of degree 9 is fitted to ten cases with different x-values, and R² = 1. What does this show?</legend>
      <label><input type="radio" name="esa-mfit-check-3" value="a" data-why="It has reproduced the noise of these ten cases as well."> <span>The model predicts new cases perfectly.</span></label>
      <label><input type="radio" name="esa-mfit-check-3" value="b" data-why="The fit would be perfect for any outcome."> <span>Only that ten coefficients can pass through ten points.</span></label>
      <label><input type="radio" name="esa-mfit-check-3" value="c" data-why="Any ten values of y would give the same R²."> <span>The relationship is a polynomial of degree 9.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/modeling/model-fit-comparison/train-vs-test/" data-title="Train vs Test Performance">
      <legend>4. Twenty models are compared on the test set, and the best has an accuracy of 87%. What is the problem with reporting 87%?</legend>
      <label><input type="radio" name="esa-mfit-check-4" value="a" data-why="They were used for choosing, and this also uses them up."> <span>None, because the test data were not used for fitting.</span></label>
      <label><input type="radio" name="esa-mfit-check-4" value="b" data-why="The best of many results is usually too high, not too low."> <span>The accuracy is too low.</span></label>
      <label><input type="radio" name="esa-mfit-check-4" value="c" data-why="Report the result on data that played no part in the choice."> <span>The winner was probably lucky as well, so the value is too good on average.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="b" data-lesson="/modeling/model-fit-comparison/aic-bic/" data-title="AIC and BIC">
      <legend>5. With n = 1,000, AIC and BIC disagree about the size of the model. Which one chooses the smaller model?</legend>
      <label><input type="radio" name="esa-mfit-check-5" value="a" data-why="AIC charges 2 per parameter, less than BIC does here."> <span>AIC</span></label>
      <label><input type="radio" name="esa-mfit-check-5" value="b" data-why="It charges ln(1000) = 6.9 per parameter, AIC only 2."> <span>BIC</span></label>
      <label><input type="radio" name="esa-mfit-check-5" value="c" data-why="For the same data only the two penalties differ."> <span>It depends on R².</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/modeling/model-fit-comparison/underfitting/" data-title="Underfitting">
      <legend>6. A model performs weakly on the training data and equally weakly on the test data. What follows?</legend>
      <label><input type="radio" name="esa-mfit-check-6" value="a" data-why="Try a more flexible model. If it does not help, noise is the likely reason."> <span>It may be too simple, or the outcome may be very noisy.</span></label>
      <label><input type="radio" name="esa-mfit-check-6" value="b" data-why="A correct model of a noisy outcome looks the same."> <span>It is certainly too simple.</span></label>
      <label><input type="radio" name="esa-mfit-check-6" value="c" data-why="Overfitting shows as a good training result and a clearly worse test result."> <span>It is overfitted.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <p class="esa-check-score" role="status" aria-live="polite"></p>
    <button type="button" class="btn btn-outline esa-check-reset">Start again</button>
    <noscript><p class="esa-noscript" role="note">The feedback needs JavaScript. Correct answers: 1: third option; 2: first option; 3: second option; 4: third option; 5: second option; 6: first option.</p></noscript>
  </div>
</section>
<script src="/js/self-check.js" defer></script>

<!-- NAVIGATION -->

<section class="section section-slim">

  <div class="lesson-nav">

    <a class="btn btn-outline" href="/modeling/diagnostics/">
      ← Previous Block: Diagnostics
    </a>

    <a class="btn" href="/modeling/extensions/">
      Next Block: Extensions →
    </a>

  </div>

</section>

<!-- CONTINUE READING SCRIPT: validated Model Fit resume -->
<script>
(function () {
  "use strict";
  const KEY = "esa_continue_modeling_model_fit_lesson_v0";
  const LEGACY = "esa_continue_modeling_fit_lesson_v0";
  const ALLOWED = {"/modeling/model-fit-comparison/what-is-model-fit/":"What Is Model Fit?","/modeling/model-fit-comparison/r-squared/":"R-Squared","/modeling/model-fit-comparison/adjusted-r-squared/":"Adjusted R-Squared","/modeling/model-fit-comparison/underfitting/":"Underfitting","/modeling/model-fit-comparison/overfitting/":"Overfitting","/modeling/model-fit-comparison/train-vs-test/":"Train vs Test Performance","/modeling/model-fit-comparison/model-comparison/":"Model Comparison","/modeling/model-fit-comparison/aic-bic/":"AIC and BIC","/modeling/model-fit-comparison/model-selection-thinking/":"Model Selection Thinking"};
  const wrap = document.getElementById("continue-reading-modeling-fit");
  const label = document.getElementById("continue-reading-modeling-fit-label");
  const button = document.getElementById("continue-reading-modeling-fit-btn");
  if (!wrap || !label || !button) return;
  function parse(raw) {
    if (!raw) return null;
    try {
      const data = JSON.parse(raw);
      if (!data || typeof data !== "object" || Array.isArray(data)) return null;
      if (typeof data.url !== "string" || !Object.prototype.hasOwnProperty.call(ALLOWED, data.url)) return null;
      if (typeof data.label !== "string" || data.label !== ALLOWED[data.url]) return null;
      if (typeof data.ts !== "number" || !Number.isSafeInteger(data.ts) || data.ts <= 0 || data.ts > Date.now()+5*60*1000) return null;
      return data;
    } catch (_) { return null; }
  }
  try {
    const current = parse(localStorage.getItem(KEY));
    const previous = parse(localStorage.getItem(LEGACY));
    const data = current && previous ? (current.ts >= previous.ts ? current : previous) : (current || previous);
    if (!data) return;
    if (data === previous && (!current || previous.ts > current.ts)) {
      try { localStorage.setItem(KEY, JSON.stringify(data)); } catch (_) {}
    }
    label.textContent = "You last visited: " + data.label;
    button.setAttribute("href", data.url);
    wrap.style.display = "block";
  } catch (_) { /* Storage blocked; the lesson list remains usable. */ }
})();
</script>
