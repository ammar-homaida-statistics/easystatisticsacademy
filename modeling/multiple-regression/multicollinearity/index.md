---
layout: default
title: Multicollinearity
seo_title: "Multicollinearity in Multiple Regression"
description: Learn what multicollinearity is, why highly correlated predictors can create problems in regression models, and how analysts identify and manage it.
permalink: /modeling/multiple-regression/multicollinearity/
sidebar: false
math: true
learning_resource: true
translation_pair: mr-multicollinearity
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_modeling_multiple_regression_lesson_v0";

  try {
  localStorage.setItem(KEY, JSON.stringify({
    url: "/modeling/multiple-regression/multicollinearity/",
    label: "Multicollinearity",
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
      <span class="badge">Multicollinearity</span>
    </div>

    <h1>Multi<wbr>collinearity</h1>
{% include lab-noscript.html %}
    <p><a href="/ar/modeling/multiple-regression/multicollinearity/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: التعددية الخطية</a></p>

    <p class="lead">
      Least squares needs only one thing from the predictors: no predictor may be an exact linear combination of the others.
    </p>

    <p class="lead">
      When predictors come close to such a combination, the model can still be fitted, but separating their individual effects becomes difficult. This problem is known as multicollinearity.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/modeling/multiple-regression/coefficients/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/modeling/multiple-regression/dummy-variables/">
         Next: Dummy Variables →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>What Is Multicollinearity?</h2>

    <p>
      Multicollinearity occurs when one predictor can be predicted well from the others by a linear equation. Two strongly correlated predictors are the simplest case, but three or more can be involved.
    </p>

    <p>
      As predictor overlap increases, the model has difficulty determining which variable is responsible for changes in the outcome.
    </p>

    <div class="concept-box">

      <strong>Main idea:</strong>

      <p>
        Multicollinearity occurs when predictors contain overlapping information, making individual coefficient estimates less stable and harder to interpret.
      </p>

    </div>

    <h2>A Simple Example</h2>

    <p>
      Suppose a model includes:
    </p>

    <ul class="bullets">

      <li>Height measured in inches</li>

      <li>Height measured in centimeters</li>

    </ul>

    <p>
      These variables contain essentially identical information.
    </p>

    <p>
      The regression model cannot determine how much of the effect should be assigned to each predictor. This is the extreme case, called perfect multicollinearity.
    </p>

    <h2>A More Realistic Example</h2>

    <p>
      Consider predicting salary using:
    </p>

    <ul class="bullets">

      <li>Age</li>

      <li>Years of work experience</li>

    </ul>

    <p>
      These predictors are often highly correlated because older individuals typically have more work experience.
    </p>

    <p>
      The overlap can create interpretation challenges.
    </p>

    <h2>Why Multicollinearity Happens</h2>

    <p>
      Multicollinearity is common because many real-world variables are naturally related.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">

      <li>Income and wealth</li>

      <li>Age and experience</li>

      <li>Advertising channels with shared budgets</li>

      <li>House size and number of bedrooms</li>

    </ul>

    <p>
      Strong relationships among predictors are often unavoidable.
    </p>

    <h2>The Core Problem</h2>

    <p>
      Regression estimates coefficients by separating the unique contribution of each predictor.
    </p>

    <p>
      When predictors overlap heavily, unique contributions become difficult to identify.
    </p>

    <p>
      The model begins to struggle with attribution.
    </p>

    <div class="concept-box">

      <strong>Key insight:</strong>

      <p>
        Multicollinearity does not make prediction impossible, but it makes coefficient interpretation more difficult.
      </p>

    </div>

    <h2>Effects on Coefficients</h2>

    <p>
      High multicollinearity can lead to:
    </p>

    <ul class="bullets">

      <li>Unstable coefficient estimates</li>

      <li>Unexpected coefficient signs</li>

      <li>Large standard errors</li>

      <li>Wide confidence intervals</li>

    </ul>

    <p>
      Small changes in the data may produce large changes in coefficient estimates.
    </p>

    <h2>Example of Instability</h2>

    <p>
      Imagine two predictors are nearly identical.
    </p>

    <p>
      The true coefficients stay the same, but their estimates vary from sample to sample. One sample may produce:
    </p>

    <div class="example-box">

      <p>
        b₁ = 10, b₂ = 2
      </p>
    </div>

    <p>
      Another sample may produce:
    </p>

    <div class="example-box">

      <p>
        b₁ = 4, b₂ = 8
      </p>
    </div>

    <p>
      Even though overall predictions remain similar, the individual coefficients change substantially.
    </p>

    <h2>Prediction vs Interpretation</h2>

    <p>
      One important distinction is that multicollinearity affects interpretation more than prediction.
    </p>

    <div class="table-wrap">

      <table>
<caption>Effects of multicollinearity on prediction and interpretation</caption>

        <thead>
          <tr>
            <th scope="col">Aspect</th>
            <th scope="col">Effect of Multicollinearity</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>Prediction Accuracy</td>
            <td>Often only mildly affected</td>
          </tr>

          <tr>
            <td>Coefficient Stability</td>
            <td>Can be severely affected</td>
          </tr>

          <tr>
            <td>Interpretability</td>
            <td>Often reduced</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      A model may predict well even when coefficient interpretations are unreliable.
    </p>

    <p>
      This holds only for new observations that follow the same pattern among the predictors. Take two standardized predictors with correlation 0.95. The standard error of the slope part of the prediction, b₁x₁ + b₂x₂, is 6.2 times as large at the point (1, −1) as at (1, 1), because the data contain almost no cases where one predictor is high and the other is low.
    </p>

    <h2>Perfect Multicollinearity</h2>

    <p>
      The most extreme case occurs when one predictor is an exact linear combination of the others, possibly of several at once.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">

      <li>Including height in both inches and centimeters</li>

      <li>Including total score and all score components simultaneously</li>

    </ul>

    <p>
      In such cases, the regression model cannot estimate unique coefficients.
    </p>

    <h2>Detecting Multicollinearity</h2>

    <p>
      Analysts often look for warning signs such as:
    </p>

    <ul class="bullets">

      <li>Strong correlations among predictors</li>

      <li>Unexpected coefficient signs</li>

      <li>Large standard errors</li>

      <li>Unstable coefficient estimates</li>

    </ul>

    <p>
      These clues suggest substantial overlap among predictors.
    </p>

    <p>
      Pairwise correlations can miss the problem. Suppose X₁, X₂ and X₃ are uncorrelated with variance 1, and X₄ = X₁ + X₂ + X₃ plus independent noise with variance 0.1. No correlation between two predictors exceeds 0.57. Yet the VIF, defined below, is 11 for X₁, X₂ and X₃ and 31 for X₄.
    </p>

    <h2>The Variance Inflation Factor (VIF)</h2>

    <section class="example-box" id="esa-vif-lab" aria-labelledby="esa-vif-title" style="min-width:0;overflow-wrap:anywhere">
      <h2 id="esa-vif-title">Interactive Multicollinearity and VIF Explorer</h2>
      <p>This is a <strong>theoretical two-predictor design</strong>, not a fitted dataset.
         Assume an intercept, 50 observations, centered predictor sum of squares
         Sxx₁ = 40, constant error variance σ² = 4, and predictor correlation ρ.
         Keep all quantities fixed except ρ.</p>
      <p>For these assumptions, VIF₁ = 1/(1 − ρ²), and the standard error of
         the OLS coefficient for predictor 1 is σ/√[Sxx₁(1 − ρ²)].
         This isolates the variance-inflation effect; it does not demonstrate
         improved or degraded out-of-sample predictions.</p>
      <label for="esa-vif-rho">Correlation between X₁ and X₂:
        <output id="esa-vif-correlation">0.00</output>
      </label>
      <input id="esa-vif-rho" type="range" min="-1" max="1" step="0.01" value="0"
             style="width:100%;max-width:540px;display:block;margin:0;box-sizing:border-box" aria-describedby="esa-vif-instructions">
      <p class="muted-mini" id="esa-vif-instructions">Use the left/right arrow keys to change correlation.
         Endpoints −1 and +1 represent perfect collinearity.</p>
      <svg id="esa-vif-figure" role="img" aria-label="Theoretical VIF versus predictor correlation"
           viewBox="0 0 500 220" style="max-width:590px;width:100%;height:auto;display:block">
        <line x1="45" y1="176" x2="470" y2="176" stroke="currentColor"></line>
        <line x1="45" y1="18" x2="45" y2="176" stroke="currentColor"></line>
        <text x="250" y="213" text-anchor="middle" fill="currentColor" font-size="13">Predictor correlation ρ (−1 to 1)</text>
        <text x="48" y="15" fill="currentColor" font-size="12">VIF (truncated at 20)</text>
        <text x="45" y="193" fill="currentColor" font-size="12">−1</text>
        <text x="257" y="193" fill="currentColor" font-size="12">0</text>
        <text x="470" y="193" text-anchor="end" fill="currentColor" font-size="12">1</text>
        <path id="esa-vif-curve" fill="none" stroke="#0d9488" stroke-width="2.4"></path>
        <line id="esa-vif-guide" x1="257.5" x2="257.5" y1="176" y2="168"
              stroke="#b45309" stroke-width="2" stroke-dasharray="4 3"></line>
        <circle id="esa-vif-dot" cx="257.5" cy="168" r="5" fill="#b45309"></circle>
      </svg>
      <div role="status" aria-live="polite" aria-atomic="true">
        <p>VIF₁ = <output id="esa-vif-value">1.0000</output>;
           model-based SE(β̂₁) = <output id="esa-vif-se">0.3162</output>.</p>
        <p>Without collinearity, SE = <output id="esa-vif-reference">0.3162</output>.
           SE inflation factor = <output id="esa-vif-factor">1.0000</output>.</p>
        <p>Normal-model illustrative 95% margin (1.96 × SE) =
           <output id="esa-vif-margin">0.6198</output>.</p>
        <p id="esa-vif-message">With uncorrelated predictors, VIF is one.</p>
      </div>
      <button type="button" class="btn btn-outline" id="esa-vif-reset">Reset correlation</button>
      <p class="muted-mini">At |ρ| = 1 the two-predictor design matrix loses rank, so the
         individual OLS coefficients are not uniquely estimable. For |ρ| &lt; 1,
         higher VIF means greater coefficient variance conditional on fixed σ²,
         Sxx₁ and the other design assumptions. A VIF cutoff is a diagnostic heuristic,
         not a universal test of model quality.</p>
    </section>
    <script>
    (() => {
      "use strict";
      const root=document.getElementById("esa-vif-lab");
      if(!root)return;
      const find=s=>root.querySelector("#esa-vif-"+s);
      const control=find("rho"),base=2/Math.sqrt(40);
      const px=r=>45+(r+1)*425/2;
      const py=v=>176-8*Math.min(19,Math.max(0,v-1));
      let curve="";
      for(let i=1;i<200;i++){
        const r=-1+i/100;
        curve+=(i===1?"M":" L")+px(r).toFixed(2)+" "+py(1/(1-r*r)).toFixed(2);
      }
      find("curve").setAttribute("d",curve);
      function render(){
        const rho=Number(control.value);
        const factor=1/Math.sqrt(1-rho*rho);
        const vif=factor*factor;
        const se=base*factor;
        const perfect=Math.abs(rho)===1;
        find("correlation").textContent=rho.toFixed(2);
        find("value").textContent=perfect?"undefined (rank deficient)":vif.toFixed(4);
        find("se").textContent=perfect?"undefined":se.toFixed(4);
        find("reference").textContent=base.toFixed(4);
        find("factor").textContent=perfect?"undefined":factor.toFixed(4);
        find("margin").textContent=perfect?"undefined":(1.96*se).toFixed(4);
        find("message").textContent=perfect?
          "Perfect collinearity: neither separate coefficient nor its OLS standard error is identifiable.":
          Math.abs(rho)<1e-10?"With uncorrelated predictors, VIF is one.":
          "For this fixed design, correlation inflates coefficient uncertainty. The normal-model margin is illustrative, not a fitted confidence interval.";
        const y=perfect?18:py(vif),x=px(rho);
        find("guide").setAttribute("x1",x);
        find("guide").setAttribute("x2",x);
        find("guide").setAttribute("y2",y);
        find("dot").setAttribute("cx",x);
        find("dot").setAttribute("cy",y);
        find("figure").setAttribute("aria-label","Theoretical two-predictor VIF curve. Correlation "+rho.toFixed(2)+
          ", VIF "+(perfect?"undefined at perfect collinearity":vif.toFixed(4))+
          "; values above 20 are clipped in the drawing.");
      }
      control.addEventListener("input",render);
      find("reset").addEventListener("click",()=>{control.value="0";render()});
      render();
    })();
    </script>


    <p>
      One of the most common diagnostic tools is the Variance Inflation Factor (VIF).
    </p>

    <p>
      For any number of predictors, regress \(X_j\) on all the other predictors and call the resulting R-squared \(R_j^2\). Then:
    </p>

    \[
\mathrm{VIF}_j=\frac{1}{1-R_j^2}
\]

    <p>
      VIF is the factor by which the variance of \(b_j\) is larger than it would be if \(X_j\) were uncorrelated with the other predictors. The standard error grows by the square root: a VIF of 9 triples it. With two predictors, \(R_j^2=\rho^2\), which gives the formula used in the explorer.
    </p>

    <p>
      Larger VIF values generally indicate stronger multicollinearity.
    </p>

    <h2>Managing Multicollinearity</h2>

    <p>
      Several approaches can reduce multicollinearity problems:
    </p>

    <ul class="bullets">

      <li>Remove redundant predictors</li>

      <li>Combine related variables</li>

      <li>Collect more data</li>

      <li>Use a shrinkage method such as ridge regression</li>

    </ul>

    <p>
      The best solution depends on the analytical objective. Dropping a predictor that belongs in the model trades variance for bias, so it is not a free repair.
    </p>

    <h2>Ridge Regression: Accepting a Little Bias</h2>

    <p>
      Ridge regression adds a positive constant k to the diagonal of X′X before solving for the coefficients (Hoerl and Kennard, 1970):
    </p>

    \[
b(k)=(X^\top X+kI)^{-1}X^\top y
\]

    <p>
      This shrinks the estimates, so they are biased, but their variance falls. Hoerl and Kennard showed that some k &gt; 0 always gives a smaller total mean squared error (MSE = variance + squared bias) than least squares. The catch is that the best k depends on the unknown coefficients and error variance.
    </p>

    <div class="concept-box" id="esa-ridge-lab" aria-labelledby="esa-ridge-title" style="min-width:0;overflow-wrap:anywhere">
      <h3 id="esa-ridge-title">Interactive Explorer: Ridge versus Least Squares</h3>
      <p>Two predictors with correlation ρ are centered and scaled to unit length, and y is centered. You choose the true coefficients, the error standard deviation σ and the ridge constant k. The table gives exact values. Its last row checks the MSE with 2,000 simulated samples.</p>
      <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
        <label style="flex:1 1 110px">Correlation ρ
          <input id="esa-ridge-rho" type="number" min="-0.99" max="0.99" step="0.01" value="0.95" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 110px">True β₁
          <input id="esa-ridge-b1" type="number" min="-10" max="10" step="0.5" value="3" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 110px">True β₂
          <input id="esa-ridge-b2" type="number" min="-10" max="10" step="0.5" value="2" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 110px">Error SD σ
          <input id="esa-ridge-sigma" type="number" min="0.1" max="5" step="0.1" value="1" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 110px">Seed
          <input id="esa-ridge-seed" type="number" min="1" max="999999" step="1" value="119" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 100%">Ridge constant k: <output id="esa-ridge-kvalue" for="esa-ridge-k">0.10</output>
          <input id="esa-ridge-k" type="range" min="0" max="1" step="0.01" value="0.1" style="display:block;width:100%;max-width:420px;margin:0;box-sizing:border-box"></label>
        <button type="button" class="btn" id="esa-ridge-new">New seed</button>
        <button type="button" class="btn btn-outline" id="esa-ridge-reset">Reset</button>
      </div>
      <p id="esa-ridge-status" role="status" aria-live="polite"></p>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Exact results for least squares and ridge">
        <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
          <caption>Bias and variance, summed over both coefficients</caption>
          <thead><tr><th scope="col">Quantity</th><th scope="col">Least squares</th><th scope="col">Ridge</th></tr></thead>
          <tbody id="esa-ridge-table"></tbody>
        </table>
      </div>
      <figure style="margin:0;max-width:420px">
        <svg id="esa-ridge-chart" viewBox="0 0 360 230" role="img" aria-label="Squared bias, total variance and mean squared error against k" style="width:100%;height:auto"></svg>
        <figcaption>Solid line: MSE. Dashed blue line: total variance. Dotted orange line: squared bias. The red dot marks your k and the green triangle the best k. Large values near k = 0 may be cut off at the top.</figcaption>
      </figure>
      <p><strong>Default settings</strong> (ρ = 0.95, β = (3, 2), σ = 1, k = 0.10): the MSE falls from 20.513 to 2.938. Variance drops from 20.513 to 2.686, at the price of a squared bias of 0.252. The best possible k is 0.367, with an MSE of 1.352.</p>
      <p><strong>Ridge can also be worse.</strong> Set β = (3, −3) and σ = 0.5, still with k = 0.10. The MSE rises from 5.128 to 8.672, because ridge shrinks most in exactly the direction where the true effect lies. The best k here is only about 0.014, with an MSE of 4.039.</p>
    </div>
    <script src="/js/ridge-lab.js" defer></script>

    <h3>Using Ridge in Practice</h3>

    <ul class="bullets">

      <li>Center and scale the predictors first. The penalty depends on their units.</li>

      <li>Choose k from the data, for example by cross-validation. An estimated k does not carry the guarantee above.</li>

      <li>Do not compute ordinary t-tests or confidence intervals from ridge estimates. They ignore the bias.</li>

      <li>Check how your software defines the penalty. For example, scikit-learn's Ridge does not standardize the predictors for you.</li>

    </ul>

    <p>
      <small>Reference: Hoerl, A. E., &amp; Kennard, R. W. (1970). Ridge regression: Biased estimation for nonorthogonal problems. <em>Technometrics</em>, 12(1), 55–67.</small>
    </p>

    <h2>When Multicollinearity Is Acceptable</h2>

    <p>
      Not every instance of multicollinearity requires correction.
    </p>

    <p>
      If prediction is the primary goal and new cases resemble the old ones, multicollinearity may be acceptable. It is also harmless when it involves only control variables whose coefficients you do not interpret.
    </p>

    <p>
      If coefficient interpretation is the primary goal, greater caution is required.
    </p>

    <h2>A Common Misconception</h2>

    <p>
      Many students assume multicollinearity invalidates a regression model.
    </p>

    <p>
      This is not necessarily true.
    </p>

    <p>
      The model may still provide useful predictions and insights.
    </p>

    <p>
      The key concern is whether coefficients can be interpreted reliably.
    </p>

    <div class="concept-box">

      <strong>Important distinction:</strong>

      <p>
        Multicollinearity mainly affects individual coefficients. Predictions suffer much less, as long as new observations keep the same relationships among the predictors.
      </p>

    </div>

    <h2>Multicollinearity and Adjusted Effects</h2>

    <p>
      Multiple regression attempts to estimate adjusted effects by separating the influence of different predictors.
    </p>

    <p>
      Multicollinearity makes this separation more difficult because predictors contain overlapping information.
    </p>

    <p>
      The greater the overlap, the harder it becomes to isolate individual effects.
    </p>

    <h2>The Bigger Picture</h2>

    <p>
      Multiple regression separates effects best when predictors contribute distinct information.
    </p>

    <p>
      When predictors become highly correlated, coefficient estimates become less stable and harder to interpret.
    </p>

    <p>
      Understanding multicollinearity helps analysts evaluate whether coefficient estimates can be trusted and interpreted meaningfully.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        Multicollinearity occurs when a predictor is nearly a linear combination of the others. It primarily affects coefficient stability and interpretation, making it difficult to determine the unique contribution of individual predictors.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      So far, all predictors have been numerical variables.
    </p>

    <p>
      However, many important predictors are categorical, such as gender, region, treatment group, or product type.
    </p>

    <p>
      The next lesson introduces dummy variables and explains how categorical information can be incorporated into regression models.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Multicollinearity occurs when a predictor is nearly a linear combination of the others</li>

        <li>Predictor overlap makes individual effects harder to isolate</li>

        <li>Multicollinearity can produce unstable coefficient estimates</li>

        <li>Large standard errors are a common symptom</li>

        <li>Perfect multicollinearity prevents coefficient estimation</li>

        <li>VIF detects overlap among several predictors that pairwise correlations can miss</li>

        <li>Prediction may remain accurate even when interpretation becomes difficult</li>

        <li>That accuracy is lost when new data break the pattern among the predictors</li>

        <li>Ridge regression accepts some bias in exchange for lower variance, but the best k is unknown in practice</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/modeling/multiple-regression/coefficients/">
         ← Previous: Coefficients
      </a>

      <a class="btn"
         href="/modeling/multiple-regression/dummy-variables/">
         Next: Dummy Variables →
      </a>

    </div>

  </div>

</section>