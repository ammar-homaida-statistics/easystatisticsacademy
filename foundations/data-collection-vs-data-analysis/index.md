---
layout: default
title: Data Collection vs Data Analysis
description: Understanding why data collection comes before analysis, why analysis cannot fix bad data, and examples of irreparable data flaws.
permalink: /foundations/data-collection-vs-data-analysis/
section: foundations
lesson_order: 20
learning_resource: true
translation_pair: fnd-collection-vs-analysis
---

<meta name="esa-section" content="foundations">
<meta name="esa-lesson-title" content="Data Collection vs Data Analysis">
<meta name="esa-lesson-url" content="/foundations/data-collection-vs-data-analysis/">

<a class="btn btn-primary" href="/foundations/parameters-vs-statistics/">
  Previous: Parameters vs Statistics
</a>

<section class="hero hero-lesson">
  <div class="hero-card">
    <h1>Data Collection vs Data Analysis</h1>

    <p><a href="/ar/foundations/data-collection-vs-data-analysis/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">
      Data analysis is powerful, but it cannot create information that was never collected.
      This lesson clarifies the difference between data collection and data analysis, why
      collection must come first, and why serious collection flaws cannot be repaired later.
    </p>

    <p class="muted-mini">
      Section: <strong>Statistics Foundations</strong> • Lesson 20
    </p>
  </div>
</section>

<section class="section">
  <div class="content-narrow">
    <h2>What you will learn</h2>

    <ul class="bullets">
      <li>The difference between data collection and data analysis.</li>
      <li>Why collection logically precedes analysis.</li>
      <li>Which problems are “fixable” vs “irreparable”.</li>
      <li>Real-world examples where bad collection leads to wrong conclusions.</li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="content-narrow">
    <h2>Why this topic matters</h2>

    <p>
      Modern software makes analysis fast and accessible. That is useful,
      but it can also hide problems that happened earlier—during collection.
    </p>

    <p>
      When conclusions are wrong, the cause is often not the model or the formula.
      The cause is that the data does not represent what people think it represents.
    </p>

    <p>
      Understanding this distinction prevents misplaced trust in “clean-looking” outputs.
    </p>
  </div>
</section>

<section class="section">
  <div class="content-narrow">
    <h2>The fundamental difference</h2>

    <p>
      <strong>Data collection</strong> is the process that creates the dataset:
      who is observed, what is measured, and how values are recorded.
    </p>

    <p>
      <strong>Data analysis</strong> is what we do after collection:
      summarizing, visualizing, modeling, and drawing conclusions.
    </p>

    <p style="font-weight:600; margin-top:12px;">
      Collection determines what information exists. Analysis can only work with what exists.
    </p>
  </div>
</section>

<section class="section">
  <div class="content-narrow">
    <h2>Why collection comes first</h2>

    <p>
      Before any analysis is possible, collection decisions must be made.
      These decisions shape the meaning of every number in your dataset.
    </p>

    <ul class="bullets">
      <li><strong>Population:</strong> Who or what is the study about?</li>
      <li><strong>Sampling:</strong> How will units be selected (and who gets missed)?</li>
      <li><strong>Variables:</strong> What exactly will be measured or recorded?</li>
      <li><strong>Measurement:</strong> Which tools, instruments, or survey questions will be used?</li>
      <li><strong>Protocol:</strong> When, where, and under what conditions are measurements taken?</li>
    </ul>

    <p>
      Once data are collected, you cannot go back in time and apply a better design.
    </p>
  </div>
</section>

<section class="section">
  <div class="content-narrow">
    <h2>What analysis can fix (and what it cannot)</h2>

    <p>
      Some issues are “technical” and can be improved after collection:
      formatting problems, duplicate rows, obvious typos, or inconsistent labels.
    </p>

    <p>
      But many issues are “structural” and cannot be repaired by analysis:
      missing groups, biased measurement, or wrong variable definitions.
    </p>

    <p style="font-weight:600; margin-top:12px;">
      Cleaning can fix data <em>mess</em>. It cannot fix data <em>meaning</em>.
    </p>
  </div>
</section>

<section class="section">
  <div class="content-narrow">
    <h2>Why analysis cannot fix bad data</h2>

    <p>
      Statistical methods can reduce random noise. They cannot remove systematic flaws.
    </p>

    <p>
      If a key group was never observed, no formula can reconstruct it without outside information or strong assumptions.
      If measurements were poorly defined, no model can reinterpret them correctly.
    </p>

    <p style="font-weight:600;">
      Analysis reveals structure. It does not create missing truth.
    </p>
  </div>
</section>

<section class="section">
  <div class="content-narrow">
    <h2>Real-world examples of irreparable flaws</h2>

    <h3>Case 1: Biased online poll (selection bias)</h3>
    <p>
      A website asks readers to vote on an issue. The result looks precise (e.g., “82% agree”),
      but only visitors who chose to respond are included. The dataset does not represent the population.
    </p>

    <h3>Case 2: Leading survey question (measurement bias)</h3>
    <p>
      A question such as “Do you agree that this unfair policy harms citizens?”
      pushes respondents toward a particular answer. After collection, you cannot recover
      what responses would have been under neutral wording.
    </p>

    <h3>Case 3: Missing subpopulation (coverage problem)</h3>
    <p>
      A study samples only urban hospitals but generalizes to an entire country.
      Rural populations were never observed, so their characteristics cannot be estimated reliably.
    </p>

    <h3>Case 4: Biased instrument (systematic error)</h3>
    <p>
      A device that always reads 2 units too high produces a biased dataset.
      Increasing sample size does not fix the bias because the measurement process is wrong.
    </p>

    <h3>Case 5: A real instrument that erred more in one group</h3>
    <p>
      Pulse oximeters estimate the oxygen level in the blood through the skin.
      A 2020 study in one US hospital compared them with laboratory blood tests.
      Among readings that looked acceptable (92% to 96%), the laboratory value was in fact below 88%
      in 88 of 749 measurements from Black patients (11.7%)
      and in 99 of 2,778 measurements from White patients (3.6%).
    </p>
    <p>
      An analyst who sees only the oximeter readings cannot discover this.
      It became visible because a second, more accurate measurement was collected.
    </p>
  </div>
</section>

<section class="section">
  <div class="content-narrow">
    <h2>Irreparable flaws checklist</h2>

    <ul class="bullets">
      <li><strong>Ambiguous or leading questions</strong> that distort responses.</li>
      <li><strong>Non-representative sampling frames</strong> (who had a chance to be included?).</li>
      <li><strong>Missing entire segments</strong> of the target population.</li>
      <li><strong>Incorrect variable definitions</strong> (wrong meaning recorded permanently).</li>
      <li><strong>Systematic measurement bias</strong> from instruments or procedures.</li>
    </ul>

    <p>
      Once data are collected under these conditions, limitations remain even if the analysis is perfect.
    </p>
  </div>
</section>

<section class="section">
  <div class="content-narrow">
    <h2>Complexity does not equal correction</h2>

    <p>
      Advanced models do not automatically improve flawed data.
      Complex analysis applied to biased data often produces more sophisticated bias.
    </p>

    <p>
      Better conclusions usually come from better design:
      clear definitions, better sampling, better measurement, and better protocols.
    </p>
  </div>
</section>

<section class="section">
  <div class="content-narrow">
    <h2>A small picture: more data, same bias</h2>

    <p>An instrument reads 2 units too high. The true value is 70, and single readings vary with a standard deviation of 10.</p>

    <div class="table-wrap" tabindex="0" role="region" aria-label="Standard error and total error for three sample sizes when the bias is 2">
      <table style="display:table;min-width:0;white-space:normal">
        <caption>Error of the average reading</caption>
        <thead><tr><th scope="col">Readings</th><th scope="col">Standard error</th><th scope="col">Bias</th><th scope="col">Total error</th></tr></thead>
        <tbody>
          <tr><td>25</td><td>2.00</td><td>2.00</td><td>2.83</td></tr>
          <tr><td>100</td><td>1.00</td><td>2.00</td><td>2.24</td></tr>
          <tr><td>2,500</td><td>0.20</td><td>2.00</td><td>2.01</td></tr>
        </tbody>
      </table>
    </div>

    <p>The total error is √(bias² + standard error²). It cannot fall below the bias.</p>

    <figure style="margin:0;max-width:520px">
      <svg viewBox="0 0 360 170" role="img" aria-label="95% intervals around 72 for three sample sizes. The interval gets narrower, but the true value 70 is outside it for 100 and 2,500 readings." style="width:100%;height:auto" direction="ltr">
        <line x1="104" y1="12" x2="104" y2="132" stroke="#15803d" stroke-width="2"/>
        <line x1="172" y1="12" x2="172" y2="132" stroke="#c2410c" stroke-width="2" stroke-dasharray="5 4"/>
        <g stroke="currentColor" stroke-width="3"><line x1="38.7" y1="35" x2="305.3" y2="35"/><line x1="105.4" y1="72" x2="238.6" y2="72"/><line x1="158.7" y1="109" x2="185.3" y2="109"/></g>
        <g fill="currentColor"><circle cx="172" cy="35" r="4.5"/><circle cx="172" cy="72" r="4.5"/><circle cx="172" cy="109" r="4.5"/></g>
        <g fill="currentColor" font-size="12"><text x="312" y="39">25</text><text x="312" y="76">100</text><text x="312" y="113">2,500</text>
        <text x="104" y="150" text-anchor="middle">70</text><text x="172" y="150" text-anchor="middle">72</text></g>
      </svg>
      <figcaption>Average reading with its 95% interval for 25, 100 and 2,500 readings. Solid green line: true value 70. Dashed orange line: the value 72 that the instrument gives on average.</figcaption>
    </figure>

    <p>With 2,500 readings the interval is narrow and wrong. A reader who sees only the interval has no way to notice.</p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>When analysis can help</h2>

    <p>Some collection problems can be reduced later, but only with extra information:</p>

    <ul class="bullets">
      <li><strong>Unequal group shares:</strong> if every group was observed and the population shares are known, the groups can be weighted. This assumes that the people observed in each group represent their group.</li>
      <li><strong>A biased instrument:</strong> if some units were also measured with an accurate method, the readings can be calibrated.</li>
      <li><strong>Missing answers:</strong> methods for missing data can help if their assumptions about why answers are missing are reasonable.</li>
    </ul>

    <p>In each case the repair comes from information that somebody collected, not from the computation itself.</p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>References</h2>

    <ul class="bullets">
      <li>Sjoding, M. W., Dickson, R. P., Iwashyna, T. J., Gay, S. E., &amp; Valley, T. S. (2020). Racial bias in pulse oximetry measurement. <em>New England Journal of Medicine</em>, 383(25), 2477–2478.</li>
    </ul>
  </div>
</section>



<section class="section section-soft">
  <div class="content-narrow">
    <h2>Key idea to remember</h2>

    <p>
      Data quality is built during collection.
      Analysis cannot repair missing, biased, or wrongly measured information.
    </p>
  </div>
</section>

<section class="section section-next">
  <div class="content-narrow">
    <h2>Simple summary</h2>

    <p>
      Data collection creates the dataset and determines what information exists.
      Data analysis can only work with what was collected.
      Structural collection flaws cannot be undone by computation.
    </p>
  </div>
</section>

<section class="section section-next">
  <div class="content-narrow">
    <h2>What comes next</h2>

    <p>
      The next lesson introduces <strong>surveys</strong>—how they work, how wording changes answers,
      why sampling frames matter, and where response bias comes from.
    </p>

    <a class="btn btn-primary" href="/foundations/surveys/">
      Next: Surveys
    </a>
  </div>
</section>

<script>
  try {
    localStorage.setItem("esa:lastLesson", window.location.pathname);
  } catch (e) {}
</script>
