---
layout: default
title: Normality
seo_title: "The Normality Assumption in Regression"
description: Learn what the normality assumption in regression applies to, when it matters, and how to check it with residuals and an interactive Q–Q plot.
permalink: /modeling/assumptions/normality/
sidebar: false
learning_resource: true
translation_pair: assumption-normality
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_modeling_assumptions_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/modeling/assumptions/normality/",
    label: "Normality",
    ts: Date.now()
  }));
  } catch (_) {
    // A blocked storage permission must not break lesson navigation.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Modeling</span>
      <span class="badge">Block 4</span>
      <span class="badge">Assumptions</span>
      <span class="badge">Normality</span>
    </div>

    <h1>Normality</h1>

    {% include lab-noscript.html %}
    <p><a href="/ar/modeling/assumptions/normality/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: الطبيعية</a></p>

    <p class="lead">
      One of the most frequently misunderstood regression assumptions concerns normality.
    </p>

    <p class="lead">
      Contrary to a common misconception, regression does not require predictors or outcomes themselves to be normally distributed. The assumption concerns the model's errors, which we check through the residuals.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/modeling/assumptions/homoscedasticity/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/modeling/assumptions/outliers/">
         Next: Outliers →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>What Is the Normality Assumption?</h2>

    <p>
      The normality assumption states that the errors of the regression model are normally distributed.
    </p>

    <p>
      An error is the unobservable difference between an outcome and its true mean given the predictors. A residual is the difference between the outcome and the value predicted by the fitted model.
    </p>

    <p>
      We never see the errors, so we use the residuals as estimates of them. The two are not the same: residuals have <a href="/modeling/diagnostics/residuals/">unequal variances</a>, and in small samples each residual mixes several errors, which can make non-normal errors look more normal than they are.
    </p>

    <div class="concept-box">

      <strong>Main idea:</strong>

      <p>
        The normality assumption applies to the errors, not to the predictors and not to the overall distribution of the outcome. Residuals are the evidence we use to check it.
      </p>

    </div>

    <h2>A Common Misconception</h2>

    <p>
      Many students believe regression requires all variables to follow normal distributions.
    </p>

    <p>
      This is incorrect.
    </p>

    <p>
      Predictors may be skewed, multimodal, or otherwise non-normal while regression remains perfectly valid.
    </p>

    <p>
      What matters is the distribution of the errors.
    </p>

    <h2>Why Normality Matters</h2>

    <p>
      The mathematical theory underlying many regression confidence intervals and hypothesis tests assumes normally distributed errors.
    </p>

    <p>
      When the errors are approximately normal and the other assumptions hold:
    </p>

    <ul class="bullets">

      <li>Confidence intervals tend to perform as expected</li>

      <li>P-values tend to be reliable</li>

      <li>Hypothesis tests have their intended properties</li>

    </ul>

    <p>
      Normality primarily supports statistical inference.
    </p>

    <div class="concept-box">

      <strong>Key insight:</strong>

      <p>
        Normality is mainly an inference assumption rather than an estimation assumption.
      </p>

    </div>

    <h2>What Does a Normal Distribution Look Like?</h2>

    <p>
      A normal distribution is:
    </p>

    <ul class="bullets">

      <li>Bell-shaped</li>

      <li>Symmetric</li>

      <li>Centered around its mean</li>

      <li>Characterized by predictable tail behavior</li>

    </ul>

    <p>
      Errors do not need to follow this shape perfectly.
    </p>

    <p>
      Approximate normality is often sufficient.
    </p>

    <h2>Why Errors Might Be Normal</h2>

    <p>
      Errors often reflect the combined influence of many small factors that are not explicitly included in the model.
    </p>

    <p>
      When many small influences accumulate, their sum often resembles a normal distribution.
    </p>

    <p>
      This is one reason normality frequently arises in practice.
    </p>

    <h2>What Happens When Normality Fails?</h2>

    <p>
      Violations of normality can affect:
    </p>

    <ul class="bullets">

      <li>Confidence intervals</li>

      <li>Hypothesis tests</li>

      <li>P-values</li>

    </ul>

    <p>
      The severity of the impact depends on the degree of departure from normality and the sample size.
    </p>

    <h2>Skewed Residuals</h2>

    <p>
      One common violation occurs when residuals are skewed.
    </p>

    <p>
      In a skewed distribution:
    </p>

    <ul class="bullets">

      <li>One tail is longer than the other</li>

      <li>The distribution lacks symmetry</li>

      <li>Extreme values occur more often on one side</li>

    </ul>

    <p>
      Severe skewness may affect inference accuracy.
    </p>

    <h2>Heavy-Tailed Residuals</h2>

    <p>
      Another common violation involves heavy tails.
    </p>

    <p>
      Heavy-tailed distributions generate more extreme residuals than a normal distribution would predict.
    </p>

    <p>
      Such residuals often arise because of outliers or unusual observations.
    </p>

    <h2>Sample Size Matters</h2>

    <p>
      The importance of normality depends heavily on sample size.
    </p>

    <p>
      In large samples:
    </p>

    <ul class="bullets">

      <li>Regression inference is often robust to moderate non-normality</li>

      <li>The Central Limit Theorem provides protection</li>

    </ul>

    <p>
      In small samples:
    </p>

    <ul class="bullets">

      <li>Normality becomes more important</li>

      <li>Inference may be more sensitive to violations</li>

    </ul>

    <div class="concept-box">

      <strong>Important perspective:</strong>

      <p>
        Moderate departures from normality are often much less concerning in large datasets than in small datasets.
      </p>

    </div>

    <h2>Histogram of Residuals</h2>

    <p>
      One common way to assess normality is by examining a histogram of residuals.
    </p>

    <p>
      Analysts look for:
    </p>

    <ul class="bullets">

      <li>Approximate symmetry</li>

      <li>Bell-shaped appearance</li>

      <li>Absence of extreme distortions</li>

    </ul>

    <p>
      Visual assessment often provides useful information.
    </p>

    <h2>Q-Q Plots</h2>

    <p>
      A more sensitive tool is the quantile-quantile plot (Q-Q plot).
    </p>

    <p>
      A Q-Q plot compares observed residual quantiles with the quantiles expected under a normal distribution.
    </p>

    <p>
      If residuals are approximately normal, points tend to follow a straight line.
    </p>

    <h2>Signs of Non-Normality in a Q-Q Plot</h2>

    <p>
      Potential warning signs include:
    </p>

    <ul class="bullets">

      <li>Curvature</li>

      <li>S-shaped patterns</li>

      <li>Extreme deviations in the tails</li>

      <li>Systematic departures from the reference line</li>

    </ul>

    <p>
      These patterns may indicate skewness, heavy tails or light tails. Some wandering is normal, though, especially in small samples. The explorer shows how much.
    </p>

    <!-- NORMAL Q-Q PLOT EXPLORER -->
    <div class="concept-box" id="esa-qq-lab" aria-labelledby="esa-qq-title" style="min-width:0;overflow-wrap:anywhere">
      <h3 id="esa-qq-title">Interactive Explorer: Normal Q–Q Plot of Residuals</h3>
      <p>The explorer simulates n observations from a straight-line model with evenly spaced x, fits the line by least squares, and plots the ordered studentized residuals (each residual divided by its own estimated standard deviation) against normal quantiles. You choose the shape of the errors: <strong>normal</strong>, <strong>right-skewed</strong> (exponential), <strong>heavy-tailed</strong> (Student t with 3 degrees of freedom) or <strong>light-tailed</strong> (uniform).</p>
      <p>The shaded band shows how much the plot varies when the errors really are normal. It comes from 1,000 simulated samples with normal errors and the same n: at each position, 95% of them fall inside. Points outside the band are drawn as red diamonds.</p>
      <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
        <label style="flex:1 1 180px">Shape of the errors
          <select id="esa-qq-shape" style="width:100%;max-width:260px">
            <option value="normal" selected>Normal</option>
            <option value="skewed">Right-skewed</option>
            <option value="heavy">Heavy-tailed</option>
            <option value="light">Light-tailed</option>
          </select></label>
        <label style="flex:1 1 110px">Sample size n
          <input id="esa-qq-n" type="number" min="10" max="300" step="1" value="30" dir="ltr" style="width:100%;max-width:130px"></label>
        <label style="flex:1 1 110px">Seed
          <input id="esa-qq-seed" type="number" min="1" max="999999" step="1" value="118" dir="ltr" style="width:100%;max-width:130px"></label>
        <button type="button" class="btn" id="esa-qq-run">Calculate</button>
        <button type="button" class="btn btn-outline" id="esa-qq-new">New seed</button>
        <button type="button" class="btn btn-outline" id="esa-qq-reset">Reset</button>
      </div>
      <p id="esa-qq-status" role="status" aria-live="polite"></p>
      <figure style="margin:0;max-width:420px">
        <svg id="esa-qq-chart" viewBox="0 0 360 260" role="img" aria-label="Normal Q–Q plot of the residuals" dir="ltr" style="width:100%;height:auto"></svg>
        <figcaption>Dashed line: residual equals normal quantile. Shaded area: simulation band. Blue dots: inside the band. Red diamonds: outside it.</figcaption>
      </figure>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Summary of the Q–Q plot">
        <table style="min-width:260px;width:100%">
          <caption>Summary of the plot</caption>
          <thead><tr><th scope="col">Quantity</th><th scope="col">Value</th></tr></thead>
          <tbody id="esa-qq-stats" dir="ltr"></tbody>
        </table>
      </div>
      <p><strong>What to look for.</strong> Right-skewed errors bend the points into a curve that lies above the line at both ends. Heavy tails give an S-shape: below the line on the left and above it on the right. Light tails give the reverse.</p>
      <p><strong>A few points outside the band prove nothing.</strong> The band holds 95% of normal samples at each position, not for all positions together. In 40,000 simulated samples of 30 with normal errors, 57% had at least one point outside. Look for a systematic shape, not for single points.</p>
      <p><strong>One number for the whole plot.</strong> The Q–Q correlation measures how straight the points are. Its simulated p-value is the share of normal samples whose plot is at least as bent. The smallest value it can take here is 0.001.</p>
      <p><strong>Small samples hide a lot.</strong> The table shows how often this p-value is below 0.05.</p>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="How often non-normal errors are detected">
        <table style="min-width:300px;width:100%" id="esa-qq-power">
          <caption>Samples flagged at the 5% level (40,000 simulated samples per cell)</caption>
          <thead><tr><th scope="col">Errors</th><th scope="col">n = 15</th><th scope="col">n = 30</th><th scope="col">n = 100</th></tr></thead>
          <tbody>
            <tr><th scope="row">Normal</th><td>5%</td><td>5%</td><td>5%</td></tr>
            <tr><th scope="row">Right-skewed</th><td>51%</td><td>90%</td><td>100%</td></tr>
            <tr><th scope="row">Heavy-tailed</th><td>26%</td><td>47%</td><td>89%</td></tr>
            <tr><th scope="row">Light-tailed</th><td>6%</td><td>16%</td><td>95%</td></tr>
          </tbody>
        </table>
      </div>
      <p>So a clean plot from 15 observations is weak evidence that the errors are normal. The simulations in the text and table were run separately in NumPy and SciPy, and the explorer agrees with them.</p>
    </div>
    <script src="/js/qq-plot-lab.js" defer></script>

    <h2>Formal Normality Tests</h2>

    <p>
      Analysts sometimes use formal statistical tests such as:
    </p>

    <ul class="bullets">

      <li>Shapiro-Wilk test</li>

      <li>Anderson-Darling test</li>

      <li>Kolmogorov-Smirnov test (with the Lilliefors correction, because the mean and SD are estimated)</li>

    </ul>

    <p>
      However, these tests should be interpreted cautiously.
    </p>

    <p>
      Large samples may flag tiny, unimportant deviations, while small samples may fail to detect meaningful problems.
    </p>

    <h2>Normality and Prediction</h2>

    <p>
      It depends on what is predicted. The predicted value itself does not need normal errors.
    </p>

    <p>
      A model may generate useful predictions even when residuals are not perfectly normal.
    </p>

    <p>
      A prediction interval for one new case is different. It relies on the shape of the errors at every sample size, because the Central Limit Theorem helps averages, not single cases. Here normality matters more than it does for the coefficients.
    </p>

    <h2>Possible Solutions</h2>

    <p>
      When residuals exhibit substantial non-normality, analysts may:
    </p>

    <ul class="bullets">

      <li>Transform variables</li>

      <li>Investigate outliers</li>

      <li>Use robust methods</li>

      <li>Apply alternative modeling approaches</li>

    </ul>

    <p>
      The appropriate response depends on the source of the violation.
    </p>

    <h2>Normality vs Other Assumptions</h2>

    <p>
      Compared with linearity and independence, normality is often less critical.
    </p>

    <p>
      Severe violations of linearity or independence frequently create larger problems than moderate departures from normality.
    </p>

    <p>
      This is especially true when sample sizes are large.
    </p>

    <h2>The Bigger Picture</h2>

    <p>
      Normality is an assumption about the model's errors rather than the variables themselves.
    </p>

    <p>
      Its primary role is supporting confidence intervals and hypothesis tests.
    </p>

    <p>
      Understanding what the assumption actually applies to helps analysts avoid one of the most common misunderstandings in regression analysis.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        The normality assumption concerns the errors of the model, not the predictors or the overall distribution of the outcome. We check it through the residuals. It mainly supports statistical inference, and moderate departures from normality are often acceptable, especially in large samples.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      Even when assumptions appear reasonable overall, individual observations can sometimes exert unusual influence on a regression model.
    </p>

    <p>
      Such observations are known as outliers.
    </p>

    <p>
      The next lesson explores outliers, their impact on regression results, and methods for identifying influential observations.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>The normality assumption applies to the model's errors, and residuals are used to check it</li>

        <li>Normality primarily supports confidence intervals and hypothesis tests</li>

        <li>Skewness and heavy tails are common forms of non-normality</li>

        <li>Large samples are often robust to moderate normality violations</li>

        <li>Histograms and Q-Q plots are common diagnostic tools, but small samples can hide clear non-normality</li>

        <li>Formal normality tests should be interpreted cautiously</li>

        <li>Predicted values do not need normal errors, but prediction intervals for single cases do, at every sample size</li>

        <li>Judge a Q-Q plot by its overall shape, not by one or two points</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/modeling/assumptions/homoscedasticity/">
         ← Previous: Homoscedasticity
      </a>

      <a class="btn"
         href="/modeling/assumptions/outliers/">
         Next: Outliers →
      </a>

    </div>

  </div>

</section>