---
layout: default
title: Logistic Regression
description: Learn what logistic regression is, why it is used for binary outcomes, and how it extends regression ideas beyond continuous outcomes.
permalink: /modeling/extensions/logistic-regression/
sidebar: false
learning_resource: true
translation_pair: ext-logistic-regression
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_modeling_extensions_lesson_v0";

  try {
  localStorage.setItem(KEY, JSON.stringify({
    url: "/modeling/extensions/logistic-regression/",
    label: "Logistic Regression",
    ts: Date.now()
  }));
  } catch (_) {
    // Browser storage may be denied; keep the interactive lesson available.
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
      <span class="badge">Logistic Regression</span>
    </div>

    <h1>Logistic Regression</h1>
{% include lab-noscript.html %}
    <p><a href="/ar/modeling/extensions/logistic-regression/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: الانحدار اللوجستي</a></p>

    <p class="lead">
      Many important questions involve outcomes with only two possible categories.
    </p>

    <p class="lead">
      Examples include whether a customer makes a purchase, whether a patient survives treatment, or whether a loan defaults.
    </p>

    <p class="lead">
      Logistic regression extends regression modeling to handle these binary outcomes appropriately.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/modeling/extensions/why-extensions/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/modeling/extensions/probability-vs-logit/">
         Next: Probability vs Logit →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>What Is Logistic Regression?</h2>

    <p>
      Logistic regression is a statistical model used when the outcome variable has two possible categories.
    </p>

    <p>
      These categories are often coded as:
    </p>

    <ul class="bullets">

      <li>0 = No</li>

      <li>1 = Yes</li>

    </ul>

    <p>
      The model estimates the probability that an observation belongs to one of the categories.
    </p>

    <div class="concept-box">

      <strong>Main idea:</strong>

      <p>
        Logistic regression models the probability of a binary outcome using predictor variables.
      </p>

    </div>

    <h2>Why Not Use Linear Regression?</h2>

    <p>
      Suppose we want to predict whether a customer will make a purchase.
    </p>

    <p>
      A probability must always lie between 0 and 1.
    </p>

    <p>
      Ordinary linear regression does not guarantee this.
    </p>

    <p>
      It can produce impossible predictions such as:
    </p>

    <div class="example-box">

      <p>
        Probability = -0.15
      </p>

      <p>
        Probability = 1.27
      </p>

    </div>

    <p>
      Because these values are not valid probabilities, a different approach is needed.
    </p>

    <h2>Binary Outcomes Are Everywhere</h2>

    <p>
      Logistic regression is widely used because many real-world outcomes are binary.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">

      <li>Disease vs no disease</li>

      <li>Pass vs fail</li>

      <li>Click vs no click</li>

      <li>Default vs no default</li>

      <li>Purchase vs no purchase</li>

    </ul>

    <p>
      These situations naturally lead to probability modeling.
    </p>

    <h2>The Goal of Logistic Regression</h2>

    <p>
      Rather than predicting the outcome directly, logistic regression predicts:
    </p>

    <div class="example-box">

      <p>
        The probability that the outcome equals 1
      </p>
    </div>

    <p>
      This probability can then be used to classify observations or estimate risk.
    </p>

    <h2>A Probability-Based Model</h2>

    <p>
      Imagine predicting whether a student passes an exam.
    </p>

    <p>
      Instead of predicting:
    </p>

    <div class="example-box">

      <p>
        Pass = 0.82
      </p>
    </div>

    <p>
      the model predicts:
    </p>

    <div class="example-box">

      <p>
        Probability of passing = 82%
      </p>
    </div>

    <p>
      This interpretation is more meaningful for binary outcomes.
    </p>

    <div class="concept-box">

      <strong>Key insight:</strong>

      <p>
        Logistic regression focuses on probabilities rather than directly predicting category labels.
      </p>

    </div>

    <h2>The Logistic Curve</h2>

    <p>
      Logistic regression uses an S-shaped relationship known as the logistic curve.
    </p>

    <p>
      This curve has two important properties:
    </p>

    <ul class="bullets">

      <li>Predicted probabilities remain between 0 and 1</li>

      <li>Changes in predictors can have nonlinear effects on probability</li>

    </ul>

    <p>
      These properties make logistic regression suitable for probability modeling.
    </p>


    <!-- Interactive Logistic Regression Explorer -->
    <section id="esa-logistic-lab" class="example-box" aria-labelledby="esa-logistic-title">
      <h2 id="esa-logistic-title">Interactive Logistic Regression Explorer</h2>
      <p>Adjust a hypothetical binary-response model. Coefficients are teaching examples, not estimates from observations.</p>
      \[
      \eta=\beta_0+\beta_1x
      \]
      \[
      p(x)=\frac{1}{1+\exp(-\eta)}
      \]
      \[
      \mathrm{odds}(x)=\exp(\eta)
      \]
      <div class="esa-logistic-controls">
        <label>Intercept β₀ <input id="esa-logistic-b0" type="number" min="-10" max="10" step="0.1" value="-2"></label>
        <label>Slope β₁ <input id="esa-logistic-b1" type="number" min="-10" max="10" step="0.1" value="1"></label>
        <label>Predictor x <input id="esa-logistic-x" type="number" min="-8" max="8" step="0.5" value="2"></label>
        <label>Classification threshold <input id="esa-logistic-threshold" type="number" min="0" max="1" step="0.05" value="0.5"></label>
      </div>
      <p id="esa-logistic-error" role="alert" hidden></p>
      <svg id="esa-logistic-chart" viewBox="0 0 440 255" width="440" height="255" role="img"
           aria-label="Logistic probability curve, selected predictor and classification threshold">
        <line x1="44" y1="210" x2="414" y2="210" stroke="currentColor"></line>
        <line x1="44" y1="20" x2="44" y2="210" stroke="currentColor"></line>
        <text x="15" y="25" font-size="12" fill="currentColor">p</text>
        <text x="414" y="240" font-size="12" text-anchor="end" fill="currentColor">x</text>
        <text x="44" y="229" font-size="11" fill="currentColor">−8</text>
        <text x="229" y="229" font-size="11" text-anchor="middle" fill="currentColor">0</text>
        <text x="414" y="229" font-size="11" text-anchor="end" fill="currentColor">8</text>
        <path id="esa-logistic-curve" stroke="#0d9488" stroke-width="2.5" fill="none"></path>
        <line id="esa-logistic-threshold-line" x1="44" x2="414" stroke="#64748b" stroke-dasharray="6 4"></line>
        <line id="esa-logistic-selected-line" stroke="#0d9488" stroke-dasharray="3 4"></line>
        <circle id="esa-logistic-selected-dot" r="5" fill="#0d9488"></circle>
      </svg>
      <p class="muted-mini">Teal: probability and selected predictor. Horizontal dashed line: threshold used to convert a probability to a classification.</p>
      <div role="status" aria-live="polite" aria-atomic="true">
        <p>Log-odds η: <output id="esa-logistic-eta">0.000000</output>;
          predicted probability p: <output id="esa-logistic-prob">0.500000</output>.</p>
        <p>Odds: <output id="esa-logistic-odds">1.000000</output>;
          odds ratio per one-unit increase in x: <output id="esa-logistic-or">2.718282</output>.</p>
        <p>Threshold classification: <strong><output id="esa-logistic-class">1 (positive)</output></strong>.</p>
      </div>
      <button type="button" class="btn btn-outline" id="esa-logistic-reset">Reset logistic example</button>
      <p class="muted-mini">Odds ratios describe multiplicative changes in odds, not changes in risk or probability. This threshold is illustrative; it has not been optimized. Associations are not automatically causal.</p>
    </section>
    <style>
      #esa-logistic-lab{max-width:100%;min-width:0;box-sizing:border-box;overflow-wrap:anywhere}
      #esa-logistic-lab .esa-logistic-controls{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,150px),1fr));gap:12px;margin:14px 0}
      #esa-logistic-lab label{display:flex;flex-direction:column;min-width:0;gap:6px;font-weight:600}
      #esa-logistic-lab input{box-sizing:border-box;width:100%;max-width:100%;min-width:0;padding:8px;font:inherit}
      #esa-logistic-lab svg{display:block;max-width:540px;width:100%;height:auto;margin:12px auto}
      #esa-logistic-lab mjx-container[display="true"]{max-width:100%;overflow-x:auto;overflow-y:hidden}
      #esa-logistic-lab [hidden]{display:none!important}
      #esa-logistic-lab p{margin:11px 0}
    </style>
    <script src="/js/logistic-curve-lab.js" defer></script>

    <h2>Probabilities Change Gradually</h2>

    <p>
      As predictor values increase, predicted probabilities typically move smoothly between:
    </p>

    <ul class="bullets">

      <li>Near 0</li>

      <li>Near 1</li>

    </ul>

    <p>
      The transition occurs gradually rather than abruptly.
    </p>

    <h2>Inputs and Outputs</h2>

    <p>
      Logistic regression uses predictor variables in much the same way as ordinary regression.
    </p>

    <p>
      Inputs might include:
    </p>

    <ul class="bullets">

      <li>Age</li>

      <li>Income</li>

      <li>Education</li>

      <li>Study hours</li>

    </ul>

    <p>
      The output is a probability rather than a continuous numerical prediction.
    </p>

    <h2>A Medical Example</h2>

    <p>
      Researchers may wish to predict whether a patient develops a disease.
    </p>

    <p>
      Predictors might include:
    </p>

    <ul class="bullets">

      <li>Age</li>

      <li>Blood pressure</li>

      <li>Smoking status</li>

      <li>Body mass index</li>

    </ul>

    <p>
      Logistic regression estimates the probability of disease for each patient.
    </p>

    <h2>A Business Example</h2>

    <p>
      A company may wish to predict whether a customer will purchase a product.
    </p>

    <p>
      Predictors might include:
    </p>

    <ul class="bullets">

      <li>Previous purchases</li>

      <li>Website activity</li>

      <li>Customer demographics</li>

      <li>Marketing exposure</li>

    </ul>

    <p>
      The model produces a purchase probability for each customer.
    </p>

    <h2>How Predictions Become Decisions</h2>

    <p>
      Predicted probabilities can be converted into classifications.
    </p>

    <p>
      For example:
    </p>

    <div class="table-wrap">

      <table>
<caption>Predicted probabilities and possible classifications</caption>

        <thead>
          <tr>
            <th scope="col">Predicted Probability</th>
            <th scope="col">Classification</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>0.90</td>
            <td>Likely Yes</td>
          </tr>

          <tr>
            <td>0.70</td>
            <td>Likely Yes</td>
          </tr>

          <tr>
            <td>0.45</td>
            <td>Likely No</td>
          </tr>

          <tr>
            <td>0.10</td>
            <td>Likely No</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      Classification rules are often based on probability thresholds.
    </p>

    <h2>Logistic Regression Still Uses Predictors and Coefficients</h2>

    <p>
      Despite being designed for binary outcomes, logistic regression retains many familiar regression concepts.
    </p>

    <ul class="bullets">

      <li>Predictors</li>

      <li>Coefficients</li>

      <li>Model fitting</li>

      <li>Prediction</li>

      <li>Inference</li>

    </ul>

    <p>
      This makes it a natural extension of ordinary regression.
    </p>

    <h2>How the Model Is Fitted</h2>

    <p>Least squares does not carry over directly. Each observed outcome is 0 or 1, and the logit of 0 or 1 is infinite, so there are no observed logits to draw a line through. Logistic regression uses <strong>maximum likelihood</strong> instead: it chooses the coefficients under which the observed outcomes are most probable.</p>

    <p>Take ten students who studied from 1 to 10 hours. Those with 4, 6, 8, 9 and 10 hours passed. For any curve, a student who passed contributes log(p) and a student who failed contributes log(1 − p). The sum over independent observations is the log-likelihood:</p>

    \[
    \ell(\beta_0,\beta_1)=\sum_i\left[y_i\log p_i+(1-y_i)\log(1-p_i)\right]
    \]

    <p>It is never above 0, and larger is better. Three curves for these students:</p>

    <div class="table-wrap" tabindex="0" role="region" aria-label="Log-likelihood of three curves for the ten students">
      <table style="display:table;min-width:0;white-space:normal">
        <caption>Log-likelihood of three curves for the ten students</caption>
        <thead><tr><th scope="col">Curve</th><th scope="col">β₀</th><th scope="col">β₁</th><th scope="col">Log-likelihood</th></tr></thead>
        <tbody>
          <tr><th scope="row">p = 0.5 for all</th><td>0</td><td>0</td><td>−6.931</td></tr>
          <tr><th scope="row">A guess</th><td>−2</td><td>0.5</td><td>−4.925</td></tr>
          <tr><th scope="row">Fitted</th><td>−3.722</td><td>0.677</td><td>−4.335</td></tr>
        </tbody>
      </table>
    </div>

    <p>No other intercept and slope give these data a higher log-likelihood than the fitted pair. Unlike least squares in linear regression, there is no general formula for the solution, so software finds it step by step. The fitted odds ratio is exp(0.677) = 1.97 per hour, but the standard error of the slope is 0.398, so ten students leave a lot of uncertainty.</p>

    <h3>When No Finite Estimate Exists</h3>

    <p>Suppose instead that everyone with 5 hours or less failed and everyone with 6 or more passed. One cut point then separates the two groups perfectly. A steeper curve through 5.5 hours always fits better:</p>

    <div class="table-wrap" tabindex="0" role="region" aria-label="Log-likelihood for steeper curves when the groups are separated">
      <table style="display:table;min-width:0;white-space:normal">
        <caption>Log-likelihood for steeper curves when the groups are separated</caption>
        <thead><tr><th scope="col">Slope β₁</th><th scope="col">Log-likelihood</th></tr></thead>
        <tbody>
          <tr><th scope="row">1</th><td>−1.590</td></tr>
          <tr><th scope="row">2</th><td>−0.739</td></tr>
          <tr><th scope="row">5</th><td>−0.159</td></tr>
          <tr><th scope="row">10</th><td>−0.013</td></tr>
        </tbody>
      </table>
    </div>

    <p>The log-likelihood approaches 0 but never reaches it, so the maximum likelihood estimate does not exist. This is called <strong>complete separation</strong> (Albert and Anderson, 1984, Biometrika 71, 1–10). A very large coefficient with a huge standard error is a typical sign of it. Some software adds a penalty by default and then reports finite values. For example, LogisticRegression in scikit-learn does this, so its default estimates are not maximum likelihood estimates.</p>

    <div class="concept-box" id="esa-fit-lab" aria-labelledby="esa-fit-title" style="min-width:0;overflow-wrap:anywhere">
      <h3 id="esa-fit-title">Interactive Explorer: Find the Maximum</h3>
      <p>Move the intercept and the slope to raise the log-likelihood of your curve, then compare it with the fitted one. You can also change who passed.</p>
      <fieldset style="min-width:0;border:1px solid var(--border-strong);border-radius:9px;padding:12px;margin:0 0 1rem">
        <legend>Students who passed, by hours studied</legend>
        <div style="display:flex;flex-wrap:wrap;gap:.5rem 1rem">
          <label style="white-space:nowrap"><input type="checkbox" id="esa-fit-y1"> 1 h</label>
          <label style="white-space:nowrap"><input type="checkbox" id="esa-fit-y2"> 2 h</label>
          <label style="white-space:nowrap"><input type="checkbox" id="esa-fit-y3"> 3 h</label>
          <label style="white-space:nowrap"><input type="checkbox" id="esa-fit-y4" checked> 4 h</label>
          <label style="white-space:nowrap"><input type="checkbox" id="esa-fit-y5"> 5 h</label>
          <label style="white-space:nowrap"><input type="checkbox" id="esa-fit-y6" checked> 6 h</label>
          <label style="white-space:nowrap"><input type="checkbox" id="esa-fit-y7"> 7 h</label>
          <label style="white-space:nowrap"><input type="checkbox" id="esa-fit-y8" checked> 8 h</label>
          <label style="white-space:nowrap"><input type="checkbox" id="esa-fit-y9" checked> 9 h</label>
          <label style="white-space:nowrap"><input type="checkbox" id="esa-fit-y10" checked> 10 h</label>
        </div>
      </fieldset>
      <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
        <label style="flex:1 1 130px">Your intercept
          <input id="esa-fit-b0" type="number" min="-100" max="100" step="0.1" value="-2" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 130px">Your slope
          <input id="esa-fit-b1" type="number" min="-20" max="20" step="0.05" value="0.5" style="width:100%;max-width:130px"></label>
        <button type="button" class="btn" id="esa-fit-use">Use the fitted values</button>
        <button type="button" class="btn btn-outline" id="esa-fit-separate">Separate the groups</button>
        <button type="button" class="btn btn-outline" id="esa-fit-reset">Reset</button>
      </div>
      <p id="esa-fit-status" role="status" aria-live="polite"></p>
      <figure style="margin:0;max-width:420px">
        <svg id="esa-fit-chart" viewBox="0 0 360 230" role="img" aria-label="The ten outcomes, your curve and the fitted curve" style="width:100%;height:auto"></svg>
        <figcaption>Filled dots: passed. Open dots: failed. Dashed orange: your curve. Solid teal: fitted curve.</figcaption>
      </figure>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Your curve and the fitted curve">
        <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
          <caption>Your curve against the fitted curve</caption>
          <thead><tr><th scope="col">Quantity</th><th scope="col">Yours</th><th scope="col">Fitted</th></tr></thead>
          <tbody id="esa-fit-table"></tbody>
        </table>
      </div>
      <p><strong>Try this:</strong></p>
      <ul class="bullets">
        <li>Press Separate the groups, then change the intercept to −11 and the slope to 2. The log-likelihood rises, and it keeps rising for steeper curves.</li>
        <li>Press Reset and swap the result of one student. A single student can change the fitted slope a lot, because ten outcomes carry little information.</li>
      </ul>
    </div>
    <script src="/js/logistic-fit-lab.js" defer></script>

    <h2>Common Applications</h2>

    <p>
      Logistic regression is used extensively in:
    </p>

    <ul class="bullets">

      <li>Medicine</li>

      <li>Public health</li>

      <li>Finance</li>

      <li>Marketing</li>

      <li>Social science</li>

      <li>Machine learning</li>

    </ul>

    <p>
      It remains one of the most widely used classification models.
    </p>

    <div class="concept-box">

      <strong>Important perspective:</strong>

      <p>
        Logistic regression is often the first model analysts consider when dealing with binary outcomes because it combines interpretability with strong predictive performance.
      </p>

    </div>

    <h2>The Bigger Picture</h2>

    <p>
      Logistic regression extends the core ideas of regression to situations where outcomes have only two categories.
    </p>

    <p>
      By modeling probabilities rather than continuous outcomes, it solves a problem that ordinary linear regression cannot handle effectively.
    </p>

    <p>
      This makes it one of the most important and widely applied extensions in modern statistics.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        Logistic regression is a regression-based method for modeling binary outcomes. It predicts probabilities that remain between 0 and 1 and provides a principled way to analyze yes/no, success/failure, and similar outcomes.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      Logistic regression predicts probabilities, but the model itself is built around a transformed quantity called the logit.
    </p>

    <p>
      Understanding the distinction between probability and logit is essential for interpreting logistic regression coefficients.
    </p>

    <p>
      The next lesson introduces the relationship between probabilities and logits and explains why this transformation is used.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Logistic regression is designed for binary outcomes</li>

        <li>It predicts probabilities rather than continuous outcomes</li>

        <li>Predicted probabilities always remain between 0 and 1</li>

        <li>It solves problems that linear regression cannot handle properly</li>

        <li>Binary outcomes are common in many real-world applications</li>

        <li>Probabilities can be converted into classifications</li>

        <li>Logistic regression retains many familiar regression concepts</li>

        <li>The coefficients are estimated by maximum likelihood, not by least squares on logits</li>

        <li>If one cut point separates the two outcomes perfectly, no finite maximum likelihood estimate exists</li>

        <li>It is one of the most widely used statistical modeling techniques</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/modeling/extensions/why-extensions/">
         ← Previous: Why Extensions?
      </a>

      <a class="btn"
         href="/modeling/extensions/probability-vs-logit/">
         Next: Probability vs Logit →
      </a>

    </div>

  </div>

</section>