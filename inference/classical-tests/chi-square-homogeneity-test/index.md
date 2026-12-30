---
layout: default
title: Chi-Square Test of Homogeneity
description: Learn how the chi-square test of homogeneity compares categorical distributions across multiple populations or groups.
permalink: /inference/classical-tests/chi-square-homogeneity-test/
learning_resource: true
translation_pair: chi-square-homogeneity
sidebar: false
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_inference_classical_tests_lesson_v0";

  try {
  localStorage.setItem(KEY, JSON.stringify({
    url: "/inference/classical-tests/chi-square-homogeneity-test/",
    label: "Chi-Square Test of Homogeneity",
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
      <span class="badge">Categorical Comparisons</span>
    </div>

    <h1>Chi-Square Test of Homogeneity</h1>
    <p><a href="/ar/inference/classical-tests/chi-square-homogeneity-test/" lang="ar" dir="rtl">النسخة العربية</a></p>

    <p class="lead">
      Researchers often want to compare categorical distributions across multiple populations or groups.
    </p>

    <p class="lead">
      The chi-square test of homogeneity evaluates whether different populations share the same distribution of a categorical variable.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/inference/classical-tests/chi-square-independence-test/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/inference/classical-tests/one-way-anova-f-test/">
         Next: One-Way ANOVA and the F Test →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>The Research Question</h2>

    <p>
      Suppose a company surveys customers in three cities and records their preferred product category.
    </p>

    <p>
      The question is:
    </p>

    <div class="example-box">

      <p>
        Do customer preferences have the same distribution across all cities?
      </p>
    </div>

    <p>
      Similar questions appear throughout statistics.
    </p>

    <ul class="bullets">

      <li>Do political preferences differ across regions?</li>

      <li>Do treatment outcomes differ across hospitals?</li>

      <li>Do purchasing patterns differ across age groups?</li>

      <li>Do product preferences differ across countries?</li>

    </ul>

    <h2>What Does Homogeneity Mean?</h2>

    <div class="concept-box">

      <strong>Homogeneity:</strong>

      <p>
        Multiple populations are homogeneous if they share the same categorical distribution.
      </p>

    </div>

    <p>
      The test evaluates whether observed differences between groups are larger than expected from random sampling variation.
    </p>

    <h2>The Hypotheses</h2>

    <div class="example-box">

      <p>
        H₀: All populations have the same categorical distribution.
      </p>

      <p>
        Hₐ: At least one population has a different distribution.
      </p>

    </div>

    <p>
      The alternative does not identify which population differs.
    </p>

    <p>
      It only indicates that a difference exists somewhere.
    </p>

    <h2>Example Data</h2>

    <p>
      Suppose customer preferences are recorded in three cities.
    </p>

    <div class="table-wrap">

      <table>
        <caption>Product preference in each city</caption>

        <thead>

          <tr>
            <th scope="col">City</th>
            <th scope="col">Product A</th>
            <th scope="col">Product B</th>
            <th scope="col">Product C</th>
            <th scope="col">Total</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>City 1</td>
            <td>40</td>
            <td>35</td>
            <td>25</td>
            <td>100</td>
          </tr>

          <tr>
            <td>City 2</td>
            <td>30</td>
            <td>45</td>
            <td>25</td>
            <td>100</td>
          </tr>

          <tr>
            <td>City 3</td>
            <td>50</td>
            <td>30</td>
            <td>20</td>
            <td>100</td>
          </tr>

          <tr>
            <td>Total</td>
            <td>120</td>
            <td>110</td>
            <td>70</td>
            <td>300</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>Observed Counts</h2>

    <p>
      The frequencies in the table are the observed counts:
    </p>

    
    <div class="esa-long-math" dir="ltr" role="region" tabindex="0" aria-label="Homogeneity mathematical formula 1">
\[
    O_{ij}=\text{observed frequency in row }i\text{ and column }j
    \]
</div>


    <p>
      These represent the actual data collected from the populations.
    </p>

    <h2>Expected Counts Under H₀</h2>

    <p>
      If all populations share the same distribution,
      expected counts are calculated using:
    </p>

    
    <div class="esa-long-math" dir="ltr" role="region" tabindex="0" aria-label="Homogeneity mathematical formula 2">
\[
    E_{ij}=\frac{(\text{row }i\text{ total})(\text{column }j\text{ total})}{N}
    \]
</div>


    <p>
      This formula is identical to the one used in the chi-square test of independence.
    </p>

    <h2>Example Expected Count</h2>

    <p>
      For City 1 and Product A:
    </p>

    
    <div class="esa-long-math" dir="ltr" role="region" tabindex="0" aria-label="Homogeneity mathematical formula 3">
\[
    E_{\text{City 1, Product A}}=\frac{100\times120}{300}=40
    \]
</div>


    <p>
      Under homogeneity, 40 observations would be expected in that cell.
    </p>

    <h2>The Chi-Square Statistic</h2>

    <p>
      The test statistic is:
    </p>

    
    <div class="esa-long-math" dir="ltr" role="region" tabindex="0" aria-label="Homogeneity mathematical formula 4">
\[
    \chi^2=\sum_{i=1}^{r}\sum_{j=1}^{c}\frac{(O_{ij}-E_{ij})^2}{E_{ij}}
    \]
</div>


    <p>
      The sum is computed across all cells in the table.
    </p>

    <h2>What Does χ² Measure?</h2>

    <p>
      The chi-square statistic measures how far the observed distributions are from what would be expected if all populations shared the same categorical pattern.
    </p>

    <div class="table-wrap">

      <table>
        <caption>Reading the size of the chi-square statistic</caption>

        <thead>
          <tr>
            <th scope="col">χ² Value</th>
            <th scope="col">Interpretation</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>Small</td>
            <td>Groups appear similar</td>
          </tr>

          <tr>
            <td>Large</td>
            <td>Evidence that distributions differ</td>
          </tr>

        </tbody>

      </table>

    </div>


    <!-- Batch #67 — Chi-square homogeneity explorer for independent populations. -->
    <section id="esa-homogeneity-lab" class="concept-box" aria-labelledby="esa-hom-title">
      <h2 id="esa-hom-title">Interactive Chi-Square Homogeneity Explorer</h2>
      <noscript><p class="esa-noscript" role="note">This interactive lab requires JavaScript. Without JavaScript the numbers shown are the fixed worked example; the formulas and interpretation in the lesson remain available.</p></noscript>
      <p>Compare the <strong>categorical distributions of independently sampled populations</strong>. Enter a contingency table with one population per row and one category per column. Use commas between nonnegative counts and a new line for each population (2–5 rows, 2–5 columns).</p>
      <label for="esa-hom-input">Observed counts in a population × category table</label>
      <textarea id="esa-hom-input" rows="4" spellcheck="false" aria-describedby="esa-hom-error esa-hom-warning" aria-invalid="false">40, 35, 25
30, 45, 25
50, 30, 20</textarea>
      <div class="esa-hom-controls">
        <button type="button" class="btn btn-outline" id="esa-hom-cities">Three cities example</button>
        <button type="button" class="btn btn-outline" id="esa-hom-balanced">Equal proportions</button>
        <button type="button" class="btn btn-outline" id="esa-hom-unequal">Unequal group sizes</button>
        <button type="button" class="btn btn-outline" id="esa-hom-sparse">Sparse counts</button>
      </div>
      <p id="esa-hom-error" role="alert" hidden></p>
      <section id="esa-hom-results" aria-live="polite" aria-atomic="true" aria-label="Chi-square homogeneity results">
        <h3>Within-population category percentages</h3>
        <svg id="esa-hom-chart" viewBox="0 0 620 210" role="img"
          aria-label="Within-population category percentages by group"></svg>
        <p class="muted-mini">Each cluster shows the share of a category <strong>within each population</strong>; bar colors identify populations 1–5 (teal, grey, purple, orange, blue). Percentage comparisons, not raw counts, reveal differences when group sizes vary.</p>
        <div class="table-wrap">
          <table id="esa-hom-table" aria-label="Observed and expected cell counts and chi-square contributions"></table>
        </div>
        <p><strong>Total N:</strong> <output id="esa-hom-n">300</output>.
          <strong>Pearson χ²:</strong> <output id="esa-hom-chi">8.896104</output>.
          <strong>df:</strong> <output id="esa-hom-df">4</output>.
          <strong>Upper-tail p-value:</strong> <output id="esa-hom-p">0.063750</output>.</p>
        <p id="esa-hom-warning" role="status" aria-live="polite">All expected cell counts are at least 5.</p>
        <p id="esa-hom-decision">At α = 0.05, do not reject equal categorical distributions.</p>
        <h3>Which cells drive the difference? Adjusted residuals</h3>
        <div class="table-wrap">
          <table id="esa-hom-residuals"><caption>Adjusted residual of each cell</caption></table>
        </div>
        <p id="esa-hom-residual-note">3 of 9 cells have |r| &gt; 2.</p>
      </section>
      <p class="muted-mini"><strong>Adjusted standardized residuals</strong> (Haberman, 1973): <strong>r = (O − E) / √(E (1 − row total/N)(1 − column total/N))</strong>. Under the null hypothesis each r is approximately standard normal in large samples, so |r| &gt; 2 points to cells that contribute most to a large χ². They are descriptive follow-ups, not a set of independent tests: with many cells, several |r| &gt; 2 can occur by chance, and the residuals inherit the same large-sample and independence assumptions as the overall test.</p>
      <p class="muted-mini">For cell <strong>i,j</strong>, the expected count under homogeneity is <strong>(row total × column total) / N</strong>. Each cell contributes <strong>(observed − expected)² / expected</strong> to Pearson's chi-square statistic. The reference degrees of freedom are <strong>(rows − 1)(columns − 1)</strong>; the p-value is the asymptotic upper tail, with no Yates continuity correction. Tables with an all-zero row or column are rejected because expected counts would vanish.</p>
      <p class="muted-mini"><strong>Assumptions and interpretation:</strong> independently selected groups and independent categorical observations, mutually exclusive exhaustive categories, and sufficiently large expected counts for the chi-square approximation. A small expected cell count is flagged but not silently removed. Do not treat a homogeneity design as proof of causality; the same Pearson statistic also appears in an independence test under a different sampling design.</p>
    </section>
    <style>
      #esa-homogeneity-lab{box-sizing:border-box;max-width:100%;min-width:0;overflow-wrap:anywhere}
      #esa-homogeneity-lab label{display:block;font-weight:650;margin-bottom:8px}
      #esa-homogeneity-lab textarea{display:block;box-sizing:border-box;width:100%;max-width:100%;min-width:0;
        resize:vertical;font:inherit;color:var(--text);background:var(--surface);border:1px solid var(--border);
        border-radius:8px;padding:12px}
      #esa-homogeneity-lab .esa-hom-controls{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}
      #esa-homogeneity-lab .esa-hom-controls button{max-width:100%;white-space:normal}
      #esa-homogeneity-lab [hidden]{display:none!important}
      #esa-homogeneity-lab #esa-hom-error{color:#b42318;font-weight:650}
      #esa-homogeneity-lab #esa-hom-warning{font-weight:600}
      #esa-homogeneity-lab #esa-hom-chart{display:block;width:100%;height:auto;max-width:650px;margin:auto}
      #esa-homogeneity-lab .table-wrap{max-width:100%;overflow-x:auto}
      #esa-homogeneity-lab table{font-variant-numeric:tabular-nums}
      #esa-homogeneity-lab .esa-hom-flag{font-weight:700}
      #esa-homogeneity-lab :is(textarea,button):focus-visible{outline:2px solid var(--accent);outline-offset:2px}
      @media(max-width:650px){#esa-homogeneity-lab .esa-hom-controls{flex-direction:column;align-items:stretch}}
    </style>
    <script src="{{ '/js/chi-square-homogeneity-explorer.js' | relative_url }}" defer></script>

    <h2>The Chi-Square Distribution</h2>

    <p>
      Under:
    </p>

    
    <div class="esa-long-math" dir="ltr" role="region" tabindex="0" aria-label="Homogeneity mathematical formula 5">
\[
    H_0:\ \text{all population category distributions are equal}
    \]
</div>


    <p>
      the test statistic follows a chi-square distribution approximately.
    </p>

    <p>
      Larger values correspond to stronger evidence against homogeneity.
    </p>

    <h2>Degrees of Freedom</h2>

    <p>
      For a table with:
    </p>

    <ul class="bullets">

      <li>r populations (rows)</li>

      <li>c categories (columns)</li>

    </ul>

    <p>
      the degrees of freedom are:
    </p>

    
    <div class="esa-long-math" dir="ltr" role="region" tabindex="0" aria-label="Homogeneity mathematical formula 6">
\[
    \operatorname{df}=(r-1)(c-1)
    \]
</div>


    <h2>Example</h2>

    <p>
      For the example above:
    </p>

    <div class="example-box">

      <p>
        3 rows × 3 columns
      </p>
    </div>

    <p>
      therefore:
    </p>

    
    <div class="esa-long-math" dir="ltr" role="region" tabindex="0" aria-label="Homogeneity mathematical formula 7">
\[
    \operatorname{df}=(3-1)(3-1)=4
    \]
</div>


    <h2>The p-Value</h2>

    <p>
      After computing:
    </p>

    <ul class="bullets">

      <li>χ²</li>

      <li>Degrees of freedom</li>

    </ul>

    <p>
      the p-value is obtained from the chi-square distribution.
    </p>

    <p>
      Small p-values indicate evidence that the distributions differ.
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

    <h2>Interpreting a Rejection</h2>

    <p>
      Rejecting:
    </p>

    
    <div class="esa-long-math" dir="ltr" role="region" tabindex="0" aria-label="Homogeneity mathematical formula 8">
\[
    H_0:\ \text{all populations have the same category proportions}
    \]
</div>


    <p>
      means the data provide evidence that at least one population has a different categorical distribution.
    </p>

    <p>
      Additional analysis may be required to identify where the differences occur.
    </p>

    <h2>Assumptions</h2>

    <ul class="bullets">

      <li>Independent random samples from each population</li>

      <li>Independent observations within samples</li>

      <li>Categorical outcomes</li>

      <li>Sufficiently large expected counts</li>

    </ul>

    <h2>Expected Count Guideline</h2>

    <p>
      A commonly used recommendation is:
    </p>

    <div class="example-box">

      <p>
        Expected counts should generally be at least 5.
      </p>
    </div>

    <p>
      This supports the validity of the chi-square approximation.
    </p>

    <h2>Homogeneity vs Independence</h2>

    <p>
      Mathematically, the chi-square test of homogeneity and the chi-square test of independence use identical calculations.
    </p>

    <p>
      The difference lies in the study design and research question.
    </p>

    <div class="table-wrap">

      <table>
        <caption>Independence test and homogeneity test compared</caption>

        <thead>

          <tr>
            <th scope="col">Feature</th>
            <th scope="col">Independence Test</th>
            <th scope="col">Homogeneity Test</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Research Question</td>
            <td>Are variables associated?</td>
            <td>Are distributions identical?</td>
          </tr>

          <tr>
            <td>Samples</td>
            <td>One population</td>
            <td>Multiple populations</td>
          </tr>

          <tr>
            <td>Calculations</td>
            <td>Same</td>
            <td>Same</td>
          </tr>

          <tr>
            <td>Degrees of Freedom</td>
            <td>Same formula</td>
            <td>Same formula</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>Applications</h2>

    <div class="example-box">

      <p>
        Consumer preference comparisons
      </p>

      <p>
        Election results across regions
      </p>

      <p>
        Educational outcome comparisons
      </p>

      <p>
        Medical treatment comparisons
      </p>

      <p>
        Market-segmentation studies
      </p>

    </div>

    <h2>The Bigger Picture</h2>

    <p>
      The chi-square test of homogeneity provides a powerful framework for comparing categorical distributions across populations.
    </p>

    <p>
      It extends categorical-data analysis beyond single populations and allows researchers to investigate differences among groups.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        The chi-square test of homogeneity evaluates whether multiple populations share the same categorical distribution. It compares observed counts to expected counts under the assumption of identical distributions and determines whether differences are larger than expected by chance.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      Many research questions involve comparing more than two population means rather than categorical distributions.
    </p>

    <p>
      Performing multiple t tests becomes inefficient and increases error rates.
    </p>

    <p>
      The next lesson introduces one-way ANOVA and the F test, the standard method for comparing means across several groups simultaneously.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>The test compares categorical distributions across multiple populations</li>

        <li>The null hypothesis states that all populations share the same distribution</li>

        <li>Expected counts use row totals, column totals, and the grand total</li>

        <li>The chi-square statistic measures overall discrepancy between observed and expected counts</li>

        <li>Degrees of freedom equal (r − 1)(c − 1)</li>

        <li>Small p-values suggest that distributions differ across populations</li>

        <li>The calculations are identical to the chi-square independence test</li>

        <li>The difference lies in the study design and research objective</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/inference/classical-tests/chi-square-independence-test/">
         ← Previous: Chi-Square Test of Independence
      </a>

      <a class="btn"
         href="/inference/classical-tests/one-way-anova-f-test/">
         Next: One-Way ANOVA and the F Test →
      </a>

    </div>

  </div>

</section>
<style>
.esa-long-math{box-sizing:border-box;min-width:0;max-width:100%;overflow-x:auto;direction:ltr}
.esa-long-math mjx-container[display="true"]{width:max-content;min-width:100%;text-align:left}
.esa-long-math:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
</style>
