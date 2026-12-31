---
layout: default
title: Generalized Linear Models (GLMs)
description: Learn what Generalized Linear Models are, why they were developed, and how they unify many important statistical models within a single framework.
permalink: /modeling/extensions/glm/
sidebar: false
math: true
learning_resource: true
translation_pair: ext-glm
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_modeling_extensions_lesson_v0";

  try {
  localStorage.setItem(KEY, JSON.stringify({
    url: "/modeling/extensions/glm/",
    label: "Generalized Linear Models (GLMs)",
    ts: Date.now()
  }));
  } catch (_) {
    // Browser storage may be denied; retain normal page navigation.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Modeling</span>
      <span class="badge">Block 7</span>
      <span class="badge">Extensions</span>
      <span class="badge">GLMs</span>
    </div>

    <h1>Generalized Linear Models (GLMs)</h1>
{% include lab-noscript.html %}
    <p><a href="/ar/modeling/extensions/glm/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: النماذج الخطية المعمَّمة (GLMs)</a></p>

    <p class="lead">
      Linear regression and logistic regression may seem like completely different techniques.
    </p>

    <p class="lead">
      In reality, both belong to a broader family called Generalized Linear Models (GLMs).
    </p>

    <p class="lead">
      GLMs provide a unified framework for modeling many different types of outcomes while preserving familiar regression ideas.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/modeling/extensions/interpreting-logistic-coefficients/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/modeling/extensions/link-functions/">
         Next: Link Functions →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>Why Were GLMs Developed?</h2>

    <p>
      Ordinary linear regression works well for continuous outcomes under certain assumptions.
    </p>

    <p>
      However, many real-world outcomes do not satisfy those assumptions.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">

      <li>Binary outcomes</li>

      <li>Count outcomes</li>

      <li>Proportions</li>

      <li>Rates</li>

    </ul>

    <p>
      Researchers needed a framework that could accommodate different types of data while retaining the structure of regression analysis.
    </p>

    <div class="concept-box">

      <strong>Main idea:</strong>

      <p>
        Generalized Linear Models extend regression ideas so that many different outcome types can be modeled within a common framework.
      </p>

    </div>

    <h2>The Core Idea</h2>

    <p>
      GLMs preserve the central regression concept:
    </p>

    <div class="example-box">

      <p>
        Predict an outcome using one or more predictors.
      </p>
    </div>

    <p>What changes is how the expected outcome is connected to the predictors.</p>

    <p>Different outcome types require different probability distributions and link functions.</p>

    <h2>Three Components of a GLM</h2>

    <p>
      Every GLM contains three fundamental components:
    </p>

    <ol>

      <li>A random component</li>

      <li>A systematic component</li>

      <li>A link function</li>

    </ol>

    <p>
      Together these components define the model.
    </p>

    <h2>The Random Component</h2>

    <p>The random component specifies the probability distribution of the outcome for given values of the predictors.</p>

    <p>
      Different outcomes require different distributions.
    </p>

    <div class="table-wrap">

      <table>
<caption>Outcome types and common distributions</caption>

        <thead>
          <tr>
            <th scope="col">Outcome Type</th>
            <th scope="col">Common Distribution</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>Continuous</td>
            <td>Normal</td>
          </tr>

          <tr>
            <td>Binary</td>
            <td>Binomial</td>
          </tr>

          <tr>
            <td>Counts</td>
            <td>Poisson</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>The Systematic Component</h2>

    <p>
      The systematic component is the familiar linear predictor:
    </p>

    \[
    \eta = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \cdots + \beta_p x_p
    \]

    <p>
      This part closely resembles ordinary regression.
    </p>

    <p>
      Predictors and coefficients are combined into a linear expression.
    </p>

    <h2>The Link Function</h2>

    <p>
      The link function connects the expected outcome to the linear predictor.
    </p>

    <p>
      It transforms the expected outcome μ = E(Y | x), not the individual observations, so that it can be set equal to the linear predictor:
    </p>

    \[
    g(\mu) = \eta
    \]

    <p>
      Different GLMs use different link functions.
    </p>

    <div class="concept-box">

      <strong>Key insight:</strong>

      <p>
        The link function is what allows the same regression framework to handle many different outcome types.
      </p>

    </div>

    <h2>Linear Regression as a GLM</h2>

    <p>
      Ordinary linear regression is actually a special case of a GLM.
    </p>

    <p>
      It uses:
    </p>

    <ul class="bullets">

      <li>Normal distribution</li>

      <li>Identity link function</li>

    </ul>

    <p>
      In this case, no transformation is required.
    </p>

    <p>The mean of the outcome is modeled directly.</p>

    <h2>Logistic Regression as a GLM</h2>

    <p>
      Logistic regression is another GLM.
    </p>

    <p>
      It uses:
    </p>

    <ul class="bullets">

      <li>Binomial distribution</li>

      <li>Logit link function</li>

    </ul>

    <p>
      The logit transformation allows probabilities to be modeled using a linear predictor.
    </p>

    <h2>Poisson Regression as a GLM</h2>

    <p>
      Poisson regression is used for count data.
    </p>

    <p>
      It uses:
    </p>

    <ul class="bullets">

      <li>Poisson distribution</li>

      <li>Log link function</li>

    </ul>

    <p>It is the usual starting point for counts. It also makes a strong assumption, which needs checking.</p>

    <h2>Overdispersion: When Counts Vary Too Much</h2>

    <p>The Poisson distribution has no separate variance parameter. Its variance equals its mean:</p>

    \[
    \operatorname{Var}(Y\mid x)=\mu
    \]

    <p>Real counts often vary more, for example because people differ in ways the model does not include, or because events come in clusters. This is called overdispersion. A simple description is a variance that is φ times the mean:</p>

    \[
    \operatorname{Var}(Y\mid x)=\phi\,\mu
    \]

    <p>If the model for the mean is right, the estimated coefficients are still sensible. The Poisson standard errors are not. They are too small by the factor √φ, so confidence intervals are too narrow and p-values too small.</p>

    <div class="table-wrap" tabindex="0" role="region" aria-label="Large-sample coverage of a nominal 95% Poisson interval">
      <table style="display:table;min-width:0;white-space:normal">
        <caption>Large-sample coverage of a "95%" Poisson interval</caption>
        <thead><tr><th scope="col">Variance / mean (φ)</th><th scope="col">Coverage</th></tr></thead>
        <tbody>
          <tr><th scope="row">1</th><td>95.0%</td></tr>
          <tr><th scope="row">1.5</th><td>89.0%</td></tr>
          <tr><th scope="row">2</th><td>83.4%</td></tr>
          <tr><th scope="row">3</th><td>74.2%</td></tr>
        </tbody>
      </table>
    </div>

    <p>To estimate φ, divide the Pearson chi-square statistic by the residual degrees of freedom, where p is the number of coefficients:</p>

    \[
    \hat\phi=\frac{1}{n-p}\sum\frac{(y_i-\hat\mu_i)^2}{\hat\mu_i}
    \]

    <p>A value near 1 agrees with the Poisson assumption. The estimate is unreliable when most expected counts are very small, and a value above 1 can also come from a missing predictor or a wrong link.</p>

    <div class="concept-box" id="esa-over-lab" aria-labelledby="esa-over-title" style="min-width:0;overflow-wrap:anywhere">
      <h3 id="esa-over-title">Interactive Explorer: Can You Trust the Poisson Interval?</h3>
      <p>The explorer compares two groups with n counts each. Group 2 has the mean of group 1 times the rate ratio, and in both groups the variance is φ times the mean. Poisson regression estimates b₁, the logarithm of the rate ratio, in 2,000 simulated samples. The adjusted column multiplies the standard error by the square root of the estimated φ.</p>
      <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
        <label style="flex:1 1 130px">Mean of group 1
          <input id="esa-over-mu" type="number" min="2" max="20" step="0.5" value="4" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 130px">True rate ratio
          <input id="esa-over-ratio" type="number" min="0.5" max="2" step="0.05" value="1" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 130px">Variance / mean φ
          <input id="esa-over-phi" type="number" min="1" max="5" step="0.1" value="2" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 130px">Counts per group n
          <input id="esa-over-n" type="number" min="20" max="200" step="1" value="50" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 130px">Seed
          <input id="esa-over-seed" type="number" min="1" max="999999" step="1" value="122" style="width:100%;max-width:130px"></label>
        <button type="button" class="btn" id="esa-over-new">New seed</button>
        <button type="button" class="btn btn-outline" id="esa-over-reset">Reset</button>
      </div>
      <p id="esa-over-status" role="status" aria-live="polite"></p>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Results of the Poisson and the adjusted intervals">
        <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
          <caption>Results over 2,000 samples</caption>
          <thead><tr><th scope="col">Result</th><th scope="col">Poisson</th><th scope="col">Adjusted</th></tr></thead>
          <tbody id="esa-over-table"></tbody>
        </table>
      </div>
      <figure style="margin:0;max-width:420px">
        <svg id="esa-over-chart" viewBox="0 0 360 230" role="img" aria-label="First 40 Poisson confidence intervals" style="width:100%;height:auto"></svg>
        <figcaption>The first 40 Poisson intervals, shown as distance from the true value. Thin blue intervals contain it. Thick orange intervals miss it.</figcaption>
      </figure>
      <p><strong>Try this:</strong></p>
      <ul class="bullets">
        <li>Set φ to 1. The two columns then agree closely.</li>
        <li>Raise n to 200 with φ = 2. The Poisson interval gets narrower, but its coverage does not recover.</li>
        <li>With a rate ratio of 1, every p-value below 0.05 is a false alarm. Compare the two columns.</li>
      </ul>
    </div>
    <script src="/js/overdispersion-lab.js" defer></script>

    <h3>What You Can Do</h3>

    <ul class="bullets">
      <li>Use quasi-Poisson regression. It keeps the coefficients and multiplies their standard errors by the square root of the estimated φ, as the explorer does.</li>
      <li>Use negative binomial regression. It usually assumes a variance of μ + αμ², so it weights the observations differently and the coefficients can change (Ver Hoef and Boveng, 2007).</li>
      <li>Use robust standard errors if you trust the model for the mean but not the variance.</li>
      <li>None of these corrects for a wrong model of the mean or for dependent observations.</li>
    </ul>

    <p><small>Reference: Ver Hoef, J. M., &amp; Boveng, P. L. (2007). Quasi-Poisson vs. negative binomial regression: How should we model overdispersed count data? <em>Ecology</em>, 88(11), 2766–2772.</small></p>

    <h2>A Unified Framework</h2>

    <p>
      One of the greatest strengths of GLMs is that they place many models under a single conceptual umbrella.
    </p>

    <p>
      Rather than learning completely unrelated methods, analysts learn variations of the same underlying framework.
    </p>

    <div class="table-wrap">

      <table>
<caption>Distribution and link function of three models</caption>

        <thead>
          <tr>
            <th scope="col">Model</th>
            <th scope="col">Distribution</th>
            <th scope="col">Link Function</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>Linear Regression</td>
            <td>Normal</td>
            <td>Identity</td>
          </tr>

          <tr>
            <td>Logistic Regression</td>
            <td>Binomial</td>
            <td>Logit</td>
          </tr>

          <tr>
            <td>Poisson Regression</td>
            <td>Poisson</td>
            <td>Log</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>Why This Matters</h2>

    <p>
      Without GLMs, analysts would need entirely separate theories for different outcome types.
    </p>

    <p>
      GLMs show that many commonly used statistical models are variations of the same basic idea.
    </p>

    <p>
      This creates a more coherent understanding of statistical modeling.
    </p>

    <h2>Choosing the Right GLM</h2>

    <p>
      Model choice depends largely on the outcome variable.
    </p>

    <div class="table-wrap">

      <table>
<caption>Outcomes and the common model for each</caption>

        <thead>
          <tr>
            <th scope="col">Outcome</th>
            <th scope="col">Common GLM</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>Continuous measurement</td>
            <td>Linear regression</td>
          </tr>

          <tr>
            <td>Yes/No outcome</td>
            <td>Logistic regression</td>
          </tr>

          <tr>
            <td>Count data, if the variance is close to the mean</td>
            <td>Poisson regression</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      Selecting an appropriate model begins with understanding the nature of the outcome.
    </p>

    <h2>GLMs Preserve Familiar Concepts</h2>

    <p>
      Despite their flexibility, GLMs still rely on familiar statistical ideas:
    </p>

    <ul class="bullets">

      <li>Predictors</li>

      <li>Coefficients</li>

      <li>Hypothesis testing</li>

      <li>Confidence intervals</li>

      <li>Model comparison</li>

    </ul>

    <p>
      The framework extends regression rather than replacing it.
    </p>

    <h2>GLMs in Practice</h2>

    <p>
      Generalized Linear Models are widely used throughout:
    </p>

    <ul class="bullets">

      <li>Medicine</li>

      <li>Public health</li>

      <li>Economics</li>

      <li>Social science</li>

      <li>Marketing</li>

      <li>Machine learning</li>

    </ul>

    <p>
      They form the foundation of many applied statistical analyses.
    </p>

    <div class="concept-box">

      <strong>Important perspective:</strong>

      <p>
        GLMs are powerful because they preserve the simplicity of regression while dramatically expanding the range of outcomes that can be modeled.
      </p>

    </div>

    <h2>The Bigger Picture</h2>

    <p>
      Generalized Linear Models provide a unifying framework that connects linear regression, logistic regression, Poisson regression, and many other techniques.
    </p>

    <p>
      By combining distributions, linear predictors, and link functions, GLMs allow analysts to model diverse types of data using a common conceptual structure.
    </p>

    <p>
      Understanding GLMs reveals the deeper connections between many statistical methods that initially appear unrelated.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        Generalized Linear Models extend regression ideas to different outcome types by combining an appropriate probability distribution, a linear predictor, and a link function. Many important statistical models are special cases of the GLM framework.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      One of the defining features of a GLM is the link function.
    </p>

    <p>Link functions connect expected outcomes to linear predictors and make it possible to model probabilities, counts, and other non-continuous outcomes.</p>

    <p>
      The next lesson explores link functions in greater detail and explains how they enable different types of generalized linear models.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>GLMs extend regression to many different outcome types</li>

        <li>Linear regression and logistic regression are both GLMs</li>

        <li>Every GLM contains a distribution, a linear predictor, and a link function</li>

        <li>Different outcomes require different probability distributions</li>

        <li>Link functions connect expected outcomes to linear predictors</li>

        <li>GLMs provide a unified framework for many statistical models</li>

        <li>Poisson regression assumes that the variance equals the mean; if counts vary more, its intervals are too narrow</li>

        <li>GLMs preserve familiar regression concepts while increasing flexibility</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/modeling/extensions/interpreting-logistic-coefficients/">
         ← Previous: Interpreting Logistic Coefficients
      </a>

      <a class="btn"
         href="/modeling/extensions/link-functions/">
         Next: Link Functions →
      </a>

    </div>

  </div>

</section>