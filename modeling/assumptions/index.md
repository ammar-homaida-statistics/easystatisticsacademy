---
layout: default
title: Block 4 — Model Assumptions
description: Learn the assumptions behind regression models, why they matter, how violations affect interpretation, and how statisticians think about model validity.
permalink: /modeling/assumptions/
sidebar: false
learning_resource: true
translation_pair: assumptions-hub
---

<!-- SAVE BLOCK PROGRESS -->
<script>
(function () {

  const KEY = "esa_continue_modeling_last_block_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/modeling/assumptions/",
    label: "Block 4 — Model Assumptions",
    ts: Date.now()
  }));
  } catch (_) {
    // Browsing must continue even when storage is blocked.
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
        <span class="badge">Block 4</span>
        <span class="badge">Assumptions</span>
        <span class="badge">Validity</span>
      </div>

      <h1>Block 4 — Model Assumptions</h1>
      <p><a href="/ar/modeling/assumptions/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: افتراضات النموذج</a></p>

      <p class="lead">
        Statistical models rely on assumptions about how data are generated
        and how relationships behave.
      </p>

      <p class="lead">
        This block explains why assumptions exist,
        how they affect interpretation,
        what happens when they fail,
        and how statisticians evaluate model validity in practice.
      </p>

      <p class="muted-mini">
        8 lessons • Model validity • Builds on Multiple Regression • Prepares for Diagnostics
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
          ⚙️
        </div>

        <div>

          <strong>Why this block matters</strong>

          <p>
            A regression model can produce impressive-looking results while
            violating assumptions that make those results unreliable.
            Understanding assumptions is essential for interpreting models responsibly.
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
          <div class="mini-body">8 structured lessons</div>
        </div>

        <div class="mini">
          <div class="mini-title">Level</div>
          <div class="mini-body">Regression validity and interpretation</div>
        </div>

        <div class="mini">
          <div class="mini-title">Main skill</div>
          <div class="mini-body">
            Evaluate whether a model can be trusted
          </div>
        </div>

        <div class="mini">
          <div class="mini-title">Next block</div>
          <div class="mini-body">
            Diagnostics
          </div>
        </div>

      </div>

    </div>

  </div>

</section>

<!-- CONTINUE READING -->

<section
  class="section"
  id="continue-reading-modeling-assumptions"
  style="display:none;"
>

  <div class="callout">

    <div class="callout-copy">

      <h2>Continue reading</h2>

      <p
        id="continue-reading-modeling-assumptions-label"
        class="muted-mini"
      ></p>

      <a
        class="btn"
        id="continue-reading-modeling-assumptions-btn"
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
      These lessons introduce the assumptions behind regression models,
      explain their purpose,
      and examine the consequences of assumption violations.
    </p>

  </div>

  <div class="grid grid-2">

    <!-- LESSON 1 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/assumptions/why-assumptions/">
          Why Assumptions Matter
        </a>
      </h3>

      <p>
        Learn why statistical models require assumptions and how assumptions support valid interpretation.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Validity</span>
        <span class="pill">Inference</span>
        <span class="pill">Models</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/assumptions/why-assumptions/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 2 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/assumptions/linearity/">
          Linearity
        </a>
      </h3>

      <p>
        Understand the assumption that the model correctly represents the relationship between predictors and outcome.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Linearity</span>
        <span class="pill">Functional Form</span>
        <span class="pill">Relationships</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/assumptions/linearity/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 3 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/assumptions/independence/">
          Independence
        </a>
      </h3>

      <p>
        Learn why observations should not systematically influence one another.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Independence</span>
        <span class="pill">Sampling</span>
        <span class="pill">Dependence</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/assumptions/independence/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 4 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/assumptions/homoscedasticity/">
          Homoscedasticity
        </a>
      </h3>

      <p>
        Understand constant error variance and why changing variance affects inference.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Variance</span>
        <span class="pill">Errors</span>
        <span class="pill">Residuals</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/assumptions/homoscedasticity/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 5 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/assumptions/normality/">
          Normality of the Errors
        </a>
      </h3>

      <p>Learn why normal errors matter mainly for inference rather than estimation.</p>

      <div class="lesson-card-tags">
        <span class="pill">Normality</span>
        <span class="pill">Residuals</span>
        <span class="pill">Inference</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/assumptions/normality/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 6 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/assumptions/outliers/">
          Outliers and Their Impact
        </a>
      </h3>

      <p>
        Understand how unusual observations can influence model estimates and conclusions.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Outliers</span>
        <span class="pill">Influence</span>
        <span class="pill">Robustness</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/assumptions/outliers/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 7 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/assumptions/violations/">
          Violations and Consequences
        </a>
      </h3>

      <p>
        Learn what breaks when assumptions fail and how violations affect interpretation.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Violations</span>
        <span class="pill">Consequences</span>
        <span class="pill">Validity</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/assumptions/violations/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 8 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/assumptions/robustness/">
          Robustness and Practical Thinking
        </a>
      </h3>

      <p>
        Learn which assumptions matter most and how analysts think about imperfect models in practice.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Robustness</span>
        <span class="pill">Practice</span>
        <span class="pill">Judgment</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/assumptions/robustness/">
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
        Multiple regression provides estimates,
        but assumptions determine whether those estimates can be trusted.
        This block develops the framework needed to evaluate model validity.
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
              <td>Linearity</td>
              <td>Ensures the model structure is appropriate</td>
            </tr>

            <tr>
              <td>Independence</td>
              <td>Supports valid uncertainty estimates</td>
            </tr>

            <tr>
              <td>Homoscedasticity</td>
              <td>Improves reliability of standard errors</td>
            </tr>

            <tr>
              <td>Normality</td>
              <td>Supports hypothesis testing and confidence intervals</td>
            </tr>

            <tr>
              <td>Robustness</td>
              <td>Guides practical decision-making when assumptions fail</td>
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

        <li>Understand why regression assumptions exist</li>

        <li>Explain each major assumption conceptually</li>

        <li>Recognize common assumption violations</li>

        <li>Understand the consequences of violations</li>

        <li>Distinguish critical from less critical assumptions</li>

        <li>Develop practical thinking about model validity</li>

        <li>Understand robustness in applied modeling</li>

        <li>Prepare for formal model diagnostics</li>

      </ul>

    </div>

    <div class="callout-side">

      <div class="mini">

        <div class="mini-title">Next block</div>

        <div class="mini-body">
          Continue to <strong>Diagnostics</strong>
        </div>

      </div>

      <div class="mini">

        <div class="mini-title">Core idea</div>

        <div class="mini-body">
          Assumptions determine whether model interpretations can be trusted.
        </div>

      </div>

      <div class="mini">

        <div class="mini-title">Big transition</div>

        <div class="mini-body">
          The next block focuses on diagnosing assumptions using real analytical tools.
        </div>

      </div>

    </div>

  </div>

</section>

<section class="section" id="self-check" aria-labelledby="esa-assump-check-heading">
  <div class="content-narrow esa-self-check" id="esa-assump-check" data-self-check>
    <h2 id="esa-assump-check-heading">Check Your Understanding: Model Assumptions</h2>
    <p>Six questions about the lessons of this block. After each answer you get an explanation and a link to the lesson. Answers are not saved or transmitted.</p>
    <fieldset data-answer="b" data-lesson="/modeling/assumptions/independence/" data-title="Independence">
      <legend>1. Sales rise steadily for 50 months, so neighboring months have similar values. The model contains the time trend. Is the independence assumption violated?</legend>
      <label><input type="radio" name="esa-assump-check-1" value="a" data-why="The assumption concerns the errors, not the outcome. The trend is already in the model."> <span>Yes, because the sales are autocorrelated.</span></label>
      <label><input type="radio" name="esa-assump-check-1" value="b" data-why="Check the residuals in time order, for example with the Durbin–Watson statistic."> <span>Not necessarily: what matters is whether the errors around the trend are related.</span></label>
      <label><input type="radio" name="esa-assump-check-1" value="c" data-why="The errors around the trend can still be autocorrelated."> <span>No, because time series are always independent once a trend is included.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/modeling/assumptions/linearity/" data-title="Linearity">
      <legend>2. Which model can ordinary least squares fit directly?</legend>
      <label><input type="radio" name="esa-assump-check-2" value="a" data-why="It is linear in the coefficients, although it is a curve in X."> <span>Mean of Y = β₀ + β₁ ln(X)</span></label>
      <label><input type="radio" name="esa-assump-check-2" value="b" data-why="β₁ stands inside the exponential, so the model is not linear in the coefficients."> <span>Mean of Y = β₀ exp(β₁X)</span></label>
      <label><input type="radio" name="esa-assump-check-2" value="c" data-why="“Linear” refers to the coefficients, not to the shape in X."> <span>Neither, because both are curves in X</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/modeling/assumptions/homoscedasticity/" data-title="Homoscedasticity">
      <legend>3. The error variance grows with income. What does this mainly affect?</legend>
      <label><input type="radio" name="esa-assump-check-3" value="a" data-why="Unequal variances alone do not bias the least-squares slope."> <span>The slope estimate, which becomes biased</span></label>
      <label><input type="radio" name="esa-assump-check-3" value="b" data-why="The ordinary standard errors can stay wrong in large samples too."> <span>Nothing, if the sample is large</span></label>
      <label><input type="radio" name="esa-assump-check-3" value="c" data-why="Robust standard errors are a common remedy. They leave the coefficients unchanged."> <span>The ordinary standard errors, intervals and p-values</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="b" data-lesson="/modeling/assumptions/normality/" data-title="Normality">
      <legend>4. The errors are clearly skewed, and n = 5,000. Which result needs the most care?</legend>
      <label><input type="radio" name="esa-assump-check-4" value="a" data-why="In a sample this large the Central Limit Theorem usually protects it."> <span>The confidence interval for the slope</span></label>
      <label><input type="radio" name="esa-assump-check-4" value="b" data-why="It depends on the shape of the errors at every sample size."> <span>The prediction interval for one new case</span></label>
      <label><input type="radio" name="esa-assump-check-4" value="c" data-why="Least squares does not need normal errors to estimate the slope."> <span>The slope estimate itself</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/modeling/assumptions/outliers/" data-title="Outliers">
      <legend>5. One outcome is 30 points too high because of a typing error. Where does it change the slope most?</legend>
      <label><input type="radio" name="esa-assump-check-5" value="a" data-why="Points far from the mean of x have high leverage."> <span>At the edge of the x-range</span></label>
      <label><input type="radio" name="esa-assump-check-5" value="b" data-why="There it moves the whole line up but leaves the slope almost unchanged."> <span>In the middle of the x-range</span></label>
      <label><input type="radio" name="esa-assump-check-5" value="c" data-why="The same error changes the slope from 4 to 5.36 at the edge of the lesson’s example, and not at all in the middle."> <span>The position does not matter, because the error is the same</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/modeling/assumptions/robustness/" data-title="Robustness">
      <legend>6. Which problem does a larger sample repair by itself?</legend>
      <label><input type="radio" name="esa-assump-check-6" value="a" data-why="The estimate settles on the best straight line, not on the curve."> <span>A straight line fitted to a curve</span></label>
      <label><input type="radio" name="esa-assump-check-6" value="b" data-why="The interval gets narrower but remains too narrow for the information in the data."> <span>Usual standard errors with positively dependent observations</span></label>
      <label><input type="radio" name="esa-assump-check-6" value="c" data-why="The Central Limit Theorem makes the estimates approximately normal."> <span>Moderately non-normal errors, for tests of the coefficients</span></label>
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

    <a class="btn btn-outline" href="/modeling/multiple-regression/">
      ← Previous Block: Multiple Regression
    </a>

    <a class="btn" href="/modeling/diagnostics/">
      Next Block: Diagnostics →
    </a>

  </div>

</section>

<!-- CONTINUE READING SCRIPT: allowlisted progress records only -->
<script>
(function () {
  "use strict";
  const KEY = "esa_continue_modeling_assumptions_lesson_v0";
  const ALLOWED = {
  "/modeling/assumptions/why-assumptions/": "Why Assumptions Matter",
  "/modeling/assumptions/linearity/": "Linearity",
  "/modeling/assumptions/independence/": "Independence",
  "/modeling/assumptions/homoscedasticity/": "Homoscedasticity",
  "/modeling/assumptions/normality/": "Normality",
  "/modeling/assumptions/outliers/": "Outliers",
  "/modeling/assumptions/violations/": "Assumption Violations",
  "/modeling/assumptions/robustness/": "Robustness"
};
  const wrap = document.getElementById("continue-reading-modeling-assumptions");
  const label = document.getElementById("continue-reading-modeling-assumptions-label");
  const button = document.getElementById("continue-reading-modeling-assumptions-btn");
  if (!wrap || !label || !button) return;
  try {
    const raw = localStorage.getItem(KEY);
    if (!raw) return;
    const data = JSON.parse(raw);
    if (!data || typeof data !== "object" || Array.isArray(data)) return;
    if (typeof data.url !== "string" ||
        !Object.prototype.hasOwnProperty.call(ALLOWED, data.url)) return;
    if (typeof data.label !== "string" || data.label !== ALLOWED[data.url]) return;
    if (typeof data.ts !== "number" || !Number.isSafeInteger(data.ts) ||
        data.ts <= 0 || data.ts > Date.now()+5*60*1000) return;
    label.textContent = "You last visited: " + data.label;
    button.setAttribute("href", data.url);
    wrap.style.display = "block";
  } catch (_) {
    // Invalid JSON or unavailable localStorage must never affect navigation.
  }
})();
</script>
