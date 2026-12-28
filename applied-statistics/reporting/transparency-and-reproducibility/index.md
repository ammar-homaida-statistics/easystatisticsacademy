---
layout: default
title: "Transparency and Reproducibility"
description: "What to report and share so that others can check a result: participant flow, all planned analyses, changes to the plan, data, code, versions and random seeds."
permalink: /applied-statistics/reporting/transparency-and-reproducibility/
sidebar: false
learning_resource: true
translation_pair: transparency-and-reproducibility
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {
  const KEY = "esa_continue_applied_reporting_lesson_v0";
  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/reporting/transparency-and-reproducibility/",
      label: "Transparency and Reproducibility",
      ts: Date.now()
    }));
  } catch (_) {
    // Progress is optional; denied or full storage must not interrupt lessons.
  }
})();
</script>

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Applied Statistics</span>
      <span class="badge">Block 6</span>
      <span class="badge">Reporting</span>
      <span class="badge">Transparency</span>
    </div>

    <h1>Transparency and Reproduci<wbr>bility</h1>
    <p><a href="/ar/applied-statistics/reporting/transparency-and-reproducibility/" lang="ar" dir="rtl">اقرأ بالعربية: الشفافية وقابلية إعادة الإنتاج</a></p>

    <p class="lead">Readers can trust a result more when they can see how it was obtained.</p>
    <p class="lead">This lesson lists what to report and what to share.</p>

    <div class="hero-actions">
      <a class="btn" href="/applied-statistics/reporting/reporting-effect-sizes-and-confidence-intervals/">← Previous Lesson</a>
      <a class="btn btn-outline" href="/applied-statistics/practice/">Next Block: From Analysis to Practice →</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>Reproducible and Replicable</h2>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Term</th><th scope="col">Question</th></tr></thead>
<tbody>
<tr><td>Reproducible</td><td>Do the same data and code give the same numbers?</td></tr>
<tr><td>Replicable</td><td>Does a new study of the same question, with new data, give a consistent result?</td></tr>
</tbody>
</table>
</div>
<p>These meanings follow the National Academies (2019). Other authors sometimes use the two words differently, so define them when it matters.</p>
<p>Reproducible does not mean correct. A wrong analysis can be reproduced perfectly. But only a reproducible analysis can be checked.</p>
<h2>Show What Happened to Every Participant</h2>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Step</th><th scope="col">New method</th><th scope="col">Standard</th></tr></thead>
<tbody>
<tr><td>Assigned at random</td><td>50</td><td>50</td></tr>
<tr><td>Missed the exam</td><td>0</td><td>2</td></tr>
<tr><td>Analyzed</td><td>50</td><td>48</td></tr>
</tbody>
</table>
</div>
<p>If many people are missing, or if more are missing in one group, the comparison can be biased. The reader needs these numbers to judge the risk.</p>
<h2>Report Every Planned Analysis</h2>
<p>Suppose a study measures five independent outcomes and none of them is affected. The chance of at least one p-value below 0.05 is 1 − 0.95<sup>5</sup> = 23%. If only that outcome is reported, a chance finding looks like a discovery.</p>
<div class="example-box">
<p><strong>Better:</strong> “We measured five outcomes. The exam score was the primary outcome. Results for all five are in Table 2.”</p>
</div>
<h2>Separate Planned from Exploratory</h2>
<ul class="bullets">
<li>State the primary outcome and the main analysis that were chosen before the data were seen</li>
<li>If the study was registered, give the registration number</li>
<li>Describe every change to the plan, with its reason</li>
<li>Label analyses that were suggested by the data as exploratory</li>
</ul>
<p>Exploratory analyses are useful. They produce ideas for new studies. They become misleading only when they are presented as planned.</p>
<h2>Share What Others Need</h2>
<ul class="bullets">
<li>The data, or a clear statement of who can obtain them and how</li>
<li>A data dictionary: the name, meaning, unit and codes of each variable</li>
<li>The code, from the raw data to the tables and figures</li>
<li>The software and package versions</li>
</ul>
<p>Personal data must be protected. If the data cannot be shared, the code, the data dictionary and artificial example data can still show how the analysis works.</p>
<h2>Set and Report the Random Seed</h2>
<p>Methods such as the bootstrap use random numbers. This Python code computes a 95% percentile interval for a mean of 12 waiting times:</p>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Python code">
<pre><code>import numpy as np

x = np.array([12, 15, 9, 22, 17, 11,
              30, 14, 13, 19, 8, 25])
rng = np.random.default_rng(1)
draws = rng.choice(x, size=(2000, 12))
means = draws.mean(axis=1)
print(np.percentile(means, [2.5, 97.5]))
</code></pre>
</div>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Seed</th><th scope="col">95% interval</th></tr></thead>
<tbody>
<tr><td>1</td><td>13.00 to 20.00</td></tr>
<tr><td>2</td><td>12.92 to 20.00</td></tr>
<tr><td>3</td><td>12.75 to 20.00</td></tr>
</tbody>
</table>
</div>
<p>The same seed gives the same interval again, with the same software version. A different seed changes it slightly. If the change matters for the conclusion, use more bootstrap samples.</p>
<p>Do not try several seeds and report the most convenient one.</p>
<p>The seed does not make the method accurate. With 12 values the percentile interval is usually too short. In a simulation with 20,000 samples of 12 values, the 95% percentile interval contained the true mean in 91% of the samples from a normal population and in 87% of the samples from an exponential one. The t interval reached 95% and 91%. For these waiting times it runs from 12.0 to 20.5.</p>
<h2>Use a Reporting Guideline</h2>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Study</th><th scope="col">Guideline</th></tr></thead>
<tbody>
<tr><td>Randomized trial</td><td>CONSORT 2025, with 30 items</td></tr>
<tr><td>Observational study</td><td>STROBE, with 22 items</td></tr>
<tr><td>Statistical results</td><td>SAMPL</td></tr>
</tbody>
</table>
</div>
<p>The EQUATOR Network collects guidelines for many other designs. A guideline shows what to report. It does not repair a weak design.</p>
<p>References:</p>
<ul class="bullets">
<li>Hopewell, S., Chan, A.-W., Collins, G. S., et al. (2025). CONSORT 2025 statement: updated guideline for reporting randomised trials. <em>BMJ</em>, 389, e081123.</li>
<li>National Academies of Sciences, Engineering, and Medicine. (2019). <em>Reproducibility and Replicability in Science</em>. The National Academies Press.</li>
<li>von Elm, E., Altman, D. G., Egger, M., et al. (2007). The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. <em>The Lancet</em>, 370(9596), 1453–1457.</li>
</ul>
<p>See also <a href="/inference/interpretation-reporting/reproducibility-and-analysis-checklist/">Reproducibility and Analysis Checklist</a>.</p>

<div class="summary-box">
<h2>Lesson Takeaways</h2>
<ul class="bullets">
<li>Reproducible: same data and code. Replicable: a new study</li>
<li>Account for every participant</li>
<li>Report all planned outcomes, not only the significant ones</li>
<li>Label exploratory analyses</li>
<li>Share code, versions and the random seed</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/applied-statistics/reporting/reporting-effect-sizes-and-confidence-intervals/">← Previous: Reporting Effect Sizes and Confidence Intervals</a>
<a class="btn" href="/applied-statistics/practice/">Next Block: From Analysis to Practice →</a>
</div>

</div>

</section>
