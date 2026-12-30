---
layout: default
title: One-Way ANOVA and the F Test
description: Learn how one-way ANOVA compares the means of three or more groups and uses the F statistic to determine whether meaningful differences exist.
permalink: /inference/classical-tests/one-way-anova-f-test/
sidebar: false
learning_resource: true
translation_pair: one-way-anova
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_inference_classical_tests_lesson_v0";

  try {
  localStorage.setItem(KEY, JSON.stringify({
    url: "/inference/classical-tests/one-way-anova-f-test/",
    label: "One-Way ANOVA (F Test for 3+ Means)",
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
      <span class="badge">ANOVA</span>
    </div>

    <h1>One-Way ANOVA and the F Test</h1>

    <p class="lead">
      Researchers often need to compare the means of three or more groups simultaneously.
    </p>

    <p class="lead">
      One-way Analysis of Variance (ANOVA) provides a systematic way to determine whether at least one population mean differs from the others.
    </p>
    <p><a href="/ar/inference/classical-tests/one-way-anova-f-test/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية</a></p>

    <div class="hero-actions">

      <a class="btn"
         href="/inference/classical-tests/chi-square-homogeneity-test/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/inference/classical-tests/post-hoc-tests-and-multiple-comparisons-preview/">
         Next: Post-Hoc Tests and Multiple Comparisons →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>The Problem with Multiple t Tests</h2>

    <p>
      Suppose researchers compare average exam scores from:
    </p>

    <ul class="bullets">

      <li>Teaching Method A</li>

      <li>Teaching Method B</li>

      <li>Teaching Method C</li>

      <li>Teaching Method D</li>

    </ul>

    <p>
      One possible approach is performing many pairwise t tests.
    </p>

    <p>
      However, repeated testing increases the probability of making at least one Type I error.
    </p>

    <div class="concept-box">

      <strong>Key motivation:</strong>

      <p>
        ANOVA tests the equality of all means with one test, so the Type I error rate for this overall question stays at α.
      </p>

    </div>

    <h2>What Does ANOVA Mean?</h2>

    <p>
      ANOVA stands for:
    </p>

    <div class="example-box">

      <p>
        Analysis of Variance
      </p>
    </div>

    <p>
      Although the goal is comparing means, the method works by analyzing sources of variation in the data.
    </p>

    <h2>The Research Question</h2>

    <p>
      Suppose there are:
    </p>

    
    \[
    k\ge2\quad\text{populations}
    \]


    <p>
      populations with means:
    </p>

    
    \[
    \mu_1,\mu_2,\ldots,\mu_k
    \]


    <p>
      We want to determine whether all means are equal.
    </p>

    <h2>The Hypotheses</h2>

    <p>
      The null hypothesis is:
    </p>

    
    \[
    H_0:\mu_1=\mu_2=\cdots=\mu_k
    \]


    <p>
      The alternative hypothesis is:
    </p>

    <div class="example-box">

      <p>
        Hₐ: At least one population mean differs.
      </p>
    </div>

    <p>
      Notice that ANOVA does not identify which mean differs.
    </p>

    <p>
      It only tests whether evidence of any difference exists.
    </p>

    <h2>The Core Idea</h2>

    <p>
      ANOVA compares two sources of variability:
    </p>

    <ul class="bullets">

      <li>Variation between group means</li>

      <li>Variation within groups</li>

    </ul>

    <p>
      The evidence against equal means grows with three things: the distance between the group means, a small variation within the groups, and the number of observations per group.
    </p>

    <h2>Between-Group Variation</h2>

    <p>
      Between-group variation measures how far group means are from the overall mean.
    </p>

    <p>
      Large between-group variation suggests population means may differ.
    </p>

    <h2>Within-Group Variation</h2>

    <p>
      Within-group variation measures natural variability among observations inside each group.
    </p>

    <p>
      This variation is expected even when all population means are equal.
    </p>

    <h2>The ANOVA Logic</h2>

    <div class="concept-box">

      <strong>Interpretation:</strong>

      <p>
        If the group means lie further apart than their own sampling variation would produce, random sampling alone is an unlikely explanation. A group mean varies much less than a single observation: its variance is σ²/n. The means can therefore differ by far less than the observations within a group and still give strong evidence.
      </p>

      <p>
        <strong>Example.</strong> Three sample means are 0, 0.2 and 0.4, and the standard deviation within each group is 1. The variance of the three means is only 0.04. With n = 10 per group, F = 10 × 0.04 / 1 = 0.4 (p = 0.67). With n = 200 per group, F = 200 × 0.04 / 1 = 8 (p = 0.0004).
      </p>

    </div>

    <h2>The F Statistic</h2>

    <p>
      ANOVA summarizes this comparison using:
    </p>

    
    \[
    F=\frac{\operatorname{MS}_{\text{between}}}{\operatorname{MS}_{\text{within}}}
    \]


    <p>
      The F statistic is a ratio of two variance estimates. MS between already contains the group sizes. If all population means are equal, both estimate σ², and F varies around 1.
    </p>

    <h2>Interpreting F</h2>

    <div class="table-wrap">

      <table>
        <caption>Reading values of the F statistic</caption>

        <thead>
          <tr>
            <th scope="col">F Value</th>
            <th scope="col">Interpretation</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>Near 1</td>
            <td>Evidence consistent with equal means</td>
          </tr>

          <tr>
            <td>Moderately large</td>
            <td>Some evidence of differences</td>
          </tr>

          <tr>
            <td>Very large</td>
            <td>Strong evidence against H₀</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      No fixed value of F counts as large. The reference is the F distribution with the two degrees of freedom of the study. For three groups, F = 4 gives p = 0.079 with 9 observations in total and p = 0.019 with 300.
    </p>

    <h2>Example Dataset</h2>

    <p>
      Suppose average scores are observed for three teaching methods.
    </p>

    <div class="table-wrap">

      <table>
        <caption>Sample mean of each group</caption>

        <thead>
          <tr>
            <th scope="col">Group</th>
            <th scope="col">Sample Mean</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>A</td>
            <td>72</td>
          </tr>

          <tr>
            <td>B</td>
            <td>81</td>
          </tr>

          <tr>
            <td>C</td>
            <td>85</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      ANOVA evaluates whether these observed differences are larger than expected from random sampling variation.
    </p>


    <h2>Worked Example and Effect Size</h2>
    <p>The laboratory below starts with three small groups: A = {4, 5, 6}, B = {5, 6, 7} and C = {8, 9, 10}. The group means are 5, 6 and 9, and the grand mean is 60/9 ≈ 6.667.</p>
    <div class="esa-anova-equation" role="region" tabindex="0" aria-label="Worked ANOVA example" dir="ltr">
    \[
    SS_B=3\left[(5-\tfrac{20}{3})^2+(6-\tfrac{20}{3})^2+(9-\tfrac{20}{3})^2\right]=26,\quad SS_W=6,\quad
    F=\frac{26/2}{6/6}=13,\quad p=P(F_{2,6}\ge13)\approx0.006592 .
    \]
    </div>
    <p>The effect size \(\eta^2=SS_B/SS_T\), here 26/32 = 0.8125, is the share of the total sample variation associated with group membership. It is descriptive and biased upward in small samples, so interpret it together with the sample size. With only two groups, the F test is equivalent to the pooled two-sample t test because \(F=t^2\).</p>
    <!-- Batch #65 — One-way ANOVA educational explorer -->
    <section id="esa-anova-lab" class="concept-box" aria-labelledby="esa-anova-title">
      <h2 id="esa-anova-title">Interactive One-Way ANOVA Explorer</h2>
      {% include lab-noscript.html %}
      <p>Enter <strong>individual sample observations</strong> for three independent groups. Compare between-group and within-group variation, including unequal sample sizes, using the classical pooled-variance one-way ANOVA.</p>
      <div class="esa-anova-fields">
        <div><label for="esa-anova-a">Group A observations</label><textarea id="esa-anova-a" rows="2" spellcheck="false" aria-invalid="false" aria-describedby="esa-anova-error">4, 5, 6</textarea></div>
        <div><label for="esa-anova-b">Group B observations</label><textarea id="esa-anova-b" rows="2" spellcheck="false" aria-invalid="false" aria-describedby="esa-anova-error">5, 6, 7</textarea></div>
        <div><label for="esa-anova-c">Group C observations</label><textarea id="esa-anova-c" rows="2" spellcheck="false" aria-invalid="false" aria-describedby="esa-anova-error">8, 9, 10</textarea></div>
      </div>
      <div class="esa-anova-controls">
        <button class="btn btn-outline" type="button" id="esa-anova-reset">Reset example</button>
        <button class="btn btn-outline" type="button" id="esa-anova-equal">Same group means</button>
        <button class="btn btn-outline" type="button" id="esa-anova-unequal">Unequal group sizes</button>
        <button class="btn btn-outline" type="button" id="esa-anova-constant">Zero within-group variation</button>
      </div>
      <p id="esa-anova-error" role="alert" hidden></p>
      <section id="esa-anova-results" aria-label="ANOVA results" role="status" aria-live="polite" aria-atomic="true">
        <h3>Observed data and means</h3>
        <svg id="esa-anova-chart" viewBox="0 0 410 220" role="img" aria-label="Observed sample points and group means"></svg>
        <div class="table-wrap"><table><caption>Descriptive summaries by group (SD uses n−1)</caption>
          <thead><tr><th scope="col">Group</th><th scope="col">n</th><th scope="col">Mean</th><th scope="col">Sample SD</th></tr></thead>
          <tbody id="esa-anova-groups"></tbody></table></div>
        <div class="table-wrap"><table><caption>One-way ANOVA decomposition</caption>
          <thead><tr><th scope="col">Source</th><th scope="col">Sum of squares</th><th scope="col">df</th><th scope="col">Mean square</th></tr></thead>
          <tbody>
            <tr><th scope="row">Between</th><td><output id="esa-anova-ssb">26.000000</output></td><td><output id="esa-anova-dfb">2</output></td><td><output id="esa-anova-msb">13.000000</output></td></tr>
            <tr><th scope="row">Within</th><td><output id="esa-anova-ssw">6.000000</output></td><td><output id="esa-anova-dfw">6</output></td><td><output id="esa-anova-msw">1.000000</output></td></tr>
          </tbody></table></div>
        <p><strong>F-statistic:</strong> <output id="esa-anova-f">13.000000</output> <strong>Upper-tail p-value:</strong> <output id="esa-anova-p">0.006592</output></p>
        <p><strong>Welch's ANOVA (unequal variances):</strong> F = <output id="esa-anova-welch-f" dir="ltr">11.142857</output>, df = <output id="esa-anova-welch-df" dir="ltr">2, 4.0000</output>, p = <output id="esa-anova-welch-p" dir="ltr">0.023157</output></p>
        <p id="esa-anova-decision">For α=0.05, reject equal population means if the assumptions hold.</p>
      </section>
      <div class="esa-anova-equation" role="region" tabindex="0" aria-label="ANOVA mean square and F formulas" dir="ltr">
        \[
        SS_B=\sum_{j=1}^{k}n_j(\bar x_j-\bar x)^2,\quad
        SS_W=\sum_{j=1}^{k}\sum_{i=1}^{n_j}(x_{ij}-\bar x_j)^2,\quad
        F=\frac{SS_B/(k-1)}{SS_W/(N-k)}.
        \]
      </div>
      <p class="muted-mini">The chart displays the observations (dots) and sample means (short horizontal bars), not uncertainty intervals. The p-value is the <strong>F-distribution upper tail</strong> with df = (k−1, N−k). Classical F inference assumes independent observations, normal errors in each group and equal population variances. Those assumptions cannot be verified from this toy example. Rejection does not establish causality or determine which group differs.</p>
    </section>
    <style>
      #esa-anova-lab{max-width:100%;min-width:0;overflow-wrap:anywhere}
      #esa-anova-lab .esa-anova-fields{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
      #esa-anova-lab label{display:block;font-weight:650;margin-bottom:6px}
      #esa-anova-lab textarea{box-sizing:border-box;display:block;max-width:100%;width:100%;min-width:0;resize:vertical;
        background:var(--surface);color:var(--text);border:1px solid var(--border);border-radius:8px;padding:9px;font:inherit}
      #esa-anova-lab .esa-anova-controls{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}
      #esa-anova-lab .esa-anova-controls button{max-width:100%;white-space:normal}
      #esa-anova-lab [hidden]{display:none!important}
      #esa-anova-lab #esa-anova-error{font-weight:650;color:#b42318}
      #esa-anova-lab #esa-anova-chart{display:block;width:100%;max-width:560px;height:auto;margin:8px auto}
      #esa-anova-lab :is(textarea,button):focus-visible,.esa-anova-equation:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
      .esa-anova-equation{max-width:100%;overflow-x:auto;direction:ltr}
      .esa-anova-equation mjx-container[display="true"]{width:max-content;min-width:100%;text-align:left}
      #esa-anova-lab output{font-variant-numeric:tabular-nums}
      @media(max-width:650px){#esa-anova-lab .esa-anova-fields{grid-template-columns:minmax(0,1fr)}}
    </style>
    <script src="{{ '/js/one-way-anova-explorer.js' | relative_url }}" defer></script>

    <h2>The ANOVA Table</h2>

    <p>
      Results are commonly summarized in an ANOVA table.
    </p>

    <div class="table-wrap">

      <table>
        <caption>ANOVA table: sums of squares, degrees of freedom and mean squares</caption>

        <thead>

          <tr>
            <th scope="col">Source</th>
            <th scope="col">SS</th>
            <th scope="col">df</th>
            <th scope="col">MS</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Between Groups</td>
            <td>SSB</td>
            <td>k − 1</td>
            <td>MSB</td>
          </tr>

          <tr>
            <td>Within Groups</td>
            <td>SSW</td>
            <td>N − k</td>
            <td>MSW</td>
          </tr>

          <tr>
            <td>Total</td>
            <td>SST</td>
            <td>N − 1</td>
            <td>—</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>Degrees of Freedom</h2>

    <p>
      ANOVA uses two degrees-of-freedom values:
    </p>

    <ul class="bullets">

      <li>Numerator: k − 1</li>

      <li>Denominator: N − k</li>

    </ul>

    <p>
      where:
    </p>

    <ul class="bullets">

      <li>k = number of groups</li>

      <li>N = total sample size</li>

    </ul>

    <h2>The F Distribution</h2>

    <p>
      Under:
    </p>

    
    \[
    H_0:\mu_1=\mu_2=\cdots=\mu_k
    \]


    <p>
      the test statistic follows an F distribution.
    </p>

    <p>
      The F distribution:
    </p>

    <ul class="bullets">

      <li>Takes no negative values</li>

      <li>Is right-skewed</li>

      <li>Depends on two degrees-of-freedom values</li>

    </ul>

    <h2>The p-Value</h2>

    <p>
      Once the F statistic is computed, the p-value is obtained from the F distribution.
    </p>

    <p>
      Large F values produce small p-values.
    </p>

    <h2>Decision Rule</h2>

    <div class="concept-box">

      <strong>Decision Rule:</strong>

      <p>
        Reject H₀ if p ≤ α.
      </p>

      <p>
        Fail to reject H₀ if p > α.
      </p>

    </div>

    <h2>What Does Rejection Mean?</h2>

    <p>
      Rejecting:
    </p>

    
    \[
    H_0:\mu_1=\mu_2=\cdots=\mu_k
    \]


    <p>
      means the data provide evidence that at least one population mean differs.
    </p>

    <p>
      ANOVA alone does not reveal which groups differ.
    </p>

    <h2>Assumptions</h2>

    <p>
      One-way ANOVA assumes:
    </p>

    <ul class="bullets">

      <li>Independent observations</li>

      <li>Random sampling</li>

      <li>Approximately normal populations</li>

      <li>Equal population variances across groups</li>

    </ul>

    <h2>Why Equal Variances Matter</h2>

    <p>
      ANOVA compares sources of variation.
    </p>

    <p>
      Severe differences in population variances can affect the reliability of the F test.
    </p>

    <p>
      Alternative procedures exist when this assumption is violated. <strong>Welch's ANOVA</strong> (Welch, 1951) weights each group mean by \(w_i=n_i/s_i^2\) instead of pooling the variances:
    </p>
    <div class="esa-anova-equation" role="region" tabindex="0" aria-label="Welch's ANOVA" dir="ltr">
    \[
    F_W=\frac{\sum_i w_i(\bar x_i-\tilde x)^2/(k-1)}{1+\frac{2(k-2)}{k^2-1}\Lambda},\quad
    \tilde x=\frac{\sum_i w_i\bar x_i}{\sum_i w_i},\quad
    \Lambda=\sum_i\frac{(1-w_i/\sum_j w_j)^2}{n_i-1},\quad
    \nu_2=\frac{k^2-1}{3\Lambda}.
    \]
    </div>
    <p>
      \(F_W\) is compared with an F distribution with \(k-1\) and \(\nu_2\) degrees of freedom, where \(\nu_2\) is usually not an integer. With two groups, \(F_W\) equals the square of Welch's t statistic. Simulation studies show that Welch's test keeps its type I error rate close to \(\alpha\) under unequal variances, especially with unequal group sizes, while losing little power when variances are equal; many statisticians therefore use it by default. It still assumes independent, approximately normal observations, and it is undefined if a group has zero sample variance. The laboratory below reports both tests; choose one before seeing the data rather than reporting whichever p-value is smaller.
    </p>

    <h2>ANOVA vs Multiple t Tests</h2>

    <div class="table-wrap">

      <table>
        <caption>Several t tests and one ANOVA compared</caption>

        <thead>

          <tr>
            <th scope="col">Feature</th>
            <th scope="col">Multiple t Tests</th>
            <th scope="col">ANOVA</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Compares many groups</td>
            <td>Inefficient</td>
            <td>Yes</td>
          </tr>

          <tr>
            <td>Controls overall Type I error</td>
            <td>Poorly</td>
            <td>Yes</td>
          </tr>

          <tr>
            <td>Single global test</td>
            <td>No</td>
            <td>Yes</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>Common Applications</h2>

    <div class="example-box">

      <p>
        Comparing teaching methods
      </p>

      <p>
        Comparing medical treatments
      </p>

      <p>
        Comparing manufacturing processes
      </p>

      <p>
        Comparing marketing strategies
      </p>

      <p>
        Comparing regional outcomes
      </p>

    </div>

    <h2>The Bigger Picture</h2>

    <p>
      One-way ANOVA generalizes the two-sample t test to situations involving three or more groups.
    </p>

    <p>
      Instead of comparing groups individually, it evaluates all groups simultaneously using the ratio of between-group variation to within-group variation.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        One-way ANOVA tests whether multiple population means are equal. It uses the F statistic to compare between-group variation to within-group variation and determines whether observed mean differences are larger than expected by chance.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      A significant ANOVA result indicates that at least one group differs.
    </p>

    <p>
      However, it does not identify which specific groups are different.
    </p>

    <p>
      The next lesson introduces post-hoc tests and multiple-comparison procedures that help locate those differences while controlling error rates.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>One-way ANOVA compares three or more population means</li>

        <li>The null hypothesis states that all population means are equal</li>

        <li>The F statistic compares between-group variation to within-group variation</li>

        <li>For given degrees of freedom, larger F values indicate stronger evidence against equal means</li>

        <li>A significant result is evidence that at least one mean differs, not proof</li>

        <li>ANOVA does not identify which groups differ</li>

        <li>The method controls overall Type I error better than multiple t tests</li>

        <li>The F distribution depends on numerator and denominator degrees of freedom</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/inference/classical-tests/chi-square-homogeneity-test/">
         ← Previous: Chi-Square Test of Homogeneity
      </a>

      <a class="btn"
         href="/inference/classical-tests/post-hoc-tests-and-multiple-comparisons-preview/">
         Next: Post-Hoc Tests and Multiple Comparisons →
      </a>

    </div>

  </div>

</section>