---
layout: default
title: Confidence Interval for a Proportion
description: Learn how to construct and interpret confidence intervals for population proportions using sample proportions and normal approximations.
permalink: /inference/confidence-intervals/ci-for-proportion/
sidebar: false
learning_resource: true
translation_pair: ci-for-proportion
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_inference_confidence_intervals_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/inference/confidence-intervals/ci-for-proportion/",
    label: "Confidence Interval for a Proportion",
    ts: Date.now()
  }));
  } catch (_) {
    // Gracefully continue when the browser denies persistent storage.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Inference</span>
      <span class="badge">Block 2</span>
      <span class="badge">Confidence Intervals</span>
      <span class="badge">Proportions</span>
    </div>

    <h1>Confidence Interval for a Proportion</h1>

    <p><a href="/ar/inference/confidence-intervals/ci-for-proportion/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: فترة الثقة للنسبة</a></p>

    <p class="lead">
      Many real-world questions involve proportions rather than means.
    </p>

    <p class="lead">
      Polling results, approval ratings, defect rates, conversion rates, and disease prevalence are all examples where the parameter of interest is a population proportion.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/inference/confidence-intervals/conditions-normality-clt-independence/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/inference/confidence-intervals/ci-for-difference-of-means-independent/">
         Next: CI for Difference of Means →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>The Parameter of Interest</h2>

    <p>
      When studying proportions, the population parameter is:
    </p>

    \[
p\in[0,1]
\]

    <p>
      representing the proportion of the population possessing a particular characteristic.
    </p>

    <div class="example-box">

      <p>
        Proportion supporting a candidate
      </p>

      <p>
        Proportion purchasing a product
      </p>

      <p>
        Proportion of defective items
      </p>

      <p>
        Proportion responding "Yes" to a survey question
      </p>

    </div>

    <h2>The Sample Proportion</h2>

    <p>
      Since the true population proportion is unknown,
      we estimate it using the sample proportion:
    </p>

    \[
\hat p
\]

    <p>
      which equals:
    </p>

    \[
\hat p=\frac{x}{n}
\]

    <p>
      where:
    </p>

    <ul class="bullets">

      <li>x = number of successes</li>

      <li>n = sample size</li>

    </ul>

    <h2>Example of a Sample Proportion</h2>

    <p>
      Suppose a survey asks 500 people whether they support a policy.
    </p>

    <p>
      If 310 people support it:
    </p>

    \[
\hat p=\frac{310}{500}=0.62
\]

    <p>
      The sample proportion estimates the population proportion.
    </p>

    
    <section class="concept-box" id="esa-single-proportion-lab" aria-labelledby="esa-sp-heading">
    <h2 id="esa-sp-heading">Interactive Wald vs. Wilson Score Interval</h2>
    <p>Enter independent binary-trial counts to compare the usual normal-approximation Wald interval against the Wilson score interval. Wilson is generally more reliable near the boundaries and for modest sample sizes; no procedure guarantees its advertised coverage in every finite-sample configuration.</p>
    <div class="esa-sp-fields">
      <div><label for="esa-sp-x">Successes x</label><input id="esa-sp-x" type="number" min="0" max="10000000" step="1" value="310" inputmode="numeric" aria-describedby="esa-sp-error esa-sp-warning"></div>
      <div><label for="esa-sp-n">Sample size n</label><input id="esa-sp-n" type="number" min="1" max="10000000" step="1" value="500" inputmode="numeric" aria-describedby="esa-sp-error esa-sp-warning"></div>
      <div><label for="esa-sp-level">Confidence level</label><select id="esa-sp-level"><option value="90">90%</option><option value="95" selected>95%</option><option value="99">99%</option></select></div>
    </div>
    <button type="button" class="btn btn-outline" id="esa-sp-reset">Restore survey example</button>
    <p id="esa-sp-error" role="alert" hidden></p>
    <section id="esa-sp-results" role="status" aria-live="polite" aria-atomic="true">
      <p>Sample proportion: <output id="esa-sp-estimate">—</output>%.</p>
      <p><output id="esa-sp-confidence">95</output>% Wald interval: [<output id="esa-sp-waldlo">—</output>, <output id="esa-sp-waldhi">—</output>] percentage points.</p>
      <p>Wilson score interval: [<output id="esa-sp-wilsonlo">—</output>, <output id="esa-sp-wilsonhi">—</output>] percentage points.</p>
      <svg id="esa-sp-chart" viewBox="0 0 470 116" role="img" aria-label="Wald and Wilson score confidence intervals" style="display:block;width:100%;height:auto;max-width:570px"></svg>
      <p id="esa-sp-warning" role="status" aria-live="polite"></p>
    </section>
    <p class="muted-mini">Wald uses \(\hat p\pm z\sqrt{\hat p(1-\hat p)/n}\). Wilson uses the score interval with denominator \(1+z^2/n\). With zero or all successes, Wald has zero plug-in standard error and can collapse to a point, whereas Wilson remains informative. The Wald interval may extend outside [0,1]; it is shown without silently clipping its computed bounds.</p>
    <noscript><p>Enable JavaScript for the interactive comparison; the formulas above remain available without it.</p></noscript>
    </section>
    <style>
    #esa-single-proportion-lab{max-width:100%;min-width:0;box-sizing:border-box;overflow-wrap:anywhere}
    #esa-single-proportion-lab .esa-sp-fields{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,190px),1fr));gap:12px;margin:12px 0}
    #esa-single-proportion-lab label{display:block;font-weight:650;margin-bottom:6px}
    #esa-single-proportion-lab :is(input,select){box-sizing:border-box;width:100%;max-width:100%;padding:9px;font:inherit}
    #esa-single-proportion-lab :is(input,button,select):focus-visible{outline:2px solid var(--accent);outline-offset:2px}
    #esa-single-proportion-lab [hidden]{display:none!important}
    #esa-single-proportion-lab #esa-sp-error{font-weight:700;color:#b42318}
    </style>
    <script defer src="/js/newcombe-two-proportion.js"></script>
    <script defer src="/js/wald-wilson-one-proportion.js"></script>

    <!-- Batch #104: exact coverage of proportion intervals -->
    <section class="concept-box" id="esa-pcov-lab" aria-labelledby="esa-pcov-heading">
    <h2 id="esa-pcov-heading">Interactive lab: exact coverage of proportion intervals</h2>
    <p>"95% confidence" describes how often the <em>procedure</em> captures the true p. For a binomial count this can be computed exactly, with no simulation, by summing the probabilities of all outcomes whose interval contains p:</p>
    <div class="esa-pcov-math" dir="ltr" tabindex="0" role="region" aria-label="Exact coverage formula">
    \[
    C(p)=\sum_{x=0}^{n}\binom{n}{x}p^{x}(1-p)^{n-x}\,\mathbf 1\{L(x)\le p\le U(x)\}.
    \]
    </div>
    <p>The lab compares the Wald interval, the Wilson score interval, and the Clopper–Pearson "exact" interval, whose limits are beta quantiles: \(L(x)=B_{\alpha/2}(x,\,n-x+1)\) and \(U(x)=B_{1-\alpha/2}(x+1,\,n-x)\).</p>
    <div class="esa-pcov-grid">
      <label for="esa-pcov-n">Sample size n<input id="esa-pcov-n" type="number" min="1" max="1000" step="1" inputmode="numeric" value="30" aria-describedby="esa-pcov-error"></label>
      <label for="esa-pcov-p">True proportion p<input id="esa-pcov-p" type="number" min="0.001" max="0.999" step="0.01" inputmode="decimal" value="0.1" aria-describedby="esa-pcov-error"></label>
      <label for="esa-pcov-level">Nominal confidence<select id="esa-pcov-level"><option value="90">90%</option><option value="95" selected>95%</option><option value="99">99%</option></select></label>
    </div>
    <div class="esa-pcov-controls"><button class="btn btn-outline" type="button" id="esa-pcov-small">n = 30, p = 0.1</button><button class="btn btn-outline" type="button" id="esa-pcov-half">n = 100, p = 0.5</button><button class="btn btn-outline" type="button" id="esa-pcov-rare">n = 20, p = 0.05</button></div>
    <p id="esa-pcov-error" role="alert" hidden></p>
    <section id="esa-pcov-results" aria-label="Exact coverage results" role="status" aria-live="polite" aria-atomic="true">
      <div class="table-wrap"><table><caption>Exact coverage at the chosen n and p</caption>
        <thead><tr><th scope="col">Interval</th><th scope="col">Coverage</th><th scope="col">Compared with nominal</th></tr></thead><tbody>
        <tr><th scope="row">Wald</th><td><output id="esa-pcov-wald" dir="ltr">0.8085</output></td><td><output id="esa-pcov-wald-flag">below the nominal level</output></td></tr>
        <tr><th scope="row">Wilson</th><td><output id="esa-pcov-wilson" dir="ltr">0.9742</output></td><td><output id="esa-pcov-wilson-flag">at or above the nominal level</output></td></tr>
        <tr><th scope="row">Clopper–Pearson</th><td><output id="esa-pcov-cp" dir="ltr">0.9922</output></td><td><output id="esa-pcov-cp-flag">at or above the nominal level</output></td></tr>
      </tbody></table></div>
      <svg id="esa-pcov-chart" viewBox="0 0 460 200" role="img" aria-label="Exact coverage curves" style="display:block;width:100%;height:auto;max-width:560px;direction:ltr"></svg>
      <p class="muted-mini">Red = Wald, green = Wilson, blue = Clopper–Pearson; the dashed line is the nominal level and the faint vertical line marks the chosen p.</p>
    </section>
    <p class="muted-mini">The curves are saw-toothed because n is discrete: coverage jumps as p crosses interval endpoints. With n = 30 and p = 0.1, a nominal 95% Wald interval actually covers only about 81% of the time. Wilson stays close to 95% on average but can dip below it at particular p. Clopper–Pearson never falls below the nominal level, at the price of wider intervals. Values match <code>scipy.stats.binom</code> and <code>scipy.stats.beta</code> to within 10⁻¹². For n near 1,000 the first update can take about a second.</p>
    </section>
    <style>
    #esa-pcov-lab,#esa-pcov-lab *{box-sizing:border-box}
    #esa-pcov-lab{max-width:100%;min-width:0;overflow-wrap:anywhere}
    #esa-pcov-lab label{display:block;font-weight:650;margin:6px 0}
    #esa-pcov-lab :is(input,select){display:block;width:100%;min-width:0;font:inherit;padding:8px;margin-top:4px;border:1px solid #777;border-radius:6px}
    #esa-pcov-lab .esa-pcov-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,160px),1fr));gap:4px 10px}
    #esa-pcov-lab .esa-pcov-controls{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}
    #esa-pcov-lab .table-wrap,.esa-pcov-math{max-width:100%;overflow-x:auto}
    .esa-pcov-math{direction:ltr}
    #esa-pcov-lab [hidden]{display:none!important}
    #esa-pcov-lab :is(input,select,button):focus-visible,.esa-pcov-math:focus-visible{outline:2px solid #0f766e;outline-offset:3px}
    </style>
    <script defer src="/js/proportion-coverage-lab.js"></script>


<h2>The Confidence Interval Blueprint Still Applies</h2>

    <p>
      As always:
    </p>

    \[
\text{Estimate}\ \pm\ \text{Margin of error}
\]

    <p>
      For proportions:
    </p>

    <ul class="bullets">

      <li>Estimate = p̂</li>

      <li>Margin of Error = Critical Value × Standard Error</li>

    </ul>

    <h2>The Standard Error of a Proportion</h2>

    <p>
      The estimated standard error is:
    </p>

    \[
\widehat{\operatorname{SE}}(\hat p)=\sqrt{\frac{\hat p(1-\hat p)}{n}}
\]

    <p>
      This estimates how much the sample proportion varies across repeated independent samples; the true standard error uses the unknown population proportion p instead of p̂.
    </p>

    <h2>The Confidence Interval Formula</h2>

    <p>
      Combining the estimate,
      standard error,
      and z critical value gives:
    </p>

    \[
\hat p\ \pm\ z_{1-\alpha/2}\sqrt{\frac{\hat p(1-\hat p)}{n}}
\]

    <p>
      This is the familiar large-sample Wald confidence interval for a population proportion. Its actual coverage can be poor, especially with small samples or a true proportion near 0 or 1. Wilson (score) intervals are often preferable; the calculations here specifically illustrate the Wald method.
    </p>

    <h2>Why z Critical Values Are Used</h2>

    <p>
      Unlike mean intervals,
      proportion intervals do not use the t distribution.
    </p>

    <p>
      Under appropriate conditions,
      the sampling distribution of the sample proportion is approximately normal.
    </p>

    <p>
      Therefore z critical values are used.
    </p>

    <h2>Example Setup</h2>

    <p>
      Suppose:
    </p>

    <div class="example-box">

      <p>
        n = 500
      </p>

      <p>
        x = 310
      </p>

      <p>
        p̂ = 0.62
      </p>

      <p>
        Confidence level = 95%
      </p>

    </div>

    <h2>Step 1: Compute the Standard Error</h2>

    <p>
      Using:
    </p>

    \[
\widehat{\operatorname{SE}}(\hat p)=\sqrt{\frac{\hat p(1-\hat p)}{n}}
\]

    <p>
      gives approximately:
    </p>

    \[
\sqrt{\frac{0.62(0.38)}{500}}\approx0.0217071
\]

    <h2>Step 2: Find the Critical Value</h2>

    <p>
      For a 95% confidence interval:
    </p>

    <div class="example-box">

      <p>
        z* = 1.96
      </p>

    </div>

    <h2>Step 3: Compute the Margin of Error</h2>

    <p>
      Margin of error:
    </p>

    \[
\operatorname{ME}=1.96(0.0217071)\approx0.04255
\]

    <h2>Step 4: Construct the Interval</h2>

    <p>
      Therefore:
    </p>

    \[
0.62\pm0.04255\approx(0.57745,\ 0.66255)
\]

    <p>
      yielding:
    </p>

    <div class="example-box">

      <p>
        (0.5775, 0.6625)
      </p>

    </div>

    <p>
      or approximately:
    </p>

    <div class="example-box">

      <p>
        57.7% to 66.3%
      </p>

    </div>

    <h2>Interpreting the Interval</h2>

    <p>
      A correct interpretation is:
    </p>

    <div class="example-box">

      <p>
        We used a procedure that captures the true population proportion approximately 95% of the time in repeated sampling.
      </p>

    </div>

    <p>
      The interval suggests plausible values for the population proportion lie between about 57.7% and 66.3%.
    </p>

    <h2>Conditions for Proportion Intervals</h2>

    <p>
      Several assumptions should be checked before using the interval.
    </p>

    <h3>1. Random Sampling</h3>

    <p>
      The sample should be reasonably representative of the population.
    </p>

    <h3>2. Independence</h3>

    <p>
      Observations should be approximately independent.
    </p>

    <p>
      The 10% condition is often used:
    </p>

    <div class="example-box">

      <p>
        Sample size less than about 10% of the population.
      </p>

    </div>

    <h3>3. Success-Failure Condition</h3>

    <p>
      The normal approximation requires enough successes and failures.
    </p>

    <div class="concept-box">

      <strong>Success-Failure Condition:</strong>

      <p>
        n·p̂ ≥ 10 and n·(1 − p̂) ≥ 10
      </p>

    </div>

    <p>
      This is a useful rule of thumb supporting the normal approximation, but it does not guarantee accurate Wald-interval coverage. The original study design and independence assumptions still matter.
    </p>

    <h2>Checking the Condition in Our Example</h2>

    <p>
      Successes:
    </p>

    \[
n\hat p=500(0.62)=310\ge10
\]

    <p>
      Failures:
    </p>

    \[
n(1-\hat p)=500(0.38)=190\ge10
\]

    <p>
      Both values exceed 10,
      so the condition is easily satisfied.
    </p>

    <h2>What Affects Interval Width?</h2>

    <p>
      The same factors appear again:
    </p>

    <ul class="bullets">

      <li>Confidence level</li>

      <li>Sample size</li>

      <li>Variability in the proportion</li>

    </ul>

    <h2>Effect of Sample Size</h2>

    <p>
      Larger samples reduce the standard error.
    </p>

    <p>
      Smaller standard errors create narrower intervals.
    </p>

    <div class="example-box">

      <p>
        Larger sample → greater precision
      </p>

    </div>

    <h2>When Variability Is Largest</h2>

    <p>
      The quantity:
    </p>

    \[
\hat p(1-\hat p)
\]

    <p>
      reaches its maximum when:
    </p>

    \[
\hat p=0.5\quad\text{(maximum: }0.25\text{)}
\]

    <p>
      For a fixed sample size, sample proportions near 50% give the largest plug-in standard errors and widest Wald intervals. Near 0 or 1 the Wald interval can be misleadingly narrow or extend beyond [0, 1]; a Wilson interval is often better.
    </p>

    <h2>Why Proportion Intervals Matter</h2>

    <p>
      Confidence intervals for proportions appear everywhere:
    </p>

    <ul class="bullets">

      <li>Political polling</li>

      <li>Market research</li>

      <li>Medical studies</li>

      <li>Quality control</li>

      <li>A/B testing</li>

    </ul>

    <p>
      They are among the most frequently used inferential tools.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        Confidence intervals for proportions estimate population percentages by combining a sample proportion with a normal-approximation margin of error based on its standard error.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      So far we have estimated a single mean and a single proportion.
    </p>

    <p>
      Many real research questions compare groups rather than describing one group.
    </p>

    <p>
      The next lesson develops confidence intervals for differences between two independent population means.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>The parameter of interest is the population proportion p</li>

        <li>The estimator is the sample proportion p̂</li>

        <li>The standard error is √[p̂(1−p̂)/n]</li>

        <li>Proportion intervals use z critical values</li>

        <li>The confidence interval formula is p̂ ± z*SE</li>

        <li>The success-failure condition supports the normal approximation</li>

        <li>Larger samples produce narrower intervals</li>

        <li>Confidence intervals for proportions are widely used in surveys and polling</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/inference/confidence-intervals/conditions-normality-clt-independence/">
         ← Previous: Conditions — Normality, CLT, and Independence
      </a>

      <a class="btn"
         href="/inference/confidence-intervals/ci-for-difference-of-means-independent/">
         Next: CI for Difference of Means →
      </a>

    </div>

  </div>

</section>

<style>
/* MathJax keeps a hidden MathML copy for screen readers; its width must not widen the page on phones. */
#main-content mjx-assistive-mml{width:1px!important;height:1px!important;overflow:hidden!important}
</style>
