---
layout: default
title: What You Can and Cannot Do With Each Scale
description: Understanding valid comparisons, invalid operations, and common misuse of measurement scales in statistical analysis.
permalink: /foundations/what-you-can-and-cannot-do-with-each-scale/
section: foundations
lesson_order: 13
learning_resource: true
translation_pair: fnd-scale-operations
---

<meta name="esa-section" content="foundations">
<meta name="esa-lesson-title" content="What You Can and Cannot Do With Each Scale">
<meta name="esa-lesson-url" content="/foundations/what-you-can-and-cannot-do-with-each-scale/">

<a class="btn btn-primary" href="/foundations/measurement-scales/">
  Previous: Measurement Scales
</a>

<section class="hero hero-lesson">
  <div class="hero-card">
    <h1>What You Can and Cannot Do With Each Scale</h1>
    {% include lab-noscript.html %}

    <p><a href="/ar/foundations/what-you-can-and-cannot-do-with-each-scale/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">
      Measurement scales define which statistical operations are meaningful.
      Many analytical errors arise not from incorrect formulas,
      but from applying valid mathematics to invalid scales.
    </p>

    <p class="muted-mini">
      Section: <strong>Statistics Foundations</strong> • Lesson 13
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>What you will learn</h2>

    <ul class="bullets">
      <li>Which comparisons are valid for each scale.</li>
      <li>Which operations are invalid and why.</li>
      <li>Why software does not protect against misuse.</li>
      <li>Common real-world analytical mistakes.</li>
    </ul>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Allowed vs not allowed operations</h2>

    <div style="margin:24px 0;">
      <div style="max-width:1100px; margin:auto; overflow-x:auto;">
        <table style="width:100%; border-collapse:collapse; background:#ffffff; border-radius:10px; overflow:hidden; box-shadow:0 4px 10px rgba(0,0,0,0.05); font-size:14px;">
<caption>Valid and invalid operations for each scale</caption>
          <thead style="background:#f1f3f5;">
            <tr>
              <th scope="col" style="padding:14px 16px; text-align:left; font-weight:600;">Scale</th>
              <th scope="col" style="padding:14px 16px; text-align:left; font-weight:600;">Valid Operations</th>
              <th scope="col" style="padding:14px 16px; text-align:left; font-weight:600;">Invalid Operations</th>
            </tr>
          </thead>
          <tbody>
            <tr style="border-top:1px solid #e9ecef;">
              <td style="padding:12px 16px;"><strong>Nominal</strong></td>
              <td style="padding:12px 16px;">Equality, frequency, proportions, mode</td>
              <td style="padding:12px 16px;">Averaging, ordering, ratios</td>
            </tr>
            <tr style="border-top:1px solid #e9ecef;">
              <td style="padding:12px 16px;"><strong>Ordinal</strong></td>
              <td style="padding:12px 16px;">Ranking, median, percentiles</td>
              <td style="padding:12px 16px;">Meaningful differences, ratios</td>
            </tr>
            <tr style="border-top:1px solid #e9ecef;">
              <td style="padding:12px 16px;"><strong>Interval</strong></td>
              <td style="padding:12px 16px;">Addition, subtraction, mean</td>
              <td style="padding:12px 16px;">Meaningful ratios</td>
            </tr>
            <tr style="border-top:1px solid #e9ecef;">
              <td style="padding:12px 16px;"><strong>Ratio</strong></td>
              <td style="padding:12px 16px;">Addition, subtraction, mean, ratios</td>
              <td style="padding:12px 16px;">None of these operations</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Common invalid examples</h2>

    <h3>1. Averaging category codes</h3>
    <p>
      Suppose job categories are coded as:
      1 = Teacher, 2 = Engineer, 3 = Doctor.
    </p>
    <p>
      The mean of these codes has no meaningful interpretation.
    </p>

    <h3>2. Averaging ordinal satisfaction scores</h3>
    <p>
      Satisfaction levels (1–5) are ordinal.
      The difference between 1 and 2 may not equal the difference between 4 and 5.
    </p>
    <p>
      Means are often used, but interpretation must be cautious.
    </p>

    <h3>3. Ratio interpretation of temperature</h3>
    <p>
      20°C is not “twice as hot” as 10°C,
      because Celsius is an interval scale with arbitrary zero.
    </p>
    <p>
      The same two temperatures are 50°F and 68°F, a ratio of 1.36 instead of 2.
      In kelvin, a ratio scale, they are 283.15 K and 293.15 K, a ratio of 1.04.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Why software allows misuse</h2>

    <p>
      Statistical software performs numerical operations
      without understanding scale meaning.
    </p>

    <p>
      If ordinal values are stored as numbers,
      software will calculate means and correlations automatically.
    </p>

    <p>
      Valid interpretation depends on the analyst,
      not on the tool.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Conceptual principle</h2>

    <p>
      The rule is simple:
    </p>

    <p style="font-weight:600;">
      Mathematical possibility does not guarantee meaningful interpretation.
    </p>

    <p>
      Statistical reasoning requires understanding
      what numbers represent before operating on them.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Case study: which clinic has the happier patients?</h2>

    <p>Two clinics each ask 11 patients to rate their visit.</p>

    <div class="table-wrap" tabindex="0" role="region" aria-label="Number of patients who gave each answer in two clinics">
      <table style="display:table;min-width:0;white-space:normal">
        <caption>Answers in the two clinics</caption>
        <thead><tr><th scope="col">Answer</th><th scope="col">Clinic A</th><th scope="col">Clinic B</th></tr></thead>
        <tbody>
          <tr><td>Very poor</td><td>2</td><td>0</td></tr>
          <tr><td>Poor</td><td>1</td><td>2</td></tr>
          <tr><td>Fair</td><td>1</td><td>6</td></tr>
          <tr><td>Good</td><td>3</td><td>3</td></tr>
          <tr><td>Very good</td><td>4</td><td>0</td></tr>
        </tbody>
      </table>
    </div>

    <p>With the codes 1, 2, 3, 4, 5 the means are 39/11 = 3.55 for clinic A and 34/11 = 3.09 for clinic B. Clinic A looks better.</p>

    <p>Now suppose that “very poor” is much worse than “poor”, and use the codes 1, 6, 7, 8, 9. The order of the answers is the same. The means become 75/11 = 6.82 and 78/11 = 7.09. Clinic B looks better.</p>

    <p>The median answer does not change: “good” in clinic A and “fair” in clinic B. It uses only the order.</p>

    <div class="concept-box" id="esa-scale-lab" aria-labelledby="esa-scale-title" style="min-width:0;overflow-wrap:anywhere">
      <h3 id="esa-scale-title">Interactive explorer: change the codes, change the winner</h3>
      <p>Enter a code for each answer. The codes must increase, because the order is the only information an ordinal scale gives.</p>
      <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
        <label style="flex:1 1 110px">Very poor<input id="esa-scale-c1" type="number" min="0" max="100" step="1" value="1" style="display:block;width:100%;max-width:110px"></label>
        <label style="flex:1 1 110px">Poor<input id="esa-scale-c2" type="number" min="0" max="100" step="1" value="2" style="display:block;width:100%;max-width:110px"></label>
        <label style="flex:1 1 110px">Fair<input id="esa-scale-c3" type="number" min="0" max="100" step="1" value="3" style="display:block;width:100%;max-width:110px"></label>
        <label style="flex:1 1 110px">Good<input id="esa-scale-c4" type="number" min="0" max="100" step="1" value="4" style="display:block;width:100%;max-width:110px"></label>
        <label style="flex:1 1 110px">Very good<input id="esa-scale-c5" type="number" min="0" max="100" step="1" value="5" style="display:block;width:100%;max-width:110px"></label>
        <button type="button" class="btn" id="esa-scale-stretch">Codes 1, 6, 7, 8, 9</button>
        <button type="button" class="btn btn-outline" id="esa-scale-reset">Codes 1, 2, 3, 4, 5</button>
      </div>
      <p id="esa-scale-status" role="status" aria-live="polite"></p>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Mean code and median category of the two clinics">
        <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
          <caption>Results with the chosen codes</caption>
          <thead><tr><th scope="col">Clinic</th><th scope="col">Mean code</th><th scope="col">Median answer</th></tr></thead>
          <tbody id="esa-scale-table"></tbody>
        </table>
      </div>
    </div>
    <script src="/js/scale-coding-lab.js" defer></script>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>When can the winner change?</h2>

    <p>Compare how many patients gave each answer or a lower one. In clinic A the running counts are 2, 3, 4, 7, 11. In clinic B they are 0, 2, 8, 11, 11.</p>

    <p>Clinic A has more patients at the bottom (2 against 0) and fewer at or below “fair” (4 against 8). The running counts cross, so the choice of codes decides which mean is larger.</p>

    <p>If the running counts never cross, one group is at least as high at every level, and no increasing set of codes can reverse the order of the means. This check needs only the order of the answers.</p>
  </div>
</section>



<section class="section section-soft">
  <div class="content-narrow">
    <h2>Key idea to remember</h2>

    <p>
      Not every numerical calculation is meaningful.
      Measurement scale determines what comparisons and operations
      are valid.
    </p>
  </div>
</section>



<section class="section section-next">
  <div class="content-narrow">
    <h2>Simple summary</h2>

    <p>
      Nominal allows classification.
      Ordinal allows ranking.
      Interval allows meaningful differences.
      Ratio allows meaningful ratios.
      Violating these limits leads to invalid analysis.
    </p>
  </div>
</section>



<section class="section section-next">
  <div class="content-narrow">
    <h2>What comes next</h2>

    <p>
      The next lesson introduces <strong>populations</strong>,
      explaining why the population is often conceptual,
      rarely fully observed, and central to statistical inference.
    </p>

    <a class="btn btn-primary" href="/foundations/populations/">
      Next: Populations
    </a>
  </div>
</section>
