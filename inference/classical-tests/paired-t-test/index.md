---
layout: default
title: Paired t Test
description: Learn how the paired t test analyzes matched observations and evaluates whether the average difference between paired measurements is zero.
permalink: /inference/classical-tests/paired-t-test/
sidebar: false
math: true
translation_pair: paired-student-t
learning_resource: true
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_inference_classical_tests_lesson_v0";

  try {
  localStorage.setItem(KEY, JSON.stringify({
    url: "/inference/classical-tests/paired-t-test/",
    label: "Paired t Test",
    ts: Date.now()
  }));
  } catch (_) {
    // Disabled browser storage must not interrupt the lesson.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Inference</span>
      <span class="badge">Block 4</span>
      <span class="badge">Classical Tests</span>
      <span class="badge">Matched Samples</span>
    </div>

    <h1>Paired t Test</h1>
{% include lab-noscript.html %}
    <p>Paired <em>binary</em> outcomes instead? <a href="/inference/classical-tests/mcnemar-test/">Use the McNemar test</a>.</p>

    <p class="lead">
      Many studies collect observations in naturally linked pairs rather than from independent groups.
    </p>

    <p class="lead">
      The paired t test evaluates whether the average difference within those pairs is significantly different from zero.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/inference/classical-tests/one-sample-t-test-for-mean/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/inference/classical-tests/two-sample-t-test-independent/">
         Next: Two-Sample t Test (Independent Samples) →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>What Makes Data Paired?</h2>

    <p>
      In some studies, observations naturally come in matched pairs.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">

      <li>Before-and-after measurements on the same person</li>

      <li>Blood pressure measured before and after treatment</li>

      <li>Student scores before and after a training program</li>

      <li>Matched twins or matched subjects</li>

    </ul>

    <p>
      In these situations, observations are not independent.
    </p>

    <h2>The Key Idea</h2>

    <div class="concept-box">

      <strong>Core principle:</strong>

      <p>
        A paired t test converts paired observations into differences and then performs a one-sample t test on those differences.
      </p>

    </div>

    <p>
      The individual measurements are not analyzed directly.
    </p>

    <p>
      Instead, the differences become the data.
    </p>

    <h2>Constructing Differences</h2>

    <p>
      For each pair:
    </p>

    \[
D_i=Y_{i,\mathrm{after}}-Y_{i,\mathrm{before}}
\]

    <p>
      This creates a new sample consisting entirely of differences.
    </p>

    <h2>The Parameter of Interest</h2>

    <p>
      The paired t test focuses on:
    </p>

    \[
\mu_D=E[D_i]
\]

    <p>
      where:
    </p>

    <ul class="bullets">

      <li>μ<sub>d</sub> = population mean difference</li>

    </ul>

    <p>
      The question becomes:
    </p>

    <div class="example-box">

      <p>
        Is the average difference equal to zero?
      </p>
    </div>

    <h2>The Hypotheses</h2>

    <p>
      The standard paired t test uses:
    </p>

    \[
H_0:\mu_D=0
\]

    <br><br>

    \[
H_1:\mu_D\ne0
\]

    <p>
      Zero corresponds to no average change.
    </p>

    <h2>Alternative Forms</h2>

    <div class="table-wrap">

      <table>
        <caption>Alternative hypotheses for the mean difference</caption>

        <thead>
          <tr>
            <th scope="col">Alternative Hypothesis</th>
            <th scope="col">Interpretation</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>μ<sub>d</sub> ≠ 0</td>
            <td>Any average change</td>
          </tr>

          <tr>
            <td>μ<sub>d</sub> &gt; 0</td>
            <td>Average increase</td>
          </tr>

          <tr>
            <td>μ<sub>d</sub> &lt; 0</td>
            <td>Average decrease</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>Example Dataset</h2>

    <p>
      Suppose five individuals participate in a training program.
    </p>

    <div class="table-wrap">

      <table>
        <caption>Measurements before and after, with the difference for each person</caption>

        <thead>
          <tr>
            <th scope="col">Person</th>
            <th scope="col">Before</th>
            <th scope="col">After</th>
            <th scope="col">Difference</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>1</td>
            <td>70</td>
            <td>75</td>
            <td>5</td>
          </tr>

          <tr>
            <td>2</td>
            <td>68</td>
            <td>72</td>
            <td>4</td>
          </tr>

          <tr>
            <td>3</td>
            <td>75</td>
            <td>79</td>
            <td>4</td>
          </tr>

          <tr>
            <td>4</td>
            <td>71</td>
            <td>74</td>
            <td>3</td>
          </tr>

          <tr>
            <td>5</td>
            <td>69</td>
            <td>74</td>
            <td>5</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      The paired t test analyzes:
    </p>

    <div class="example-box">

      <p>
        5, 4, 4, 3, 5
      </p>
    </div>

    <p>
      rather than the before and after scores separately.
    </p>


    <!-- Batch #68: exact Student-t paired-observation calculator. -->
    <section id="esa-paired-t-lab" class="concept-box" aria-labelledby="esa-pt-heading">
      <p><a href="/ar/inference/classical-tests/paired-t-test/" lang="ar" dir="rtl">اقرأ بالعربية: اختبار t للعينات المزدوجة</a></p>
<h2 id="esa-pt-heading">Interactive Paired t-Test Explorer</h2>
      <p>Enter two observations for each matched person or unit (one pair per line).
         The difference is always <strong>after minus before</strong>.
         The calculation is a one-sample t test on the paired differences,
         not an independent-samples test.</p>
      <label for="esa-pt-input">Matched pairs: before, after (2–40 complete rows)</label>
      <textarea id="esa-pt-input" rows="6" spellcheck="false" aria-describedby="esa-pt-error" aria-invalid="false">70,75
68,72
75,79
71,74
69,74</textarea>
      <div class="esa-pt-fields">
        <div><label for="esa-pt-alternative">Alternative hypothesis</label>
          <select id="esa-pt-alternative">
            <option value="two-sided">Two-sided: mean change ≠ null</option>
            <option value="greater">Greater: mean change &gt; null</option>
            <option value="less">Less: mean change &lt; null</option>
          </select>
        </div>
        <div><label for="esa-pt-null">Hypothesized mean difference μ₀</label>
          <input id="esa-pt-null" type="number" value="0" step="any" aria-describedby="esa-pt-error" aria-invalid="false" />
        </div>
      </div>
      <div class="esa-pt-controls">
        <button type="button" class="btn btn-outline" id="esa-pt-reset">Restore five-person example</button>
        <button type="button" class="btn btn-outline" id="esa-pt-negative">Reverse the before/after change</button>
      </div>
      <p id="esa-pt-error" role="alert" hidden></p>
      <section id="esa-pt-results" aria-live="polite" aria-atomic="true" aria-label="Paired t-test results">
        <h3>Matched-pair changes</h3>
        <svg id="esa-pt-plot" viewBox="0 0 620 175" role="img"
          aria-label="Matched before-and-after values joined by a line"></svg>
        <p class="muted-mini">Grey dots represent before; teal dots represent after. Each connecting segment belongs to one matched pair.</p>
        <p id="esa-pt-plot-limit" class="muted-mini"></p>
        <div class="table-wrap"><table>
          <caption>Observed before and after measurements and paired differences</caption>
          <thead><tr><th scope="col">Pair</th><th scope="col">Before</th><th scope="col">After</th><th scope="col">After − Before</th></tr></thead>
          <tbody id="esa-pt-table"></tbody>
        </table></div>
        <p><strong>Number of pairs:</strong> <output id="esa-pt-n">5</output>.
           <strong>Mean difference:</strong> <output id="esa-pt-mean">4.200000</output>.
           <strong>Sample SD of differences:</strong> <output id="esa-pt-sd">0.836660</output>.</p>
        <p><strong>Standard error:</strong> <output id="esa-pt-se">0.374166</output>.
           <strong>t-statistic:</strong> <output id="esa-pt-t">11.224972</output>.
           <strong>Degrees of freedom:</strong> <output id="esa-pt-df">4</output>.
           <strong>Student-t p-value:</strong> <output id="esa-pt-p">0.000359</output>.</p>
        <p><strong>Two-sided 95% t critical value:</strong> <output id="esa-pt-critical">2.776445</output>.
           <strong>95% confidence interval:</strong>
           [<output id="esa-pt-lower">3.161149</output>, <output id="esa-pt-upper">5.238851</output>].</p>
        <p id="esa-pt-conclusion">At the 5% significance level, reject the specified null if assumptions hold.</p>
        <p id="esa-pt-interpret">The two-sided confidence interval estimates the mean difference.</p>
      </section>
      <p class="muted-mini">The test uses the <strong>Student-t distribution</strong> with
        df = n − 1. The standard error is the sample SD of paired differences
        divided by √n. The 95% interval always uses the two-sided t critical value,
        even if a one-sided alternative is selected. Conditions: independent matched
        pairs; within-pair measurements correspond correctly; and approximately
        normal population differences for small samples. If every paired difference
        is identical, the sample difference SD is zero and the usual t-statistic,
        p-value and t confidence interval are undefined. A non-significant result
        does not prove equality, and rejection does not establish causality.</p>
    </section>
    <style>
      #esa-paired-t-lab{box-sizing:border-box;min-width:0;max-width:100%;overflow-wrap:anywhere}
      #esa-paired-t-lab label{display:block;font-weight:650;margin-bottom:8px}
      #esa-paired-t-lab textarea,#esa-paired-t-lab select,#esa-paired-t-lab input{
        display:block;box-sizing:border-box;width:100%;min-width:0;max-width:100%;padding:10px;
        font:inherit;color:var(--text);background:var(--surface);border:1px solid var(--border);border-radius:8px}
      #esa-paired-t-lab textarea{resize:vertical}
      #esa-paired-t-lab .esa-pt-fields{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:12px 0}
      #esa-paired-t-lab .esa-pt-controls{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}
      #esa-paired-t-lab .esa-pt-controls button{max-width:100%;white-space:normal}
      #esa-paired-t-lab [hidden]{display:none!important}
      #esa-paired-t-lab #esa-pt-error{color:#b42318;font-weight:650}
      #esa-paired-t-lab #esa-pt-plot{display:block;width:100%;height:auto;max-width:640px;margin:8px auto}
      #esa-paired-t-lab output{font-variant-numeric:tabular-nums}
      #esa-paired-t-lab .table-wrap{max-width:100%;overflow-x:auto}
      #esa-paired-t-lab :is(textarea,select,input,button):focus-visible{
        outline:2px solid var(--accent);outline-offset:2px}
      @media(max-width:650px){#esa-paired-t-lab .esa-pt-fields{grid-template-columns:minmax(0,1fr)}}
    </style>
    <script src="{{ '/js/paired-t-explorer.js' | relative_url }}" defer></script>

    <h2>The Sample Mean Difference</h2>

    <p>
      Let:
    </p>

    \[
\bar D=\frac1n\sum_{i=1}^n D_i
\]

    <p>
      denote the sample mean difference.
    </p>

    <p>
      This measures the average change observed in the sample.
    </p>

    <p>For the five displayed paired changes (5, 4, 4, 3, 5), the mean change is <strong>4.2</strong> and the sample standard deviation of changes is <strong>√0.7 ≈ 0.8367</strong>. The test concerns the population mean of within-person differences, not two unpaired group means.</p>
    <h2>The Standard Error</h2>

    <p>
      The standard error of the mean difference is:
    </p>

    \[
\widehat{\operatorname{SE}}(\bar D)=\frac{s_D}{\sqrt n}
\]

    <p>
      where:
    </p>

    <ul class="bullets">

      <li>s<sub>d</sub> = sample standard deviation of differences</li>

      <li>n = number of pairs</li>

    </ul>

    <h2>The Test Statistic</h2>

    <p>
      The paired t statistic is:
    </p>

    \[
t=\frac{\bar D-0}{s_D/\sqrt n}
\]

    <p>
      Since the null value is usually zero,
      the formula simplifies naturally.
    </p>

    <p>For the displayed sample, the standard error is 0.8367/√5 ≈ 0.3742, so the t statistic is about <strong>11.225</strong> under the zero-change null. The exact two-sided t(4) reference p-value is approximately <strong>0.00036</strong>, assuming the population of paired differences is normally distributed.</p>
    <h2>Degrees of Freedom</h2>

    <p>
      As with a one-sample t test:
    </p>

    \[
\nu=n-1
\]

    <p>
      where n represents the number of pairs.
    </p>

    <h2>When Pairing Helps</h2>

    <p>
      Taking differences removes what the two measurements of a pair have in common, such as stable differences between subjects.
    </p>

    <p>
      Each participant effectively serves as their own control.
    </p>

    <div class="concept-box">

      <strong>Benefit:</strong>

      <p>
        With a positive correlation within pairs, a paired design has a smaller standard error than two independent groups of the same size.
      </p>

    </div>

<p>Let σ be the standard deviation in each condition and ρ the correlation of the two measurements of one pair. Then</p>
\[
\operatorname{Var}(D_i)=2\sigma^2(1-\rho)
\]
<p>Two independent groups of the same size n correspond to ρ = 0. So pairing makes the estimate of the difference more precise <strong>only if the correlation is positive</strong>. Subjects who score high before usually score high after, and this is why before-and-after designs often gain a lot.</p>
<p><strong>Example.</strong> With σ = 10, n = 12 and ρ = 0.7, the standard error is 2.24 for pairs and 4.08 for independent groups.</p>
<p>Pairing also has a price: n − 1 degrees of freedom instead of 2n − 2. With 12 pairs and ρ = 0 the standard errors are equal, but the critical value is 2.201 instead of 2.074. A weak criterion for matching can therefore lose precision, and a negative correlation always does.</p>
<p>The choice belongs to the design. Data collected in pairs are analysed as pairs, whatever the observed correlation is.</p>
<div class="concept-box" id="esa-pair-lab" aria-labelledby="esa-pair-title" style="min-width:0;overflow-wrap:anywhere">
<h3 id="esa-pair-title">Interactive Lab: How Much Does Pairing Help?</h3>
<p>Both designs use the same number of measurements: n people measured twice, or two independent groups of n people. Power is computed exactly from the noncentral t distribution, for a two-sided test with α = 0.05.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:1rem">
<label>Number of pairs n
<input id="esa-pair-n" type="number" min="3" max="200" step="1" value="12" style="display:block;width:100%"></label>
<label>Standard deviation in each condition
<input id="esa-pair-sd" type="number" min="0.1" max="1000" step="any" value="10" style="display:block;width:100%"></label>
<label>True difference of the means
<input id="esa-pair-effect" type="number" min="-10000" max="10000" step="any" value="6" style="display:block;width:100%"></label>
<label>Correlation within pairs
<input id="esa-pair-rho" type="number" min="-0.9" max="0.95" step="any" value="0.7" style="display:block;width:100%"></label>
</div>
<p style="display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem">
<button type="button" class="btn btn-outline" id="esa-pair-zero">Zero correlation</button>
<button type="button" class="btn btn-outline" id="esa-pair-negative">Negative correlation</button>
<button type="button" class="btn btn-outline" id="esa-pair-reset">Reset</button>
</p>
<p id="esa-pair-status" role="status" aria-live="polite"></p>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Paired design and two independent groups">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>Paired design and two independent groups</caption>
<thead><tr><th scope="col">Result</th><th scope="col">Paired</th><th scope="col">Two groups</th></tr></thead>
<tbody id="esa-pair-table"></tbody>
</table>
</div>
<figure style="margin:0;max-width:460px">
<svg id="esa-pair-chart" viewBox="0 0 360 216" role="img" aria-label="Power by the correlation within pairs" style="width:100%;height:auto"></svg>
<figcaption>Blue line: power of the paired design. Dashed line: power of two independent groups, which does not depend on the correlation.</figcaption>
</figure>
</div>
<script src="/js/pairing-gain-lab.js" defer></script>


    <h2>When Should a Paired t Test Be Used?</h2>

    <p>
      Use a paired t test when observations are meaningfully linked.
    </p>

    <div class="example-box">

      <p>
        Before vs after treatment
      </p>

      <p>
        Same subject measured twice
      </p>

      <p>
        Matched individuals
      </p>

      <p>
        Repeated measurements
      </p>

    </div>

    <h2>When Should It Not Be Used?</h2>

    <p>
      If the two samples are unrelated,
      a paired t test is inappropriate.
    </p>

    <div class="example-box">

      <p>
        Comparing students from School A and School B
      </p>

      <p>
        Comparing independent treatment groups
      </p>

    </div>

    <p>
      Such situations require independent-sample procedures instead.
    </p>

    <h2>Assumptions</h2>

    <p>
      The paired t test assumes:
    </p>

    <ul class="bullets">

      <li>Pairs are meaningfully matched</li>

      <li>Differences are independent across pairs</li>

      <li>A normally distributed population of differences for exact small-sample t inference; a large-sample approximation may be used under suitable conditions</li>

      <li>Pairs are randomly sampled</li>

    </ul>

    <h2>Confidence Interval for Mean Difference</h2>

    <p>
      The corresponding confidence interval is:
    </p>

    \[
\bar D\pm t_{1-\alpha/2,\,n-1}\frac{s_D}{\sqrt n}
\]

    <p>
      This interval estimates plausible values for:
    </p>

    \[
\mu_D
\]

    <p>Applied to the five displayed pairs, the 95% Student-t interval is approximately <strong>[3.16, 5.24]</strong> for the mean after-minus-before change. This does not include zero.</p>
    <h2>Interpretation Example</h2>

    <p>
      For the five paired changes shown in the example above:
    </p>

    <div class="example-box">

      <p>
        Mean difference = 4.2
      </p>

      <p>
        two-sided p ≈ 0.00036 (for the five displayed pairs)
      </p>

    </div>

    <p>
      The conclusion is:
    </p>

    <div class="example-box">

      <p>
        There is strong evidence that the average change differs from zero.
      </p>
    </div>

    <p>
      The sign of the mean difference indicates whether the change is positive or negative.
    </p>

    <h2>Paired vs Independent Samples</h2>

    <div class="table-wrap">

      <table>
        <caption>Paired and independent t tests compared</caption>

        <thead>

          <tr>
            <th scope="col">Feature</th>
            <th scope="col">Paired t Test</th>
            <th scope="col">Independent t Test</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Observations linked?</td>
            <td>Yes</td>
            <td>No</td>
          </tr>

          <tr>
            <td>Analyzes differences?</td>
            <td>Yes</td>
            <td>No</td>
          </tr>

          <tr>
            <td>Uses one sample of differences?</td>
            <td>Yes</td>
            <td>No</td>
          </tr>

          <tr>
            <td>Groups independent?</td>
            <td>No</td>
            <td>Yes</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>The Bigger Picture</h2>

    <p>
      The paired t test extends the one-sample t test by applying it to differences created from matched observations.
    </p>

    <p>
      When the two measurements of a pair are positively correlated, the paired design gives more precise and more powerful inference.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        A paired t test evaluates whether the average difference within matched pairs equals zero. The test converts paired observations into a single sample of differences and then performs a one-sample t test on those differences.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      Many studies compare two entirely separate groups rather than matched observations.
    </p>

    <p>
      Examples include treatment versus control groups and comparisons between distinct populations.
    </p>

    <p>
      The next lesson introduces the two-sample t test for independent samples.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Paired data consist of matched observations</li>

        <li>The paired t test analyzes differences within pairs</li>

        <li>The parameter of interest is the population mean difference μd</li>

        <li>The null hypothesis usually states μd = 0</li>

        <li>The test statistic uses the sample of differences</li>

        <li>Degrees of freedom equal n − 1 where n is the number of pairs</li>

        <li>Pairing increases precision when the measurements within pairs are positively correlated</li>

        <li>The paired t test should only be used when observations are genuinely linked</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/inference/classical-tests/one-sample-t-test-for-mean/">
         ← Previous: One-Sample t Test for a Mean
      </a>

      <a class="btn"
         href="/inference/classical-tests/two-sample-t-test-independent/">
         Next: Two-Sample t Test (Independent Samples) →
      </a>

    </div>

  </div>

</section>