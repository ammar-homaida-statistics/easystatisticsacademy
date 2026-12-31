---
layout: default
title: Block 5 — Diagnostics
description: Learn how to evaluate regression models using residuals, diagnostic plots, leverage, influence measures, and practical model-checking workflows.
permalink: /modeling/diagnostics/
sidebar: false
learning_resource: true
translation_pair: diagnostics-hub
---

<!-- SAVE BLOCK PROGRESS -->
<script>
(function () {

  const KEY = "esa_continue_modeling_last_block_v0";

  try {
  localStorage.setItem(KEY, JSON.stringify({
    url: "/modeling/diagnostics/",
    label: "Block 5 — Diagnostics",
    ts: Date.now()
  }));
  } catch (_) {
    // Lesson navigation works when browser storage is unavailable.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card hero-split">

    <!-- LEFT -->

    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">Modeling</span>
        <span class="badge">Block 5</span>
        <span class="badge">Diagnostics</span>
        <span class="badge">Model Checking</span>
      </div>

      <h1>Block 5 — Diagnostics</h1>
      <p><a href="/ar/modeling/diagnostics/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية من هذه الوحدة: تشخيص نماذج الانحدار</a></p>

      <p class="lead">
        Building a model is only the beginning.
      </p>

      <p class="lead">
        Diagnostics help determine whether a model is trustworthy by revealing
        assumption violations, unusual observations, influential cases,
        and other issues that may affect interpretation and prediction.
      </p>

      <p class="muted-mini">
        9 lessons • Model evaluation • Builds on Model Assumptions • Prepares for Model Fit & Comparison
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
          🔍
        </div>

        <div>

          <strong>Why this block matters</strong>

          <p>
            Assumptions cannot be evaluated by theory alone.
            Diagnostics provide the practical tools used by statisticians
            and data scientists to assess model quality,
            identify problems,
            and improve models responsibly.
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
          <div class="mini-body">Applied model evaluation</div>
        </div>

        <div class="mini">
          <div class="mini-title">Main skill</div>
          <div class="mini-body">
            Diagnose and evaluate regression models
          </div>
        </div>

        <div class="mini">
          <div class="mini-title">Next block</div>
          <div class="mini-body">
            Model Fit & Comparison
          </div>
        </div>

      </div>

    </div>

  </div>

</section>

<!-- CONTINUE READING -->

<section
  class="section"
  id="continue-reading-modeling-diagnostics"
  style="display:none;"
>

  <div class="callout">

    <div class="callout-copy">

      <h2>Continue reading</h2>

      <p
        id="continue-reading-modeling-diagnostics-label"
        class="muted-mini"
      ></p>

      <a
        class="btn"
        id="continue-reading-modeling-diagnostics-btn"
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
      These lessons develop the diagnostic tools used to evaluate models,
      detect problems,
      and determine whether model assumptions are reasonable.
    </p>

  </div>

  <div class="grid grid-2">

    <!-- LESSON 1 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/diagnostics/residuals/">
          Residuals: The Core Idea
        </a>
      </h3>

      <p>
        Learn what residuals represent and why they are central to regression diagnostics.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Residuals</span>
        <span class="pill">Errors</span>
        <span class="pill">Diagnostics</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/diagnostics/residuals/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 2 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/diagnostics/residual-plots/">
          Residual Plots
        </a>
      </h3>

      <p>
        Use residual plots to identify patterns, assumption violations, and model weaknesses.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Plots</span>
        <span class="pill">Residuals</span>
        <span class="pill">Visualization</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/diagnostics/residual-plots/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 3 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/diagnostics/nonlinearity/">
          Detecting Nonlinearity
        </a>
      </h3>

      <p>
        Learn how residual patterns reveal incorrect functional forms and missing structure.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Nonlinearity</span>
        <span class="pill">Patterns</span>
        <span class="pill">Model Form</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/diagnostics/nonlinearity/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 4 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/diagnostics/heteroscedasticity/">
          Detecting Heteroscedasticity
        </a>
      </h3>

      <p>
        Identify changing variance patterns and understand their implications for inference.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Variance</span>
        <span class="pill">Residuals</span>
        <span class="pill">Assumptions</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/diagnostics/heteroscedasticity/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 5 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/diagnostics/outliers/">
          Outliers
        </a>
      </h3>

      <p>
        Learn how unusual observations are identified and how they affect models.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Outliers</span>
        <span class="pill">Unusual Data</span>
        <span class="pill">Influence</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/diagnostics/outliers/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 6 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/diagnostics/leverage/">
          Leverage
        </a>
      </h3>

      <p>
        Understand why observations with extreme predictor values deserve special attention.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Leverage</span>
        <span class="pill">Predictors</span>
        <span class="pill">Influence</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/diagnostics/leverage/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 7 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/diagnostics/influence/">
          Influence
        </a>
      </h3>

      <p>
        Learn how individual observations can strongly affect model estimates and conclusions.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Influence</span>
        <span class="pill">Sensitivity</span>
        <span class="pill">Estimation</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/diagnostics/influence/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 8 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/diagnostics/cooks-distance/">
          Cook's Distance
        </a>
      </h3>

      <p>
        Use Cook's Distance to assess the overall influence of observations on model estimates.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Cook's Distance</span>
        <span class="pill">Influence</span>
        <span class="pill">Diagnostics</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/diagnostics/cooks-distance/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 9 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/diagnostics/diagnostic-workflow/">
          Diagnostic Workflow
        </a>
      </h3>

      <p>
        Develop a practical step-by-step process for evaluating regression models.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Workflow</span>
        <span class="pill">Practice</span>
        <span class="pill">Model Checking</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/diagnostics/diagnostic-workflow/">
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
        Model assumptions establish what should be true.
        Diagnostics provide the tools used to check whether those assumptions
        are supported by the observed data.
      </p>

      <div class="table-wrap">

        <table style="display:table;min-width:0;white-space:normal">
<caption>Concepts of this block and why they matter later</caption>

          <thead>
            <tr>
              <th scope="col">Concept</th>
              <th scope="col">Why it matters later</th>
            </tr>
          </thead>

          <tbody>

            <tr>
              <td>Residual Analysis</td>
              <td>Forms the foundation of model checking</td>
            </tr>

            <tr>
              <td>Diagnostic Plots</td>
              <td>Reveal hidden model problems visually</td>
            </tr>

            <tr>
              <td>Outliers</td>
              <td>Identify unusual observations requiring investigation</td>
            </tr>

            <tr>
              <td>Influence Measures</td>
              <td>Assess the stability of model conclusions</td>
            </tr>

            <tr>
              <td>Diagnostic Workflow</td>
              <td>Supports consistent and reproducible model evaluation</td>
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

        <li>Use residuals to evaluate model quality</li>

        <li>Interpret diagnostic plots correctly</li>

        <li>Identify nonlinearity and heteroscedasticity</li>

        <li>Recognize outliers and influential observations</li>

        <li>Understand leverage and Cook's Distance</li>

        <li>Assess the reliability of model conclusions</li>

        <li>Apply a structured diagnostic workflow</li>

        <li>Prepare for formal model comparison and evaluation</li>

      </ul>

    </div>

    <div class="callout-side">

      <div class="mini">

        <div class="mini-title">Next block</div>

        <div class="mini-body">
          Continue to <strong>Model Fit & Comparison</strong>
        </div>

      </div>

      <div class="mini">

        <div class="mini-title">Core idea</div>

        <div class="mini-body">
          A model should always be checked before it is trusted.
        </div>

      </div>

      <div class="mini">

        <div class="mini-title">Big transition</div>

        <div class="mini-body">
          The next block examines how competing models are evaluated and compared.
        </div>

      </div>

    </div>

  </div>

</section>

<section class="section" id="self-check" aria-labelledby="esa-diag-check-heading">
  <div class="content-narrow esa-self-check" id="esa-diag-check" data-self-check>
    <h2 id="esa-diag-check-heading">Check Your Understanding: Diagnostics</h2>
    <p>Six questions about the lessons of this block. After each answer you get an explanation and a link to the lesson. Answers are not saved or transmitted.</p>
    <fieldset data-answer="b" data-lesson="/modeling/diagnostics/residuals/" data-title="Residuals">
      <legend>1. The residuals of a model are large, and R² is 10%. Does this show that the model is wrong?</legend>
      <label><input type="radio" name="esa-diag-check-1" value="a" data-why="The size of the residuals depends on the noise in the outcome."> <span>Yes, a good model has small residuals.</span></label>
      <label><input type="radio" name="esa-diag-check-1" value="b" data-why="Look for patterns in the residuals, not only at their size."> <span>No, a correct model can leave much unexplained variation.</span></label>
      <label><input type="radio" name="esa-diag-check-1" value="c" data-why="There is no general minimum for R²."> <span>Yes, R² must be at least 50%.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/modeling/diagnostics/nonlinearity/" data-title="Diagnosing Nonlinearity">
      <legend>2. The residuals against the fitted values follow a U-shape. What is the first suspicion?</legend>
      <label><input type="radio" name="esa-diag-check-2" value="a" data-why="A curved term or a transformation is worth trying."> <span>The form of the mean is wrong, for example a missing curve.</span></label>
      <label><input type="radio" name="esa-diag-check-2" value="b" data-why="A Q–Q plot is the tool for this question."> <span>The errors are not normal.</span></label>
      <label><input type="radio" name="esa-diag-check-2" value="c" data-why="Collinearity does not produce a pattern in this plot."> <span>The predictors are collinear.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/modeling/diagnostics/heteroscedasticity/" data-title="Diagnosing Heteroscedasticity">
      <legend>3. The residuals form a funnel, but the mean is described correctly. What do robust standard errors change?</legend>
      <label><input type="radio" name="esa-diag-check-3" value="a" data-why="Only the standard errors change. Weighted least squares would change the coefficients."> <span>The coefficients</span></label>
      <label><input type="radio" name="esa-diag-check-3" value="b" data-why="The fitted model and its residuals stay the same."> <span>The residuals, which become even</span></label>
      <label><input type="radio" name="esa-diag-check-3" value="c" data-why="The coefficients stay the same."> <span>The standard errors, intervals and p-values</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="b" data-lesson="/modeling/diagnostics/leverage/" data-title="Leverage">
      <legend>4. One case has an extreme value of x, and its outcome lies exactly on the line of the other cases. What is true?</legend>
      <label><input type="radio" name="esa-diag-check-4" value="a" data-why="Leverage depends only on x, and here x is extreme."> <span>Low leverage, high influence</span></label>
      <label><input type="radio" name="esa-diag-check-4" value="b" data-why="Leverage is the potential to change the line. This case does not use it."> <span>High leverage, no influence on the coefficients</span></label>
      <label><input type="radio" name="esa-diag-check-4" value="c" data-why="It agrees with the others and makes the slope more precise."> <span>It should be removed, because it is extreme.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/modeling/diagnostics/cooks-distance/" data-title="Cook's Distance">
      <legend>5. Two similar outliers lie close together. Why can Cook’s distance be small for both?</legend>
      <label><input type="radio" name="esa-diag-check-5" value="a" data-why="This is called masking. Delete such cases together as a check."> <span>It deletes one case at a time, and the other one still holds the line.</span></label>
      <label><input type="radio" name="esa-diag-check-5" value="b" data-why="They pull in the same direction."> <span>Because two outliers cancel each other.</span></label>
      <label><input type="radio" name="esa-diag-check-5" value="c" data-why="Cook’s distance combines the leverage and the residual."> <span>Because it looks only at x.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/modeling/diagnostics/diagnostic-workflow/" data-title="Diagnostic Workflow">
      <legend>6. All cases with |t| &gt; 2 are deleted and the model is fitted again. What happens to its p-values?</legend>
      <label><input type="radio" name="esa-diag-check-6" value="a" data-why="About 5% of perfectly good cases exceed 2."> <span>They become more accurate, because the data are clean.</span></label>
      <label><input type="radio" name="esa-diag-check-6" value="b" data-why="Deleting the largest residuals makes the error variance look smaller."> <span>They do not change.</span></label>
      <label><input type="radio" name="esa-diag-check-6" value="c" data-why="They ignore the deletion. In the lesson’s simulation 11.4% instead of 5% are significant."> <span>They are too small on average.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <p class="esa-check-score" role="status" aria-live="polite"></p>
    <button type="button" class="btn btn-outline esa-check-reset">Start again</button>
    <noscript><p class="esa-noscript" role="note">The feedback needs JavaScript. Correct answers: 1: second option; 2: first option; 3: third option; 4: second option; 5: first option; 6: third option.</p></noscript>
  </div>
</section>
<script src="/js/self-check.js" defer></script>

<!-- NAVIGATION -->

<section class="section section-slim">

  <div class="lesson-nav">

    <a class="btn btn-outline" href="/modeling/assumptions/">
      ← Previous Block: Model Assumptions
    </a>

    <a class="btn" href="/modeling/model-fit-comparison/">
      Next Block: Model Fit & Comparison →
    </a>

  </div>

</section>

<!-- CONTINUE READING SCRIPT -->

<script>
(function () {

  try {

    const KEY =
      "esa_continue_modeling_diagnostics_lesson_v0";

    const raw = localStorage.getItem(KEY);

    if (!raw) return;

    const data = JSON.parse(raw);

    // Only exact, published block lessons with their original labels are resumable.
    // Never trust a stored href or interpret stored text as HTML.
    const published = new Map([
      ["/modeling/diagnostics/residuals/", "Residuals"],
      ["/modeling/diagnostics/residual-plots/", "Residual Plots"],
      ["/modeling/diagnostics/nonlinearity/", "Diagnosing Nonlinearity"],
      ["/modeling/diagnostics/heteroscedasticity/", "Diagnosing Heteroscedasticity"],
      ["/modeling/diagnostics/outliers/", "Outliers and Influential Observations"],
      ["/modeling/diagnostics/leverage/", "Leverage"],
      ["/modeling/diagnostics/influence/", "Influence"],
      ["/modeling/diagnostics/cooks-distance/", "Cook's Distance"],
      ["/modeling/diagnostics/diagnostic-workflow/", "Diagnostic Workflow"]
    ]);
    if (!data || typeof data !== "object" ||
        typeof data.url !== "string" || typeof data.label !== "string" ||
        !published.has(data.url) || published.get(data.url) !== data.label ||
        !Number.isSafeInteger(data.ts) || data.ts <= 0 ||
        data.ts > Date.now()+5*60*1000) return;

    const wrap =
      document.getElementById(
        "continue-reading-modeling-diagnostics"
      );

    const label =
      document.getElementById(
        "continue-reading-modeling-diagnostics-label"
      );

    const btn =
      document.getElementById(
        "continue-reading-modeling-diagnostics-btn"
      );

    const strong = document.createElement("strong");
    strong.textContent = data.label;
    label.replaceChildren("You last visited: ", strong);

    btn.setAttribute("href", data.url);

    wrap.style.display = "block";

  } catch (e) {}

})();
</script>