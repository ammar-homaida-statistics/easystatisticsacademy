---
layout: default
title: Confounding
seo_title: "Confounding in Multiple Regression"
description: Learn what confounding is, how omitted variables bias regression slopes, and why adjusting for a mediator or a collider can create bias instead of removing it.
permalink: /modeling/multiple-regression/confounding/
sidebar: false
math: true
learning_resource: true
translation_pair: mr-confounding
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_modeling_multiple_regression_lesson_v0";

  try {
  localStorage.setItem(KEY, JSON.stringify({
    url: "/modeling/multiple-regression/confounding/",
    label: "Confounding",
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
      <span class="badge">Confounding</span>
    </div>

    <h1>Confounding</h1>
    {% include lab-noscript.html %}
    <p><a href="/ar/modeling/multiple-regression/confounding/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: الإرباك</a></p>

    <p class="lead">
      Relationships observed in data can sometimes be misleading because important variables are omitted from the analysis.
    </p>

    <p class="lead">
      Confounding occurs when a third variable influences both a predictor and an outcome, making it difficult to isolate the true relationship between them.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/modeling/multiple-regression/adjusted-effects/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/modeling/multiple-regression/coefficients/">
         Next: Coefficients →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>Why Confounding Matters</h2>

    <p>
      One of the biggest challenges in statistical analysis is determining whether an observed relationship reflects a genuine effect or is partly explained by another variable.
    </p>

    <p>
      Without accounting for important variables, regression coefficients can become misleading.
    </p>

    <div class="concept-box">

      <strong>Main idea:</strong>

      <p>
        Confounding occurs when a predictor and the outcome share a common cause. If that cause is left out, part of its effect is credited to the predictor.
      </p>

    </div>

    <h2>A Simple Example</h2>

    <p>
      Suppose we observe that people who carry lighters have higher rates of lung cancer.
    </p>

    <p>
      A simple analysis might suggest that carrying a lighter causes cancer.
    </p>

    <p>
      However, an important third variable exists:
    </p>

    <div class="example-box">

      <p>
        Smoking
      </p>
    </div>

    <p>
      Smoking leads people to carry a lighter, and smoking also causes lung cancer.
    </p>

    <p>
      Smoking is therefore a confounder.
    </p>

    <h2>What Makes a Variable a Confounder?</h2>

    <p>
      In the simplest case, a confounder satisfies three conditions:
    </p>

    <ul class="bullets">

      <li>It affects the predictor, or shares a cause with it</li>

      <li>It affects the outcome by a route that does not pass through the predictor</li>

      <li>It is not itself a result of the predictor or of the outcome</li>

    </ul>

    <p>
      Being associated with both the predictor and the outcome is not enough. Variables that lie between the two, and variables that both of them influence, are also associated with both, but they are not confounders. The section on mediators and colliders below shows why this matters.
    </p>

    <p>
      The data alone cannot tell these cases apart. Deciding what is a confounder takes knowledge of how the variables came about, including their order in time.
    </p>

    <h2>Visualizing Confounding</h2>

    <p>
      A confounding structure often looks like:
    </p>

    <div class="example-box">

      <p>
        Confounder → Predictor
      </p>

      <p>
        Confounder → Outcome
      </p>
    </div>

    <p>
      Because the confounder influences both variables, it can create or alter observed associations.
    </p>

    <h2>A Salary Example</h2>

    <p>
      Suppose we examine the relationship between education and salary.
    </p>

    <p>
      A simple regression might show a strong positive association.
    </p>

    <p>
      However, work experience may also affect salary and may be related to educational attainment.
    </p>

    <p>
      If experience is omitted, the education coefficient may partially capture experience effects.
    </p>

    <p>
      This example needs care. Extra years of schooling often mean fewer years at work, so experience can be partly a result of education. In that case it is not purely a confounder, and adjusting for it changes the question being answered.
    </p>

    <h2>How Large Is the Bias?</h2>

    <p>
      Suppose the outcome depends on X with coefficient β₁ and on Z with coefficient β₂. If you leave Z out, the slope of X does not estimate β₁. It estimates:
    </p>

    \[
\beta_1+\beta_2\,\delta
\]

    <p>
      Here δ is the slope from regressing Z on X. The second term is the omitted-variable bias. It is zero only if Z has no effect of its own (β₂ = 0) or is uncorrelated with X (δ = 0).
    </p>

    <p>
      For example, let X be weekly study hours, Y the exam score and Z the score on a test taken before the course. Suppose each study hour adds β₁ = 4 points and each point on the earlier test adds β₂ = 2 points. Suppose also that weaker students study more, so the earlier score is 0.5 points lower for each extra study hour, which means δ = −0.5. The model without the earlier test then gives a slope of 4 + 2 × (−0.5) = 3 points per hour. Here the omitted variable hides part of the effect.
    </p>

    <p>
      The sign of β₂ × δ tells you the direction: a positive product pushes the slope up, and a negative product pushes it down.
    </p>

    <h2>Confounding Can Inflate Effects</h2>

    <p>
      Sometimes confounding causes estimated effects to appear larger than they truly are.
    </p>

    <p>
      In this case:
    </p>

    <ul class="bullets">

      <li>The predictor appears more important than it really is</li>

      <li>The coefficient becomes exaggerated</li>

      <li>Conclusions become misleading</li>

    </ul>

    <h2>Confounding Can Reduce Effects</h2>

    <p>
      Confounding does not always inflate relationships.
    </p>

    <p>
      It can also hide genuine effects.
    </p>

    <p>
      In some situations:
    </p>

    <ul class="bullets">

      <li>Estimated effects become smaller</li>

      <li>True relationships become obscured</li>

      <li>Important variables appear unimportant</li>

    </ul>

    <h2>Confounding Can Reverse Conclusions</h2>

    <p>
      In extreme cases, confounding can even reverse the sign of an estimated effect.
    </p>

    <p>
      This phenomenon is related to:
    </p>

    <div class="example-box">

      <p>
        Simpson's Paradox
      </p>
    </div>

    <p>
      Relationships observed in aggregated data may disappear or reverse after controlling for a confounding variable.
    </p>

    <div class="concept-box">

      <strong>Important warning:</strong>

      <p>
        An observed association can change dramatically once important confounders are included in the model.
      </p>

    </div>

    <h2>How Multiple Regression Helps</h2>

    <p>
      One major motivation for multiple regression is controlling for confounding variables.
    </p>

    <p>
      By including additional predictors, the model can estimate adjusted effects.
    </p>

    <p>
      When the added variables are confounders, this removes their part of the bias.
    </p>

    <h2>Controlling for a Confounder</h2>

    <p>
      Returning to the salary example:
    </p>

    <ul class="bullets">

      <li>Simple model: Salary ~ Education</li>

      <li>Multiple model: Salary ~ Education + Experience</li>

    </ul>

    <p>
      The second model adjusts for experience.
    </p>

    <p>
      The education coefficient now reflects the relationship after accounting for experience.
    </p>

    <h2>Adjusted Effects and Confounding</h2>

    <p>
      The concept of adjusted effects exists largely because of confounding.
    </p>

    <p>
      Without adjustment, coefficients may reflect mixtures of several influences.
    </p>

    <p>
      Adjustment attempts to separate these influences.
    </p>

    <h2>Not Every Variable Is a Confounder</h2>

    <p>
      Simply adding variables does not automatically improve a model.
    </p>

    <p>
      A variable that is unrelated to both the predictor and outcome is not a confounder.
    </p>

    <p>
      Including irrelevant variables may increase complexity without addressing bias.
    </p>

    <p>
      Some variables do active harm when they are added. That is the subject of the next section.
    </p>

    <h2>Mediators and Colliders: When Adjusting Hurts</h2>

    <p>
      Three kinds of third variable can look the same in a correlation table:
    </p>

    <div class="table-wrap">

      <table style="display:table;min-width:0;white-space:normal">
<caption>Roles of a third variable and whether to adjust</caption>

        <thead>
          <tr>
            <th scope="col">Role of Z</th>
            <th scope="col">Structure</th>
            <th scope="col">Adjust?</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <th scope="row">Confounder</th>
            <td>Z causes X and Y</td>
            <td>Yes</td>
          </tr>

          <tr>
            <th scope="row">Mediator</th>
            <td>X causes Z, and Z causes Y</td>
            <td>Not for the total effect</td>
          </tr>

          <tr>
            <th scope="row">Collider</th>
            <td>X and Y both cause Z</td>
            <td>No</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      <strong>Mediator.</strong> Suppose exercise lowers body weight, and lower weight lowers blood pressure. Adjusting for weight removes the part of the benefit that works through weight, so the coefficient no longer shows the total effect of exercise.
    </p>

    <p>
      <strong>Collider.</strong> Suppose a college admits students for high grades or for sporting talent, and the two are unrelated among applicants. Among admitted students they become negatively related, because a student with weak grades must have got in through sport. Adjusting for admission, or studying only admitted students, creates an association that was not there.
    </p>

    <div class="concept-box" id="esa-adj-lab" aria-labelledby="esa-adj-title" style="min-width:0;overflow-wrap:anywhere">
      <h3 id="esa-adj-title">Interactive Explorer: Should You Adjust for Z?</h3>
      <p>Choose the role of Z. The explorer builds data from that structure and fits two regressions of Y on X: one without Z and one with Z. The target is the total effect of X on Y.</p>
      <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
        <label style="flex:1 1 180px">Role of Z
          <select id="esa-adj-role" style="width:100%;max-width:260px">
            <option value="confounder" selected>Confounder</option>
            <option value="mediator">Mediator</option>
            <option value="collider">Collider</option>
          </select></label>
        <label style="flex:1 1 110px">Direct effect t
          <input id="esa-adj-t" type="number" min="-3" max="3" step="0.1" value="0.5" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 110px">Strength a
          <input id="esa-adj-a" type="number" min="-3" max="3" step="0.1" value="1" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 110px">Strength b
          <input id="esa-adj-b" type="number" min="-3" max="3" step="0.1" value="1" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 110px">Sample size n
          <input id="esa-adj-n" type="number" min="20" max="500" step="1" value="100" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 110px">Seed
          <input id="esa-adj-seed" type="number" min="1" max="999999" step="1" value="120" style="width:100%;max-width:130px"></label>
        <button type="button" class="btn" id="esa-adj-new">New seed</button>
        <button type="button" class="btn btn-outline" id="esa-adj-reset">Reset</button>
      </div>
      <p style="margin-top:.75rem">Structure: <strong id="esa-adj-path" dir="ltr"></strong></p>
      <p id="esa-adj-status" role="status" aria-live="polite"></p>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Slope of X with and without Z">
        <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
          <caption>Slope of X in the two regressions</caption>
          <thead><tr><th scope="col">Quantity</th><th scope="col">Without Z</th><th scope="col">With Z</th></tr></thead>
          <tbody id="esa-adj-table"></tbody>
        </table>
      </div>
      <figure style="margin:0;max-width:420px">
        <svg id="esa-adj-chart" viewBox="0 0 360 200" role="img" aria-label="Distribution of the estimated slope of X with and without Z" style="width:100%;height:auto"></svg>
        <figcaption>Estimated slopes from 1,000 simulated samples. Dashed blue: without Z. Solid orange: with Z. The vertical line is the true total effect.</figcaption>
      </figure>
      <p><strong>What a and b mean.</strong> Confounder: a is the effect of Z on X, and b the effect of Z on Y. Mediator: a is the effect of X on Z, and b the effect of Z on Y. Collider: a is the effect of X on Z, and b the effect of Y on Z. All relations are linear, and every noise term is an independent standard normal variable.</p>
      <p><strong>Default values</strong> (t = 0.5, a = b = 1), long-run slopes:</p>
      <ul class="bullets">
        <li>Confounder: 1.000 without Z and 0.500 with Z. The total effect is 0.500, so adjusting is right.</li>
        <li>Mediator: 1.500 without Z and 0.500 with Z. The total effect is 1.500, so adjusting removes most of it.</li>
        <li>Collider: 0.500 without Z and −0.250 with Z. The total effect is 0.500, so adjusting even reverses the sign.</li>
      </ul>
      <p>A larger sample does not help. Raise n to 500 and the wrong answer only becomes more precise.</p>
    </div>
    <script src="/js/adjustment-lab.js" defer></script>

    <h3>Choosing Control Variables</h3>

    <ul class="bullets">

      <li>Draw the assumed causes as arrows before fitting the model.</li>

      <li>Prefer variables measured before the predictor took its value. A later variable may be a mediator or a collider.</li>

      <li>Do not select controls by p-values, or by how much the coefficient changes. A collider can change it a great deal.</li>

      <li>State the assumptions, because the data cannot confirm them.</li>

    </ul>

    <p>
      Adjusting for a mediator can be reasonable if you want the direct effect only, but this needs further assumptions, such as no unmeasured common cause of the mediator and the outcome.
    </p>

    <p>
      <small>References: Greenland, S., Pearl, J., &amp; Robins, J. M. (1999). Causal diagrams for epidemiologic research. <em>Epidemiology</em>, 10(1), 37–48. Cinelli, C., Forney, A., &amp; Pearl, J. (2024). A crash course in good and bad controls. <em>Sociological Methods &amp; Research</em>, 53(3), 1071–1104.</small>
    </p>

    <h2>Confounding vs Causation</h2>

    <p>
      Confounding is especially important in causal analysis.
    </p>

    <p>
      A relationship may appear causal when it is actually driven by an omitted third variable.
    </p>

    <p>
      Identifying and controlling confounders is therefore a central challenge in observational studies.
    </p>

    <h2>Can Regression Eliminate All Confounding?</h2>

    <p>
      No.
    </p>

    <p>
      Multiple regression can only adjust for variables that are measured and included in the model.
    </p>

    <p>
      Unobserved confounders may still remain.
    </p>

    <div class="concept-box">

      <strong>Key limitation:</strong>

      <p>
        Regression can reduce confounding from observed variables, provided the model form is right and they are measured well. It cannot solve confounding caused by unmeasured factors.
      </p>

    </div>

    <h2>Why Analysts Care About Confounding</h2>

    <p>
      Understanding confounding helps analysts:
    </p>

    <ul class="bullets">

      <li>Interpret coefficients correctly</li>

      <li>Avoid misleading conclusions</li>

      <li>Build more realistic models</li>

      <li>Improve causal reasoning</li>

    </ul>

    <p>
      It is one of the most important ideas in applied statistics.
    </p>

    <h2>Confounding in Practice</h2>

    <p>
      Confounding appears in many fields:
    </p>

    <ul class="bullets">

      <li>Medicine</li>

      <li>Economics</li>

      <li>Public health</li>

      <li>Marketing</li>

      <li>Social science</li>

      <li>Data science</li>

    </ul>

    <p>
      Analysts constantly consider whether omitted variables might be influencing observed relationships.
    </p>

    <h2>The Bigger Picture</h2>

    <p>
      Multiple regression is valuable because it helps address confounding by incorporating multiple predictors simultaneously.
    </p>

    <p>
      Although statistical adjustment cannot guarantee causal conclusions, it often provides a clearer and more realistic picture of relationships among variables.
    </p>

    <p>
      Understanding confounding is essential for interpreting regression results responsibly.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        Confounding occurs when a predictor and an outcome share a common cause. Multiple regression helps when it adjusts for confounders. Adjusting for a mediator or a collider can create bias, and unmeasured confounders may still remain.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      Once confounding is addressed, attention turns to the individual regression coefficients themselves.
    </p>

    <p>
      Each coefficient summarizes an adjusted relationship between a predictor and the outcome.
    </p>

    <p>
      The next lesson focuses on interpreting regression coefficients in multiple regression models.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Confounding occurs when a predictor and an outcome share a common cause</li>

        <li>Association with both the predictor and the outcome does not make a variable a confounder</li>

        <li>Omitting Z shifts the slope of X by β₂ × δ</li>

        <li>Confounding may inflate, reduce, or reverse apparent effects</li>

        <li>Multiple regression helps adjust for confounding variables</li>

        <li>Adjusted effects are estimated after accounting for included confounders</li>

        <li>Adjusting for a mediator or a collider can create bias, and more data does not remove it</li>

        <li>Regression can only adjust for measured variables included in the model</li>

        <li>Understanding confounding is essential for interpreting regression results responsibly</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/modeling/multiple-regression/adjusted-effects/">
         ← Previous: Adjusted Effects
      </a>

      <a class="btn"
         href="/modeling/multiple-regression/coefficients/">
         Next: Coefficients →
      </a>

    </div>

  </div>

</section>