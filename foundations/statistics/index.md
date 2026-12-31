---
layout: default
title: Statistics
seo_title: "What Is a Statistic? Definition and Examples"
description: Understanding what statistics are, why they vary, and how sample summaries relate to population truths.
permalink: /foundations/statistics/
section: foundations
lesson_order: 18
learning_resource: true
translation_pair: fnd-statistics
---

<meta name="esa-section" content="foundations">
<meta name="esa-lesson-title" content="Statistics">
<meta name="esa-lesson-url" content="/foundations/statistics/">

<a class="btn btn-primary" href="/foundations/parameters/">
  Previous: Parameters
</a>

<section class="hero hero-lesson">
  <div class="hero-card">
    <h1>Statistics</h1>
    <p><a href="/ar/foundations/statistics/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">
      A statistic is a numerical summary computed from a sample.
      Because samples vary, statistics vary.
      They provide evidence about population parameters.
    </p>

    <p class="muted-mini">
      Section: <strong>Statistics Foundations</strong> • Lesson 18
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>What you will learn</h2>

    <ul class="bullets">
      <li>What statistics represent in statistical reasoning.</li>
      <li>Why statistics are random rather than fixed.</li>
      <li>How statistics relate to population parameters.</li>
      <li>Why statistics provide evidence, not certainty.</li>
    </ul>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>What a statistic is</h2>

    <p>
      A <strong>statistic</strong> is a numerical summary
      calculated from sample data.
    </p>

    <p>
      It describes what is observed in the sample,
      not the entire population.
    </p>

    <p>
      Common examples include:
    </p>

    <ul class="bullets">
      <li>Sample mean</li>
      <li>Sample proportion</li>
      <li>Sample variance</li>
      <li>Sample correlation</li>
    </ul>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Statistics are random</h2>

    <p>
      A statistic depends on which observations
      happen to be included in the sample.
    </p>

    <p>
      If we draw a different sample,
      we compute a different statistic.
    </p>

    <p style="font-weight:600;">
      Different sample → Different statistic.
    </p>

    <p>
      For this reason, statistics are treated conceptually
      as random variables.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Statistic vs estimate</h2>

    <p>
      The <strong>statistic</strong> is the rule or formula applied to data
      (for example, the sample mean formula).
    </p>

    <p>
      The <strong>estimate</strong> is the numerical value obtained
      from a particular sample.
    </p>

    <p>
      In practice, people often use the word “statistic”
      to refer to both the rule and the computed value.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Statistics vs parameters</h2>

    <div style="margin:24px 0;">
      <div style="max-width:900px; margin:auto; overflow-x:auto;">
        <table style="width:100%; border-collapse:collapse; background:#ffffff; border-radius:10px; overflow:hidden; box-shadow:0 4px 10px rgba(0,0,0,0.05); font-size:14px;">
<caption>Parameters and statistics compared</caption>
          <thead style="background:#f1f3f5;">
            <tr>
              <th scope="col" style="padding:14px 16px; text-align:left; font-weight:600;">Parameter</th>
              <th scope="col" style="padding:14px 16px; text-align:left; font-weight:600;">Statistic</th>
            </tr>
          </thead>
          <tbody>
            <tr style="border-top:1px solid #e9ecef;">
              <td style="padding:12px 16px;">Describes a population</td>
              <td style="padding:12px 16px;">Describes a sample</td>
            </tr>
            <tr style="border-top:1px solid #e9ecef;">
              <td style="padding:12px 16px;">Fixed (but unknown)</td>
              <td style="padding:12px 16px;">Varies from sample to sample</td>
            </tr>
            <tr style="border-top:1px solid #e9ecef;">
              <td style="padding:12px 16px;">Target of inference</td>
              <td style="padding:12px 16px;">Tool for estimation</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <p>
      Inference uses statistics to learn about parameters.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Why statistics vary</h2>

    <p>
      Each sample contains slightly different observations.
    </p>

    <p>
      As a result, calculated summaries change.
    </p>

    <p>
      This variation is called <strong>sampling variability</strong>.
    </p>

    <p>
      It reflects natural uncertainty,
      not methodological error.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Repeated sampling: a complete example</h2>

    <p>
      Take a tiny population of four values: 2, 4, 6 and 8. Its mean is μ = 5. There are only six different samples of size 2 without replacement,
      so we can list them all:
    </p>

    <div class="table-wrap" tabindex="0" role="region" aria-label="All six samples of size two with their means and variances">
      <table style="display:table;min-width:0;white-space:normal">
        <caption>All samples of size 2 from the population 2, 4, 6, 8</caption>
        <thead><tr><th scope="col">Sample</th><th scope="col">Sample mean x̄</th><th scope="col">Sample variance s²</th></tr></thead>
        <tbody>
          <tr><td>2, 4</td><td>3</td><td>2</td></tr>
          <tr><td>2, 6</td><td>4</td><td>8</td></tr>
          <tr><td>2, 8</td><td>5</td><td>18</td></tr>
          <tr><td>4, 6</td><td>5</td><td>2</td></tr>
          <tr><td>4, 8</td><td>6</td><td>8</td></tr>
          <tr><td>6, 8</td><td>7</td><td>2</td></tr>
        </tbody>
      </table>
    </div>

    <p>
      The table shows three facts that hold for much larger populations too:
    </p>

    <ul class="bullets">
      <li><strong>The statistic varies.</strong> The sample mean takes the values 3, 4, 5, 6 and 7, depending on the sample.</li>
      <li><strong>It is centered on the parameter.</strong> The average of the six sample means is 30 / 6 = 5, exactly μ. Random sampling guarantees this for the mean, but not for every statistic.</li>
      <li><strong>It is often wrong.</strong> Only two of the six samples give x̄ = 5.</li>
    </ul>

    <p>
      The list of all possible values of a statistic with their probabilities is its <strong>sampling distribution</strong>. Its standard deviation is the
      <strong>standard error</strong>. Here it is √(10 / 6) = 1.29.
    </p>

    <p>
      You can repeat this with a computer in the <a href="/foundations/sampling-variability/">Sampling Variability lab</a>.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Statistics provide evidence</h2>

    <p>
      A statistic usually does not equal the parameter exactly.
    </p>

    <p>
      It provides evidence about the parameter.
    </p>

    <p>
      The reliability of that evidence depends on
      sample size, sampling design, and variability.
    </p>
  </div>
</section>



<section class="section section-soft">
  <div class="content-narrow">
    <h2>Key idea to remember</h2>

    <p>
      Statistics are sample-based summaries.
      They vary because samples vary.
      They are tools for estimating unknown parameters.
    </p>
  </div>
</section>



<section class="section section-next">
  <div class="content-narrow">
    <h2>Simple summary</h2>

    <p>
      A statistic is a numerical summary computed from a sample.
      Because different samples produce different values,
      statistics are inherently variable.
      They provide indirect evidence about population parameters.
    </p>
  </div>
</section>



<section class="section section-next">
  <div class="content-narrow">
    <h2>What comes next</h2>

    <p>
      The next lesson directly compares <strong>parameters and statistics</strong>,
      clarifies common student confusions, and shows why mixing the two
      breaks statistical reasoning.
    </p>

    <a class="btn btn-primary" href="/foundations/parameters-vs-statistics/">
      Next: Parameters vs Statistics
    </a>
  </div>
</section>
