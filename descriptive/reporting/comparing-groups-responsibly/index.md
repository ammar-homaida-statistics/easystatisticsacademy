---
layout: default
title: "Comparing Groups Responsibly"
description: "How to compare groups fairly: center, spread and sample size together, absolute and relative differences, and crude versus standardized rates, with a lab."
permalink: /descriptive/reporting/comparing-groups-responsibly/
sidebar: false
learning_resource: true
translation_pair: rep-comparing-groups-responsibly
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function(){
  var KEY="esa_continue_descriptive_reporting_lesson_v0";
  try {
    localStorage.setItem(KEY,JSON.stringify({
    url:"/descriptive/reporting/comparing-groups-responsibly/",
    label:"Lesson 6 — Comparing Groups Responsibly",
    ts:Date.now()
  }));
  } catch (_) {
    // Progress is optional; denied/full storage must not interrupt lessons.
  }
})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Descriptive Statistics</span>
      <span class="badge">Block 7</span>
      <span class="badge">Reporting</span>
      <span class="badge">Comparison</span>
    </div>

    <h1>Comparing Groups Responsibly</h1>
{% include lab-noscript.html %}
    <p><a href="/ar/descriptive/reporting/comparing-groups-responsibly/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">
      Comparing groups is one of the most common statistical tasks,
      and one of the easiest to get wrong.
    </p>

    <p class="lead">
      Two groups can differ because of what you want to study,
      or because the groups are made up differently. This lesson shows how to tell the reader which.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/descriptive/reporting/reporting-graphs-properly/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/descriptive/reporting/association-not-causation/">
         Next: Association Is Not Causation →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section class="section">

  <div class="content-narrow">

    <h2>Compare Like with Like</h2>

    <p>Before you compare two groups, check four things:</p>

    <ul class="bullets">
      <li>Is the variable defined and measured in the same way in both groups?</li>
      <li>Do the figures cover the same period?</li>
      <li>Do the rates or percentages use the same kind of denominator?</li>
      <li>Are the groups similar in composition, for example in age?</li>
    </ul>

    <div class="concept-box">
      <strong>Key idea:</strong>
      <p>A fair comparison changes one thing at a time. If the groups also differ in something else that matters, say so or adjust for it.</p>
    </div>

    <h2>Report Center, Spread and Sample Size Together</h2>

    <p>Two classes take the same test:</p>

    <div class="table-wrap" tabindex="0" role="region" aria-label="Mean, standard deviation and size of two classes">
      <table style="display:table;min-width:0;white-space:normal">
        <caption>Test scores of two classes</caption>
        <thead><tr><th scope="col">Class</th><th scope="col">n</th><th scope="col">Mean</th><th scope="col">SD</th></tr></thead>
        <tbody>
          <tr><th scope="row">A</th><td>40</td><td>80</td><td>12</td></tr>
          <tr><th scope="row">B</th><td>40</td><td>75</td><td>6</td></tr>
        </tbody>
      </table>
    </div>

    <p>Class A has the higher mean, by 5 points. The means alone hide two facts:</p>

    <ul class="bullets">
      <li><strong>The classes overlap a lot.</strong> If scores are roughly normal, a random student from A beats a random student from B in only about 65% of pairs.</li>
      <li><strong>Class A also has more low scores.</strong> Under the same assumption about 4.8% of class A scores below 60, but only 0.6% of class B.</li>
    </ul>

    <div class="example-box">
      <p><strong>Weak:</strong> “Class A performed better than class B.”</p>
      <p><strong>Better:</strong> “Class A had a higher mean score than class B (80 vs 75 points, n = 40 each), but its scores varied twice as much (SD 12 vs 6).”</p>
    </div>

    <h2>Check the Shape Before Choosing the Summary</h2>

    <p>
      Use the same summary for both groups. If one group is strongly skewed, or has extreme values, report the median and IQR for both,
      or the mean and the median. The mean is not wrong for skewed data, but it answers a question about totals, not about a typical person.
      Side-by-side boxplots on one axis show center, spread and outliers at once.
    </p>

    <h2>Give Absolute and Relative Differences</h2>

    <p>Suppose a complication occurs in 2 of 1,000 patients with treatment X and in 3 of 1,000 with treatment Y.</p>

    <ul class="bullets">
      <li><strong>Absolute difference:</strong> 1 more case per 1,000 patients.</li>
      <li><strong>Relative difference:</strong> 3 / 2 = 1.5, so the rate is 50% higher.</li>
    </ul>

    <p>
      Both statements are true. “50% higher” alone sounds alarming and hides how rare the event is. Report both, with the rates themselves.
      Keep percent and percentage points apart: a rise from 20% to 25% is 5 percentage points, or 25% in relative terms.
    </p>

    <h2>Counts Are Not Rates</h2>

    <p>
      In one year, Region A records 72 cases of a disease and Region B records 128. Each region has 10,000 people,
      so the crude rates are 7.2 and 12.8 per 1,000. With equal populations the counts and the rates agree.
      With unequal populations only the rates can be compared.
    </p>

    <p>Region B looks worse. Now split both regions by age:</p>

    <div class="table-wrap" tabindex="0" role="region" aria-label="People, cases and rates per 1,000 in two regions by age">
      <table style="display:table;min-width:0;white-space:normal">
        <caption>Cases / people (rate per 1,000)</caption>
        <thead><tr><th scope="col">Age</th><th scope="col">Region A</th><th scope="col">Region B</th></tr></thead>
        <tbody>
          <tr><th scope="row">Under 65</th><td>24 / 8,000 (3.0)</td><td>8 / 4,000 (2.0)</td></tr>
          <tr><th scope="row">65 and over</th><td>48 / 2,000 (24.0)</td><td>120 / 6,000 (20.0)</td></tr>
          <tr><th scope="row">All ages</th><td>72 / 10,000 (7.2)</td><td>128 / 10,000 (12.8)</td></tr>
        </tbody>
      </table>
    </div>

    <p>
      In <strong>both</strong> age groups the rate is higher in Region A. Region B has the higher crude rate only because 60% of its people are 65 or over,
      against 20% in Region A, and the disease is far more common at that age. This reversal is an example of Simpson's paradox.
    </p>

    <h2>Standardized Rates</h2>

    <p>
      Direct standardization asks: what would each rate be if both regions had the same age structure?
      Choose one standard population and weight the age-specific rates by its shares:
    </p>

    \[
    \text{standardized rate} = \sum_g w_g\, r_g
    \]

    <p>
      Here r<sub>g</sub> is the rate in age group g and w<sub>g</sub> is the share of that group in the standard population.
      With both regions combined as the standard, 60% are under 65 and 40% are 65 or over:
    </p>

    <ul class="bullets">
      <li>Region A: 0.6 × 3 + 0.4 × 24 = 11.4 per 1,000</li>
      <li>Region B: 0.6 × 2 + 0.4 × 20 = 9.2 per 1,000</li>
    </ul>

    <p>Now Region A is higher, in line with both age groups. Three limits matter:</p>

    <ul class="bullets">
      <li>The standardized rate is an artificial number. Use it to compare groups, not to say how many cases a region has.</li>
      <li>Its size depends on the standard, so always name the standard population.</li>
      <li>It adjusts only for the variables you used. The regions may still differ in other ways.</li>
    </ul>

    <div class="concept-box" id="esa-rates-lab" aria-labelledby="esa-rates-title" style="min-width:0;overflow-wrap:anywhere">
      <h3 id="esa-rates-title">Interactive Explorer: Crude and Standardized Rates</h3>
      <p>Change the counts or the standard population. All rates are per 1,000 people.</p>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(230px,100%),1fr));gap:1rem">
        <fieldset style="min-width:0;margin:0"><legend>Region A</legend>
          <label style="display:block;margin:.4rem 0">People under 65
            <input id="esa-rates-a-yn" type="number" min="1" max="1000000" step="1" value="8000" style="display:block;width:100%;max-width:150px"></label>
          <label style="display:block;margin:.4rem 0">Cases under 65
            <input id="esa-rates-a-yc" type="number" min="0" max="1000000" step="1" value="24" style="display:block;width:100%;max-width:150px"></label>
          <label style="display:block;margin:.4rem 0">People 65 and over
            <input id="esa-rates-a-on" type="number" min="1" max="1000000" step="1" value="2000" style="display:block;width:100%;max-width:150px"></label>
          <label style="display:block;margin:.4rem 0">Cases 65 and over
            <input id="esa-rates-a-oc" type="number" min="0" max="1000000" step="1" value="48" style="display:block;width:100%;max-width:150px"></label>
        </fieldset>
        <fieldset style="min-width:0;margin:0"><legend>Region B</legend>
          <label style="display:block;margin:.4rem 0">People under 65
            <input id="esa-rates-b-yn" type="number" min="1" max="1000000" step="1" value="4000" style="display:block;width:100%;max-width:150px"></label>
          <label style="display:block;margin:.4rem 0">Cases under 65
            <input id="esa-rates-b-yc" type="number" min="0" max="1000000" step="1" value="8" style="display:block;width:100%;max-width:150px"></label>
          <label style="display:block;margin:.4rem 0">People 65 and over
            <input id="esa-rates-b-on" type="number" min="1" max="1000000" step="1" value="6000" style="display:block;width:100%;max-width:150px"></label>
          <label style="display:block;margin:.4rem 0">Cases 65 and over
            <input id="esa-rates-b-oc" type="number" min="0" max="1000000" step="1" value="120" style="display:block;width:100%;max-width:150px"></label>
        </fieldset>
      </div>
      <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end;margin-top:1rem">
        <label style="flex:1 1 200px">Share aged 65 and over in the standard population (%)
          <input id="esa-rates-share" type="number" min="0" max="100" step="5" value="40" style="width:100%;max-width:130px"></label>
        <button type="button" class="btn" id="esa-rates-cross">Load crossing rates</button>
        <button type="button" class="btn btn-outline" id="esa-rates-reset">Reset</button>
      </div>
      <p id="esa-rates-status" role="status" aria-live="polite"></p>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Rates per 1,000 people in both regions">
        <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
          <caption>Rates per 1,000 people</caption>
          <thead><tr><th scope="col">Rate</th><th scope="col">Region A</th><th scope="col">Region B</th></tr></thead>
          <tbody id="esa-rates-table"></tbody>
        </table>
      </div>
      <figure style="margin:0;max-width:420px">
        <svg id="esa-rates-chart" viewBox="0 0 360 230" role="img" aria-label="Standardized rate of both regions by the share of older people" style="width:100%;height:auto"></svg>
        <figcaption>Solid blue line: Region A. Dashed orange line: Region B. Dots: standardized rates at your share. Squares: crude rates, each at the region's own share of older people.</figcaption>
      </figure>
      <p><strong>Try this:</strong></p>
      <ul class="bullets">
        <li>Move the share from 40 to 10 and then to 90. The rates change a lot, but Region A stays higher, because it is higher in both age groups.</li>
        <li>Load the crossing rates. Region A is now higher under 65 and lower from 65 on, so the lines cross and the choice of standard decides the order. In that case report the age-specific rates.</li>
      </ul>
    </div>
    <script src="/js/rate-standardization-lab.js" defer></script>

    <h2>Small Groups Swing More</h2>

    <p>
      A percentage from a small group moves a lot by chance. If the true rate is 10%, samples of 20 people give a standard error of 6.7 percentage points,
      and samples of 2,000 give 0.67. The highest and the lowest rates in a ranking therefore often belong to the smallest groups.
      Show the group sizes, and be careful with rankings.
    </p>

    <h2>Choose Words That Match the Evidence</h2>

    <div class="table-wrap" tabindex="0" role="region" aria-label="Wording to avoid and better wording">
      <table style="display:table;min-width:0;white-space:normal">
        <caption>Wording for group comparisons</caption>
        <thead><tr><th scope="col">Avoid</th><th scope="col">Better</th></tr></thead>
        <tbody>
          <tr><td>“dramatically higher”</td><td>“5 points higher (80 vs 75)”</td></tr>
          <tr><td>“significantly different” without a test</td><td>“different in this sample”</td></tr>
          <tr><td>“the program raised scores”</td><td>“scores were higher in the program group”</td></tr>
          <tr><td>“twice the risk”</td><td>“2 vs 1 per 1,000”</td></tr>
        </tbody>
      </table>
    </div>

    <p>
      Whether a difference is large depends on the context. Five points may matter on a 100-point exam and mean nothing on a scale where scores
      of the same person vary by ten points from day to day.
    </p>

    <h2>Draw Comparisons Honestly</h2>

    <ul class="bullets">
      <li>Use the same axis and scale for all groups.</li>
      <li>Start bar charts at zero.</li>
      <li>Write the group sizes on the graph or in the caption.</li>
    </ul>

    <div class="concept-box">
      <strong>Checklist before you publish a comparison:</strong>
      <p>Same definition, same period, same denominator. Center, spread and n for every group. Absolute and relative difference. Composition checked or standardized, with the standard named. No causal words without a design that supports them.</p>
    </div>

    <p><small>Reference: Curtin, L. R., &amp; Klein, R. J. (1995). Direct standardization (age-adjusted death rates). <em>Statistical Notes</em>, no. 6, revised. National Center for Health Statistics.</small></p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">
        <li>Compare quantities with the same definition, period and denominator</li>
        <li>Report center, spread and sample size for every group</li>
        <li>Give absolute and relative differences together</li>
        <li>A crude rate mixes the risk in each subgroup with the composition of the group</li>
        <li>Standardized rates allow a fair comparison, but they depend on the chosen standard</li>
        <li>If subgroup rates cross, report them separately</li>
        <li>A difference between groups does not show its cause</li>
      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/descriptive/reporting/reporting-graphs-properly/">
         ← Previous: Reporting Graphs Properly
      </a>

      <a class="btn"
         href="/descriptive/reporting/association-not-causation/">
         Next: Association Is Not Causation →
      </a>

    </div>

  </div>

</section>
