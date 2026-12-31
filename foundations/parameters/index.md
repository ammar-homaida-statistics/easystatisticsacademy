---
layout: default
title: Parameters
seo_title: Statistical Parameters in Foundations
description: Understanding what parameters are, why they are fixed but unknown, and why parameters cannot be directly observed.
permalink: /foundations/parameters/
section: foundations
lesson_order: 17
learning_resource: true
translation_pair: fnd-parameters
---

<meta name="esa-section" content="foundations">
<meta name="esa-lesson-title" content="Parameters">
<meta name="esa-lesson-url" content="/foundations/parameters/">

<a class="btn btn-primary" href="/foundations/sampling-variability/">
  Previous: Sampling Variability
</a>

<section class="hero hero-lesson">
  <div class="hero-card">
    <h1>Parameters</h1>
    <p><a href="/ar/foundations/parameters/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">
      A parameter is a numerical characteristic of a population.
      It is fixed for a given population, but typically unknown.
      Statistical inference exists to estimate parameters.
    </p>

    <p class="muted-mini">
      Section: <strong>Statistics Foundations</strong> • Lesson 17
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>What you will learn</h2>

    <ul class="bullets">
      <li>What a parameter represents in statistical reasoning.</li>
      <li>Why parameters are fixed but unknown.</li>
      <li>Common examples of population parameters.</li>
      <li>Why parameters cannot be directly observed.</li>
    </ul>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Why this topic matters</h2>

    <p>
      Statistical analysis is not primarily about describing samples.
      It is about learning about populations.
    </p>

    <p>
      The quantities we truly care about are population characteristics.
      These are called parameters.
    </p>

    <p>
      Confusing parameters with sample results leads to
      overconfidence and incorrect interpretation.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>What a parameter is</h2>

    <p>
      A <strong>parameter</strong> is a numerical summary
      describing a population.
    </p>

    <p>
      It refers to the entire set of units,
      not just the observed sample.
    </p>

    <p>
      Parameters exist conceptually even when they are not measured exactly.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Fixed but unknown</h2>

    <p>
      For a given population at a given time, a parameter has one true value.
    </p>

    <p>
      That value does not change from sample to sample.
    </p>

    <p>
      What changes is our estimate of it,
      not the parameter itself.
    </p>

    <p style="font-weight:600;">
      Parameter → Fixed<br>
      Statistic → Variable
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Examples of parameters</h2>

    <div style="margin:24px 0;">
      <div style="max-width:900px; margin:auto; overflow-x:auto;">
        <table style="width:100%; border-collapse:collapse; background:#ffffff; border-radius:10px; overflow:hidden; box-shadow:0 4px 10px rgba(0,0,0,0.05); font-size:14px;">
<caption>Common parameters and their meaning</caption>
          <thead style="background:#f1f3f5;">
            <tr>
              <th scope="col" style="padding:14px 16px; text-align:left; font-weight:600;">Parameter</th>
              <th scope="col" style="padding:14px 16px; text-align:left; font-weight:600;">Meaning</th>
            </tr>
          </thead>
          <tbody>
            <tr style="border-top:1px solid #e9ecef;">
              <td style="padding:12px 16px;">Population mean</td>
              <td style="padding:12px 16px;">Average value across entire population</td>
            </tr>
            <tr style="border-top:1px solid #e9ecef;">
              <td style="padding:12px 16px;">Population proportion</td>
              <td style="padding:12px 16px;">True fraction with a given characteristic</td>
            </tr>
            <tr style="border-top:1px solid #e9ecef;">
              <td style="padding:12px 16px;">Population variance</td>
              <td style="padding:12px 16px;">True variability within the population</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <p>
      These parameters summarize properties of the entire population,
      even when we do not know their exact values.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Notation</h2>

    <p>
      Parameters usually have Greek letters. The matching statistics usually have Latin letters or a hat.
    </p>

    <div class="table-wrap" tabindex="0" role="region" aria-label="Common parameters and the statistics that estimate them">
      <table style="display:table;min-width:0;white-space:normal">
        <caption>Parameters and matching statistics</caption>
        <thead><tr><th scope="col">Quantity</th><th scope="col">Parameter</th><th scope="col">Statistic</th></tr></thead>
        <tbody>
          <tr><td>Mean</td><td>μ</td><td>x̄</td></tr>
          <tr><td>Variance</td><td>σ²</td><td>s²</td></tr>
          <tr><td>Standard deviation</td><td>σ</td><td>s</td></tr>
          <tr><td>Proportion</td><td>p</td><td>p̂</td></tr>
          <tr><td>Correlation</td><td>ρ</td><td>r</td></tr>
        </tbody>
      </table>
    </div>

    <p>
      Notation varies. Some books write π for the population proportion and p for the sample proportion, so always check the definitions.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Worked example</h2>

    <p>
      A town has 12,000 voters, and 6,600 of them support a new park. The parameter is the population proportion:
    </p>

    <p>
      p = 6,600 / 12,000 = 0.55
    </p>

    <p>
      A reporter does not know this number. She asks a random sample of 400 voters, and 212 support the park. The statistic is:
    </p>

    <p>
      p̂ = 212 / 400 = 0.53
    </p>

    <p>
      Another sample of 400 voters would probably give another p̂. The value p = 0.55 would stay the same.
    </p>

    <p>
      If the population changes, the parameter can change too. The proportion among voters under 30, or among all voters next year, is a different parameter.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Why parameters are not directly observed</h2>

    <p>
      Observing a parameter exactly would require measuring
      every unit in the population.
    </p>

    <p>
      In most real-world situations, this is impossible
      due to cost, time, or conceptual infinity.
    </p>

    <p>
      Therefore, parameters remain unknown
      and must be estimated using samples.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Two kinds of parameters</h2>

    <ul class="bullets">
      <li><strong>Parameters of a real population:</strong> a full count of the population would reveal the value, as in the example above.</li>
      <li><strong>Parameters of a model:</strong> the probability of heads for a coin, or the slope of a regression line. No full count exists, because the model describes a process that could go on forever.</li>
    </ul>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Conceptual distinction</h2>

    <p>
      Parameters belong to populations.
    </p>

    <p>
      Statistics belong to samples.
    </p>

    <p>
      Inference connects the two.
    </p>
  </div>
</section>



<section class="section section-soft">
  <div class="content-narrow">
    <h2>Key idea to remember</h2>

    <p>
      A parameter is a fixed but unknown numerical characteristic
      of a population.
    </p>
  </div>
</section>



<section class="section section-next">
  <div class="content-narrow">
    <h2>Simple summary</h2>

    <p>
      Parameters describe populations.
      They do not change from sample to sample,
      but they are usually unknown.
      Statistical methods aim to estimate them.
    </p>
  </div>
</section>



<section class="section section-next">
  <div class="content-narrow">
    <h2>What comes next</h2>

    <p>
      The next lesson introduces <strong>statistics</strong>,
      explaining how sample summaries vary and how they are used
      to estimate unknown parameters.
    </p>

    <a class="btn btn-primary" href="/foundations/statistics/">
      Next: Statistics
    </a>
  </div>
</section>
