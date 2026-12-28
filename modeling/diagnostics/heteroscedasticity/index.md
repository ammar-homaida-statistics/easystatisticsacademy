---
layout: default
title: Diagnosing Heteroscedasticity
description: Learn how to identify heteroscedasticity in regression models, understand its consequences, and explore common approaches for addressing it.
permalink: /modeling/diagnostics/heteroscedasticity/
sidebar: false
learning_resource: true
translation_pair: diagnosing-heteroscedasticity
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_modeling_diagnostics_lesson_v0";

  try {
  localStorage.setItem(KEY, JSON.stringify({
    url: "/modeling/diagnostics/heteroscedasticity/",
    label: "Diagnosing Heteroscedasticity",
    ts: Date.now()
  }));
  } catch (_) {
    // Lesson navigation works when browser storage is unavailable.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Modeling</span>
      <span class="badge">Block 5</span>
      <span class="badge">Diagnostics</span>
      <span class="badge">Heteroscedasticity</span>
    </div>

    <h1>Diagnosing Hetero<wbr>scedasticity</h1>
    {% include lab-noscript.html %}

    <p><a href="/ar/modeling/diagnostics/heteroscedasticity/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: تشخيص عدم تجانس التباين</a></p>

    <p class="lead">
      A key regression assumption is that the errors have the same variance for all values of the predictors.
    </p>

    <p class="lead">
      When residual spread changes systematically, the model may still fit the data reasonably well, but statistical inference can become unreliable.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/modeling/diagnostics/nonlinearity/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/modeling/diagnostics/outliers/">
         Next: Outliers →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>What Is Heteroscedasticity?</h2>

    <p>
      Heteroscedasticity occurs when the variance of the errors changes with the predictors or with the mean of the outcome.
    </p>

    <p>
      The errors cannot be observed, so we look for the change in the residuals: their spread becomes wider or narrower in certain regions of the data. Small differences are normal. Even with constant error variance, a residual has the variance σ²(1 − h), which is smaller for cases with high leverage h.
    </p>

    <div class="concept-box">

      <strong>Main idea:</strong>

      <p>
        Heteroscedasticity means that the error variance is not constant. The spread of the residuals is the evidence, not the definition.
      </p>

    </div>

    <h2>Homoscedasticity vs Heteroscedasticity</h2>

    <p>
      Regression ideally assumes homoscedasticity.
    </p>

    <p>
      Under homoscedasticity:
    </p>

    <ul class="bullets">

      <li>Residual spread remains relatively constant</li>

      <li>Prediction errors have similar variability throughout the model range</li>

    </ul>

    <p>
      Under heteroscedasticity:
    </p>

    <ul class="bullets">

      <li>Residual spread changes systematically</li>

      <li>Some regions exhibit much greater variability than others</li>

    </ul>

    <h2>Why It Matters</h2>

    <p>
      Heteroscedasticity primarily affects uncertainty estimates.
    </p>

    <p>
      It can distort:
    </p>

    <ul class="bullets">

      <li>Standard errors</li>

      <li>Confidence intervals</li>

      <li>P-values</li>

      <li>Hypothesis tests</li>

    </ul>

    <p>
      Coefficient estimates themselves often remain reasonable.
    </p>

    <p>
      The larger concern is whether the reported uncertainty can be trusted.
    </p>

    <div class="concept-box">

      <strong>Key insight:</strong>

      <p>
        Heteroscedasticity often affects inference more than coefficient estimation.
      </p>

    </div>

    <h2>A Practical Example</h2>

    <p>
      Suppose we predict annual spending using income.
    </p>

    <p>
      Lower-income households may exhibit relatively similar spending patterns.
    </p>

    <p>
      Higher-income households may vary dramatically in spending behavior.
    </p>

    <p>
      As income increases, residual variability increases as well.
    </p>

    <p>
      This is a classic example of heteroscedasticity.
    </p>

    <h2>Residual Plots Reveal the Problem</h2>

    <p>
      The primary diagnostic tool for detecting heteroscedasticity is the residual plot.
    </p>

    <p>
      Analysts examine whether residual spread remains approximately constant across fitted values.
    </p>

    <p>
      Visible changes in spread are warning signs.
    </p>

    <h2>The Funnel Pattern</h2>

    <p>
      One of the most recognizable diagnostic patterns is the funnel shape.
    </p>

    <p>
      Residuals may:
    </p>

    <ul class="bullets">

      <li>Start tightly clustered</li>

      <li>Spread outward as fitted values increase</li>

    </ul>

    <p>
      Or the opposite pattern may occur.
    </p>

    <p>
      Both indicate changing variance.
    </p>

    <h2>Example of a Funnel Pattern</h2>

    <p>
      The plot shows the residuals of a straight-line fit to 60 simulated observations whose error standard deviation grows with x.
    </p>

    <figure style="margin:1rem 0;max-width:420px">
        <svg viewBox="0 0 360 230" role="img" id="esa-funnel-figure" aria-label="Residuals against fitted values: the spread is narrow at low fitted values and wide at high fitted values" style="width:100%;height:auto">
        <line x1="42" y1="10" x2="42" y2="192" stroke="currentColor" stroke-opacity=".4"/>
        <line x1="42" y1="101.0" x2="350" y2="101.0" stroke="currentColor" stroke-dasharray="5 4" stroke-opacity=".7"/>
        <text x="38" y="14.0" text-anchor="end" font-size="12" fill="currentColor">5.6</text>
        <text x="38" y="105.0" text-anchor="end" font-size="12" fill="currentColor">0.0</text>
        <text x="38" y="196.0" text-anchor="end" font-size="12" fill="currentColor">−5.6</text>
        <text x="42.0" y="207" text-anchor="start" font-size="12" fill="currentColor">2.1</text>
        <text x="350.0" y="207" text-anchor="end" font-size="12" fill="currentColor">7.6</text>
        <text x="196" y="225" text-anchor="middle" font-size="12" fill="currentColor">fitted value</text>
        <text x="11" y="101" text-anchor="middle" font-size="12" fill="currentColor" transform="rotate(-90 11 101)">residual</text>
        <g fill="#2563eb" fill-opacity=".65"><circle cx="178.8" cy="103.5" r="2.8"/><circle cx="196.5" cy="94.3" r="2.8"/><circle cx="285.0" cy="111.9" r="2.8"/><circle cx="297.3" cy="87.7" r="2.8"/><circle cx="190.7" cy="37.3" r="2.8"/><circle cx="197.5" cy="106.6" r="2.8"/><circle cx="293.8" cy="97.1" r="2.8"/><circle cx="340.1" cy="147.5" r="2.8"/><circle cx="237.4" cy="134.6" r="2.8"/><circle cx="82.8" cy="107.9" r="2.8"/><circle cx="190.2" cy="96.9" r="2.8"/><circle cx="341.2" cy="52.9" r="2.8"/><circle cx="205.6" cy="122.6" r="2.8"/><circle cx="220.1" cy="95.7" r="2.8"/><circle cx="60.0" cy="105.8" r="2.8"/><circle cx="204.8" cy="45.5" r="2.8"/><circle cx="154.7" cy="130.9" r="2.8"/><circle cx="314.8" cy="27.6" r="2.8"/><circle cx="142.8" cy="127.7" r="2.8"/><circle cx="72.6" cy="99.4" r="2.8"/><circle cx="83.7" cy="103.9" r="2.8"/><circle cx="334.4" cy="117.3" r="2.8"/><circle cx="277.3" cy="109.6" r="2.8"/><circle cx="348.5" cy="183.5" r="2.8"/><circle cx="346.1" cy="144.3" r="2.8"/><circle cx="181.6" cy="74.7" r="2.8"/><circle cx="51.6" cy="105.4" r="2.8"/><circle cx="228.5" cy="69.1" r="2.8"/><circle cx="341.7" cy="14.3" r="2.8"/><circle cx="295.2" cy="88.8" r="2.8"/><circle cx="77.9" cy="107.2" r="2.8"/><circle cx="145.7" cy="93.2" r="2.8"/><circle cx="93.9" cy="104.2" r="2.8"/><circle cx="248.7" cy="59.6" r="2.8"/><circle cx="199.9" cy="125.5" r="2.8"/><circle cx="81.2" cy="84.5" r="2.8"/><circle cx="277.1" cy="93.2" r="2.8"/><circle cx="127.5" cy="84.1" r="2.8"/><circle cx="64.9" cy="100.9" r="2.8"/><circle cx="243.4" cy="78.7" r="2.8"/><circle cx="110.1" cy="141.5" r="2.8"/><circle cx="172.0" cy="108.0" r="2.8"/><circle cx="42.0" cy="103.2" r="2.8"/><circle cx="136.4" cy="94.4" r="2.8"/><circle cx="227.7" cy="72.3" r="2.8"/><circle cx="315.6" cy="67.0" r="2.8"/><circle cx="61.8" cy="97.6" r="2.8"/><circle cx="106.5" cy="107.6" r="2.8"/><circle cx="307.5" cy="165.0" r="2.8"/><circle cx="350.0" cy="143.6" r="2.8"/><circle cx="202.3" cy="94.1" r="2.8"/><circle cx="279.8" cy="126.6" r="2.8"/><circle cx="64.3" cy="114.2" r="2.8"/><circle cx="285.9" cy="130.4" r="2.8"/><circle cx="300.4" cy="105.7" r="2.8"/><circle cx="46.6" cy="104.3" r="2.8"/><circle cx="135.9" cy="113.0" r="2.8"/><circle cx="70.5" cy="99.2" r="2.8"/><circle cx="216.6" cy="94.3" r="2.8"/><circle cx="53.2" cy="102.5" r="2.8"/></g></svg>
      <figcaption>Simulated funnel. In the lowest fifth of the fitted values the residual SD is 0.44; in the highest fifth it is 3.41. These are the data of the funnel scenario (seed 114) in the <a href="/modeling/diagnostics/residual-plots/">Residual Plots</a> explorer.</figcaption>
    </figure>

    <p>
      The increasing spread indicates that residual variability grows as predictions become larger.
    </p>

    <h2>Other Signs of Heteroscedasticity</h2>

    <p>
      Residual plots may reveal several patterns:
    </p>

    <ul class="bullets">

      <li>Funnels</li>

      <li>Fans</li>

      <li>Expanding residual clouds</li>

      <li>Contracting residual clouds</li>

      <li>Distinct groups with different variances</li>

    </ul>

    <p>
      Any systematic change in residual spread deserves attention.
    </p>

    <h2>Why Residual Spread Changes</h2>

    <p>
      Several factors can create heteroscedasticity:
    </p>

    <ul class="bullets">

      <li>Natural growth in variability</li>

      <li>Missing predictors</li>

      <li>Measurement differences</li>

      <li>Incorrect model form</li>

      <li>Population heterogeneity</li>

    </ul>

    <p>
      Understanding the source often helps identify the best solution.
    </p>

    <h2>Heteroscedasticity and Prediction</h2>

    <p>
      A model with heteroscedasticity may still produce useful predictions.
    </p>

    <p>
      However, prediction intervals may become inaccurate if changing variance is ignored.
    </p>

    <p>
      Regions with greater variability naturally involve greater uncertainty.
    </p>

    <h2>Formal Statistical Tests</h2>

    <p>
      Analysts sometimes supplement visual diagnostics with formal tests.
    </p>

    <p>
      Common examples include:
    </p>

    <ul class="bullets">

      <li>Breusch–Pagan test</li>

      <li>White test</li>

      <li>Goldfeld–Quandt test</li>

    </ul>

    <p>
      These tests provide statistical evidence regarding changing variance.
    </p>

    <h2>Visual Diagnostics Remain Important</h2>

    <p>
      Formal tests can be useful, but visual inspection remains essential.
    </p>

    <p>
      Large samples may flag tiny violations that are practically irrelevant.
    </p>

    <p>
      Residual plots help analysts evaluate practical importance rather than statistical significance alone.
    </p>

    <div class="concept-box">

      <strong>Important perspective:</strong>

      <p>
        Diagnostics should focus on whether heteroscedasticity meaningfully affects conclusions, not merely whether it exists.
      </p>

    </div>

    <h2>How Analysts Respond</h2>

    <p>
      When heteroscedasticity is detected, several options are available:
    </p>

    <ul class="bullets">

      <li>Transform variables</li>

      <li>Use weighted regression</li>

      <li>Apply robust standard errors</li>

      <li>Modify the model structure</li>

    </ul>

    <p>
      The appropriate response depends on the cause and severity of the problem.
    </p>

    <h2>Robust Standard Errors</h2>

    <p>
      A common solution is to use heteroscedasticity-robust standard errors.
    </p>

    <p>
      These methods leave coefficient estimates unchanged while improving uncertainty estimates.
    </p>

    <p>
      They are widely used in applied research.
    </p>

    <p>
      For the slope of a simple regression, write \(d_i=x_i-\bar x\), \(S_{xx}=\sum d_i^2\), and let \(e_i\) be the residuals and \(h_i\) the <a href="/modeling/diagnostics/leverage/">leverages</a>. The classical formula uses one common error variance \(s^2\):
    </p>

    \[
\mathrm{SE_{classical}} = \sqrt{s^2/S_{xx}}
\]

    <p>
      The robust formulas let each observation contribute its own squared residual:
    </p>

    \[
\mathrm{SE_{HC0}} = \frac{\sqrt{\sum d_i^2 e_i^2}}{S_{xx}}
\]

    \[
\mathrm{SE_{HC3}} = \frac{\sqrt{\sum d_i^2 e_i^2 / (1-h_i)^2}}{S_{xx}}
\]

    <p>
      HC0 is White's original estimator. It is justified in large samples, but it tends to be too small in small ones, because least squares pulls the line toward high-leverage points and shrinks their residuals. HC3 compensates by dividing each residual by \(1-h_i\). From their simulations, Long and Ervin (2000) recommend HC3 when n is 250 or less.
    </p>

    <p>
      In R, <code>sandwich::vcovHC(fit)</code> uses HC3 by default, whereas Stata's robust option uses HC1, which is HC0 with a degrees-of-freedom correction. State which version you report.
    </p>

    <!-- ROBUST STANDARD ERROR EXPLORER -->
    <div class="concept-box" id="esa-rse-lab" aria-labelledby="esa-rse-title" style="min-width:0;overflow-wrap:anywhere">
      <h3 id="esa-rse-title">Interactive Explorer: Classical and Robust Standard Errors</h3>
      <p>The explorer simulates 2,000 samples from the line y = 1 + 0.5x with normal errors whose SD depends on x. It fits each sample by least squares and builds three 95% confidence intervals for the slope: b₁ ± t × SE, with the classical, HC0 or HC3 standard error and n − 2 degrees of freedom. A good method covers the true slope 0.5 in about 95% of samples. The x values stay fixed, so the true SD of the slope is known exactly.</p>
      <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
        <label style="flex:1 1 180px">Error SD
          <select id="esa-rse-pattern" style="width:100%;max-width:260px">
            <option value="constant">Constant: 1</option>
            <option value="funnel">Funnel: grows with x</option>
            <option value="ends" selected>Largest at both ends of x</option>
            <option value="middle">Largest in the middle of x</option>
          </select></label>
        <label style="flex:1 1 180px">Values of x
          <select id="esa-rse-design" style="width:100%;max-width:260px">
            <option value="even" selected>Evenly spaced</option>
            <option value="skewed">Skewed (a few large x)</option>
          </select></label>
        <label style="flex:1 1 110px">Sample size n
          <input id="esa-rse-n" type="number" min="10" max="300" step="1" value="50" dir="ltr" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 110px">Seed
          <input id="esa-rse-seed" type="number" min="1" max="999999" step="1" value="117" dir="ltr" style="width:100%;max-width:130px"></label>
        <button type="button" class="btn" id="esa-rse-run">Calculate</button>
        <button type="button" class="btn btn-outline" id="esa-rse-new">New seed</button>
        <button type="button" class="btn btn-outline" id="esa-rse-reset">Reset</button>
      </div>
      <p id="esa-rse-status" role="status" aria-live="polite"></p>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Simulation results for the three standard errors">
        <table style="min-width:400px;width:100%">
          <caption>2,000 simulated samples</caption>
          <thead><tr><th scope="col">Standard error</th><th scope="col">Average</th><th scope="col">Average ÷ true SD</th><th scope="col">95% CI coverage</th></tr></thead>
          <tbody id="esa-rse-sim" dir="ltr"></tbody>
        </table>
      </div>
      <figure style="margin:0;max-width:420px">
        <svg id="esa-rse-chart" viewBox="0 0 360 220" role="img" aria-label="First simulated sample and its fitted line" dir="ltr" style="width:100%;height:auto"></svg>
        <figcaption>The first of the 2,000 samples with its least-squares line.</figcaption>
      </figure>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Results for the first simulated sample">
        <table style="min-width:300px;width:100%">
          <caption>The first sample: same slope, three intervals</caption>
          <thead><tr><th scope="col">Standard error</th><th scope="col">Value</th><th scope="col">95% CI for the slope</th></tr></thead>
          <tbody id="esa-rse-one" dir="ltr"></tbody>
        </table>
      </div>
      <p><strong>Default settings</strong> (errors largest at both ends, n = 50, seed 117): the classical standard error averages only 0.77 of the true SD, and its intervals cover 87.1% of the time. HC0 covers 92.8% and HC3 94.3%. A larger sample does not repair the classical interval: at n = 200 it still covers only 87.9%.</p>
      <p><strong>The classical error can also be too large.</strong> When the errors are largest in the middle of x, it averages 1.55 times the true SD at n = 50 and its intervals cover 99.7%: they are valid but needlessly wide.</p>
      <p><strong>Robust does not mean exact.</strong> With a funnel, skewed x and n = 20, coverage is 68.0% (classical), 75.6% (HC0) and 88.8% (HC3). HC3 is the best of the three but still falls short, because a few high-leverage points carry most of the information about the slope.</p>
      <p>Coverage from 2,000 samples has a Monte Carlo standard error of about 0.5 percentage points near 95%. The standard errors were checked against a matrix calculation in NumPy, and the coverages against an independent simulation of 100,000 samples per setting.</p>
    </div>
    <script src="/js/robust-se-lab.js" defer></script>

    <p>
      Robust standard errors repair the uncertainty estimate, not the model. If the spread changes because the mean is misspecified, fix the model first. When the variance pattern is known, weighted regression can also give more precise coefficients.
    </p>

    <p><small>
      Reference: Long, J. S., &amp; Ervin, L. H. (2000). Using heteroscedasticity consistent standard errors in the linear regression model. <em>The American Statistician</em>, 54, 217–224.
    </small></p>

    <h2>Transformations</h2>

    <p>
      Transformations can sometimes stabilize variance.
    </p>

    <p>
      Common examples include:
    </p>

    <ul class="bullets">

      <li>Log transformations</li>

      <li>Square-root transformations</li>

      <li>Other variance-stabilizing transformations</li>

    </ul>

    <p>
      These approaches often reduce funnel-shaped residual patterns.
    </p>

    <h2>When Is Heteroscedasticity Serious?</h2>

    <p>
      Mild heteroscedasticity is often manageable.
    </p>

    <p>
      Severe heteroscedasticity becomes more concerning because:
    </p>

    <ul class="bullets">

      <li>Inference becomes unreliable</li>

      <li>Confidence intervals may be misleading</li>

      <li>P-values may be distorted</li>

    </ul>

    <p>
      The severity of the consequences should guide the response.
    </p>

    <h2>Residual Analysis Is the Key</h2>

    <p>
      Heteroscedasticity is rarely discovered from regression output alone.
    </p>

    <p>
      Residual diagnostics reveal patterns that summary statistics often hide.
    </p>

    <p>
      This is why residual plots remain one of the most valuable tools in model evaluation.
    </p>

    <h2>The Bigger Picture</h2>

    <p>
      Constant error variance is an important assumption supporting reliable statistical inference.
    </p>

    <p>
      When residual spread changes systematically, standard errors and confidence intervals may become unreliable.
    </p>

    <p>
      Diagnostic plots help analysts identify these issues and choose appropriate corrective actions.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        Heteroscedasticity occurs when the error variance changes across the range of predictions, and a changing spread of the residuals is its usual sign. Although coefficient estimates may remain reasonable, uncertainty estimates can become unreliable, making diagnostic evaluation essential.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      Residual spread is not the only feature analysts examine during diagnostics.
    </p>

    <p>
      Individual observations can sometimes have unusually large residuals or exert disproportionate influence on the model.
    </p>

    <p>
      The next lesson focuses on outliers and influential observations and explains how they can affect regression conclusions.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Heteroscedasticity means that the error variance changes; the residuals show it</li>

        <li>Residual plots are the primary diagnostic tool for detecting heteroscedasticity</li>

        <li>Funnel-shaped patterns are common warning signs</li>

        <li>Heteroscedasticity mainly affects standard errors and inference</li>

        <li>Coefficient estimates often remain reasonably accurate</li>

        <li>Formal tests can supplement visual diagnostics</li>

        <li>Robust standard errors are a common solution</li>

        <li>Evaluating residual variability is essential for trustworthy regression analysis</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/modeling/diagnostics/nonlinearity/">
         ← Previous: Diagnosing Nonlinearity
      </a>

      <a class="btn"
         href="/modeling/diagnostics/outliers/">
         Next: Outliers →
      </a>

    </div>

  </div>

</section>