---
layout: default
title: Block 2 — Simple Linear Regression
description: "Learn simple linear regression from first principles: regression equations, slope, intercept, residuals, least squares, prediction, and explained variation."
permalink: /modeling/simple-linear-regression/
sidebar: false
learning_resource: true
translation_pair: simple-linear-regression-hub
---

<!-- SAVE BLOCK PROGRESS -->
<script>
(function () {

  const KEY = "esa_continue_modeling_last_block_v0";

  try {
  localStorage.setItem(KEY, JSON.stringify({
    url: "/modeling/simple-linear-regression/",
    label: "Block 2 — Simple Linear Regression",
    ts: Date.now()
  }));
  } catch (_) { /* Storage is optional. */ }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card hero-split">

    <!-- LEFT -->

    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">Modeling</span>
        <span class="badge">Block 2</span>
        <span class="badge">Regression</span>
        <span class="badge">Interpretation</span>
      </div>

      <h1>Block 2 — Simple Linear Regression</h1>
    <p><a href="/ar/modeling/simple-linear-regression/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: الانحدار الخطي البسيط</a></p>

      <p class="lead">
        Simple linear regression is the first complete statistical model.
      </p>

      <p class="lead">
        This block introduces how relationships between variables are represented,
        how regression lines are interpreted,
        how predictions are generated,
        and how variation is explained through a statistical model.
      </p>

      <p class="muted-mini">
        9 lessons • First regression model • Builds on Modeling Foundations • Prepares for Multiple Regression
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
          📉
        </div>

        <div>

          <strong>Why this block matters</strong>

          <p>
            Linear regression is one of the most widely used tools in statistics,
            data science,
            economics,
            social science,
            and machine learning.
            Understanding regression correctly is essential before moving to more complex models.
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
          <div class="mini-body">Introductory regression modeling</div>
        </div>

        <div class="mini">
          <div class="mini-title">Main skill</div>
          <div class="mini-body">
            Interpret and understand simple regression models
          </div>
        </div>

        <div class="mini">
          <div class="mini-title">Next block</div>
          <div class="mini-body">
            Multiple Regression
          </div>
        </div>

      </div>

    </div>

  </div>

</section>

<!-- CONTINUE READING -->

<section
  class="section"
  id="continue-reading-modeling-slr"
  style="display:none;"
>

  <div class="callout">

    <div class="callout-copy">

      <h2>Continue reading</h2>

      <p
        id="continue-reading-modeling-slr-label"
        class="muted-mini"
      ></p>

      <a
        class="btn"
        id="continue-reading-modeling-slr-btn"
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
      These lessons develop the ideas of regression,
      prediction,
      residual variation,
      and interpretation from first principles.
    </p>

  </div>

  <div class="grid grid-2">

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/simple-linear-regression/what-is-regression/">
          What Is Regression?
        </a>
      </h3>

      <p>
        Learn how regression models relationships and why it is more than simply drawing a line through points.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Regression</span>
        <span class="pill">Relationships</span>
        <span class="pill">Modeling</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/simple-linear-regression/what-is-regression/">
         Open lesson
      </a>

    </div>

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/simple-linear-regression/regression-equation/">
          The Regression Equation
        </a>
      </h3>

      <p>
        Understand the mathematical structure of a simple regression model and the role of each component.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Equation</span>
        <span class="pill">Model</span>
        <span class="pill">Structure</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/simple-linear-regression/regression-equation/">
         Open lesson
      </a>

    </div>

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/simple-linear-regression/slope/">
          Slope Interpretation
        </a>
      </h3>

      <p>
        Learn how to interpret the effect of a one-unit change in the predictor variable.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Slope</span>
        <span class="pill">Effect</span>
        <span class="pill">Interpretation</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/simple-linear-regression/slope/">
         Open lesson
      </a>

    </div>

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/simple-linear-regression/intercept/">
          Intercept Interpretation
        </a>
      </h3>

      <p>
        Understand the meaning of the intercept and when it should or should not be interpreted.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Intercept</span>
        <span class="pill">Baseline</span>
        <span class="pill">Context</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/simple-linear-regression/intercept/">
         Open lesson
      </a>

    </div>

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/simple-linear-regression/residuals/">
          Residuals and Errors
        </a>
      </h3>

      <p>
        Learn how observed and predicted values differ and why residuals are central to regression.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Residuals</span>
        <span class="pill">Errors</span>
        <span class="pill">Variation</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/simple-linear-regression/residuals/">
         Open lesson
      </a>

    </div>

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/simple-linear-regression/least-squares/">
          Least Squares Method
        </a>
      </h3>

      <p>
        Understand why regression lines are fitted by minimizing squared residuals.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Least Squares</span>
        <span class="pill">Optimization</span>
        <span class="pill">Fit</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/simple-linear-regression/least-squares/">
         Open lesson
      </a>

    </div>

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/simple-linear-regression/r-squared/">
          R² (Explained Variation)
        </a>
      </h3>

      <p>
        Learn what R² measures, how it relates to model performance, and what it cannot tell us.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">R²</span>
        <span class="pill">Variation</span>
        <span class="pill">Fit</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/simple-linear-regression/r-squared/">
         Open lesson
      </a>

    </div>

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/simple-linear-regression/correlation-vs-regression/">
          Correlation vs Regression
        </a>
      </h3>

      <p>
        Distinguish association from modeling and understand how correlation relates to regression.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Correlation</span>
        <span class="pill">Association</span>
        <span class="pill">Regression</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/simple-linear-regression/correlation-vs-regression/">
         Open lesson
      </a>

    </div>

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/modeling/simple-linear-regression/prediction/">
          Prediction Using the Model
        </a>
      </h3>

      <p>
        Learn how regression generates predictions and why predictions have uncertainty.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Prediction</span>
        <span class="pill">Forecasting</span>
        <span class="pill">Uncertainty</span>
      </div>

      <a class="btn btn-outline"
         href="/modeling/simple-linear-regression/prediction/">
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
        Simple linear regression is the bridge between abstract modeling concepts
        and practical statistical models.
        It introduces coefficients,
        fitted values,
        residuals,
        prediction,
        and model interpretation.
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
              <td>Slope</td>
              <td>Foundation for interpreting regression coefficients</td>
            </tr>

            <tr>
              <td>Residuals</td>
              <td>Supports diagnostics and assumption checking</td>
            </tr>

            <tr>
              <td>Least Squares</td>
              <td>Provides the fitting principle used throughout regression</td>
            </tr>

            <tr>
              <td>R²</td>
              <td>Introduces model evaluation concepts</td>
            </tr>

            <tr>
              <td>Prediction</td>
              <td>Prepares for forecasting and applied modeling</td>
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

        <li>Understand simple regression as a statistical model</li>

        <li>Interpret slope and intercept correctly</li>

        <li>Understand residuals and model error</li>

        <li>Explain least squares conceptually</li>

        <li>Interpret R² appropriately</li>

        <li>Distinguish correlation from regression</li>

        <li>Understand prediction and its limitations</li>

        <li>Prepare for multiple regression models</li>

      </ul>

    </div>

    <div class="callout-side">

      <div class="mini">

        <div class="mini-title">Next block</div>

        <div class="mini-body">
          Continue to <strong>Multiple Regression</strong>
        </div>

      </div>

      <div class="mini">

        <div class="mini-title">Core idea</div>

        <div class="mini-body">
          Regression models relationships while accounting for variation.
        </div>

      </div>

      <div class="mini">

        <div class="mini-title">Big transition</div>

        <div class="mini-body">
          The next block expands from one predictor to many predictors.
        </div>

      </div>

    </div>

  </div>

</section>

<section class="section" id="self-check" aria-labelledby="esa-slr-check-heading">
  <div class="content-narrow esa-self-check" id="esa-slr-check" data-self-check>
    <h2 id="esa-slr-check-heading">Check Your Understanding: Simple Linear Regression</h2>
    <p>Six questions about the lessons of this block. After each answer you get an explanation and a link to the lesson. Answers are not saved or transmitted.</p>
    <fieldset data-answer="c" data-lesson="/modeling/simple-linear-regression/slope/" data-title="The Slope">
      <legend>1. The least-squares line has slope 0. What can you conclude?</legend>
      <label><input type="radio" name="esa-slr-check-1" value="a" data-why="For y = x² with x spread evenly from −1 to 1 the slope is 0, although x determines y."> <span>The outcome does not depend on the predictor in any way.</span></label>
      <label><input type="radio" name="esa-slr-check-1" value="b" data-why="If both variables vary, the correlation is defined, and it is 0 as well."> <span>The correlation is not defined.</span></label>
      <label><input type="radio" name="esa-slr-check-1" value="c" data-why="The slope describes only the straight-line part of a relationship. Look at the plot."> <span>There is no linear trend in these data, but a curved one is possible.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/modeling/simple-linear-regression/intercept/" data-title="The Intercept">
      <legend>2. House sizes in the data run from 80 to 400 m². The intercept of the price model is −20,000. What does it mean?</legend>
      <label><input type="radio" name="esa-slr-check-2" value="a" data-why="No house has size 0, and 0 lies far outside the data."> <span>It positions the line, but it is not the price of a real house.</span></label>
      <label><input type="radio" name="esa-slr-check-2" value="b" data-why="An intercept without a real meaning does not make the model wrong inside the range of the data."> <span>The model is wrong, because prices cannot be negative.</span></label>
      <label><input type="radio" name="esa-slr-check-2" value="c" data-why="The smallest house has 80 m², not 0. Its predicted price also includes 80 times the slope."> <span>The smallest house costs −20,000.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="b" data-lesson="/modeling/simple-linear-regression/residuals/" data-title="Residuals">
      <legend>3. The residuals show no pattern at all. What does this tell you?</legend>
      <label><input type="radio" name="esa-slr-check-3" value="a" data-why="An important predictor may be missing. If it is unrelated to the predictors in the model, the residuals still look random."> <span>The model explains most of the variation.</span></label>
      <label><input type="radio" name="esa-slr-check-3" value="b" data-why="A plot without a pattern concerns the form of the model, not the amount of variation explained."> <span>There is no sign of a wrong form for the predictors in the model.</span></label>
      <label><input type="radio" name="esa-slr-check-3" value="c" data-why="The errors can be large and still have no pattern."> <span>The model will predict new cases accurately.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/modeling/simple-linear-regression/r-squared/" data-title="R-Squared">
      <legend>4. You fit a line to two points with different x and y values. What is R²?</legend>
      <label><input type="radio" name="esa-slr-check-4" value="a" data-why="A line passes through any two such points. This says nothing about a third case."> <span>Always 1</span></label>
      <label><input type="radio" name="esa-slr-check-4" value="b" data-why="With two points R² is 1, whatever the population looks like."> <span>The squared correlation in the population</span></label>
      <label><input type="radio" name="esa-slr-check-4" value="c" data-why="With only two points the strength of the relationship cannot show."> <span>It depends on how strong the relationship is</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/modeling/simple-linear-regression/correlation-vs-regression/" data-title="Correlation vs Regression">
      <legend>5. The slope of y on x is 0.6 and the correlation is 0.775. What is the slope of x on y?</legend>
      <label><input type="radio" name="esa-slr-check-5" value="a" data-why="The second regression line is not the first one turned around, unless the correlation is 1 or −1."> <span>1 / 0.6 = 1.667</span></label>
      <label><input type="radio" name="esa-slr-check-5" value="b" data-why="The two slopes are equal only if both variables have the same standard deviation."> <span>0.6</span></label>
      <label><input type="radio" name="esa-slr-check-5" value="c" data-why="The product of the two slopes is r² = 0.6, so the other slope is 0.6 / 0.6 = 1.0."> <span>About 1.0</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="b" data-lesson="/modeling/simple-linear-regression/prediction/" data-title="Prediction">
      <legend>6. The sample grows from 50 to 5,000 students. What happens to the 95% prediction interval for one new student?</legend>
      <label><input type="radio" name="esa-slr-check-6" value="a" data-why="That is true of the confidence interval for the mean, not of the interval for one new case."> <span>Its width shrinks toward 0.</span></label>
      <label><input type="radio" name="esa-slr-check-6" value="b" data-why="The variance of the new student’s own error does not depend on the sample size."> <span>It becomes only slightly narrower.</span></label>
      <label><input type="radio" name="esa-slr-check-6" value="c" data-why="The factor √100 = 10 applies to the interval for the mean."> <span>It becomes ten times narrower.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <p class="esa-check-score" role="status" aria-live="polite"></p>
    <button type="button" class="btn btn-outline esa-check-reset">Start again</button>
    <noscript><p class="esa-noscript" role="note">The feedback needs JavaScript. Correct answers: 1: third option; 2: first option; 3: second option; 4: first option; 5: third option; 6: second option.</p></noscript>
  </div>
</section>
<script src="/js/self-check.js" defer></script>

<!-- NAVIGATION -->

<section class="section section-slim">

  <div class="lesson-nav">

    <a class="btn btn-outline" href="/modeling/foundations/">
      ← Previous Block: Modeling Foundations
    </a>

    <a class="btn" href="/modeling/multiple-regression/">
      Next Block: Multiple Regression →
    </a>

  </div>

</section>

<!-- Batch #92: allowlisted, safe, legacy-aware resume. -->
<script>
(function(){
  "use strict";
  const CURRENT="esa_continue_modeling_simple_linear_regression_lesson_v0";
  const LEGACY="esa_continue_modeling_slr_lesson_v0";
  const lessons=new Map([
    ["/modeling/simple-linear-regression/what-is-regression/", "What Is Regression?"],
    ["/modeling/simple-linear-regression/regression-equation/", "The Regression Equation"],
    ["/modeling/simple-linear-regression/slope/", "The Slope"],
    ["/modeling/simple-linear-regression/intercept/", "The Intercept"],
    ["/modeling/simple-linear-regression/residuals/", "Residuals"],
    ["/modeling/simple-linear-regression/least-squares/", "Least Squares"],
    ["/modeling/simple-linear-regression/r-squared/", "R-Squared"],
    ["/modeling/simple-linear-regression/correlation-vs-regression/", "Correlation vs Regression"],
    ["/modeling/simple-linear-regression/prediction/", "Prediction"]
  ]);
  const valid=(data)=>{
    if(!data||typeof data!=="object"||Array.isArray(data))return false;
    if(typeof data.url!=="string"||typeof data.label!=="string")return false;
    if(lessons.get(data.url)!==data.label)return false;
    if(typeof data.ts!=="number"||!Number.isSafeInteger(data.ts))return false;
    return data.ts>0&&data.ts<=Date.now()+5*60*1000;
  };
  try{
    let data=null;
    for(const key of [CURRENT,LEGACY]){
      const raw=localStorage.getItem(key);
      if(!raw)continue;
      try{const candidate=JSON.parse(raw);if(valid(candidate)){data=candidate;break;}}
      catch(_){}
    }
    if(!data)return;
    const wrap=document.getElementById("continue-reading-modeling-slr");
    const label=document.getElementById("continue-reading-modeling-slr-label");
    const btn=document.getElementById("continue-reading-modeling-slr-btn");
    if(!wrap||!label||!btn)return;
    label.textContent="You last visited: "+data.label;
    btn.setAttribute("href",data.url);
    wrap.style.display="block";
  }catch(_){/* Storage can be unavailable. */}
})();
</script>
