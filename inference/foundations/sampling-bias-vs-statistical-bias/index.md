---
layout: default
title: Sampling Bias vs Statistical Bias
description: Sampling bias comes from how data are collected, statistical bias is a property of an estimator, and the first usually causes the second. With an interactive lab.
permalink: /inference/foundations/sampling-bias-vs-statistical-bias/
sidebar: false
learning_resource: true
translation_pair: inf-sampling-bias-vs-statistical-bias
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_inference_foundations_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/inference/foundations/sampling-bias-vs-statistical-bias/",
    label: "Sampling Bias vs Statistical Bias",
    ts: Date.now()
  }));
  } catch (_) {
    // Optional browser storage may be disabled or full; lesson remains readable.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Inference</span>
      <span class="badge">Block 1</span>
      <span class="badge">Foundations</span>
      <span class="badge">Critical Distinction</span>
    </div>

    <h1>Sampling Bias vs Statistical Bias</h1>
    {% include lab-noscript.html %}

    <p><a href="/ar/inference/foundations/sampling-bias-vs-statistical-bias/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">
      The word "bias" appears throughout statistics, but it does not always mean the same thing.
    </p>

    <p class="lead">
      Sampling bias describes how data are collected. Statistical bias describes how an estimator behaves on average. They are different ideas, and the first usually causes the second.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/inference/foundations/independence-and-random-sampling/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/inference/foundations/practical-inference-what-can-we-claim/">
         Next: Practical Inference — What Can We Claim? →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>Why This Distinction Matters</h2>

    <p>
      Students often hear the word bias and assume it always refers to the same problem.
    </p>

    <p>
      In reality,
      two related ideas share the same name.
    </p>

    <p>
      Confusing them can lead to incorrect conclusions about data quality and estimator performance.
    </p>

    <div class="concept-box">

      <strong>Key idea:</strong>

      <p>
        Sampling bias concerns how data are collected. Statistical bias concerns the average error of an estimator, and a biased way of sampling is one of its main causes.
      </p>

    </div>

    <h2>Two Different Sources of Error</h2>

    <div class="table-wrap">

      <table>
        <caption>Where each type of bias comes from</caption>

        <thead>

          <tr>
            <th scope="col">Type of Bias</th>
            <th scope="col">Source</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Sampling Bias</td>
            <td>Data collection process</td>
          </tr>

          <tr>
            <td>Statistical Bias</td>
            <td>The estimator, or the way of sampling</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      Both can produce misleading conclusions, but they call for different solutions.
    </p>

    <h2>What Is Sampling Bias?</h2>

    <div class="concept-box">

      <strong>Definition:</strong>

      <p>
        Sampling bias occurs when the sampling process systematically favors some population members over others.
      </p>

    </div>

    <p>
      The resulting sample fails to represent the target population properly.
    </p>

    <h2>A Sampling Bias Example</h2>

    <p>
      Imagine estimating average household income by surveying only luxury apartment residents.
    </p>

    <div class="example-box">

      <p>
        Target population: Entire city
      </p>

      <p>
        Sample: Luxury apartment residents
      </p>

    </div>

    <p>
      High-income households are overrepresented.
    </p>

    <p>
      The sample is systematically distorted.
    </p>

    <p>
      This is sampling bias.
    </p>

    <h2>Common Sources of Sampling Bias</h2>

    <ul class="bullets">

      <li>Convenience sampling</li>

      <li>Voluntary response surveys</li>

      <li>Coverage errors</li>

      <li>Nonresponse bias</li>

      <li>Selection effects</li>

    </ul>

    <p>
      All create samples that differ systematically from the intended population.
    </p>

    <h2>Why Sampling Bias Is Dangerous</h2>

    <p>
      Sampling bias affects the entire dataset.
    </p>

    <p>
      A better formula alone cannot repair a biased sample. Weighting can help, but only with outside information about the population and with reasonable assumptions.
    </p>

    <div class="concept-box">

      <strong>Important principle:</strong>

      <p>
        The data alone usually cannot show who is missing. Repairing a biased sample needs information from outside the sample.
      </p>

    </div>

    <h2>What Is Statistical Bias?</h2>

    <p>
      Statistical bias describes the long-run average of an estimator.
    </p>

    <div class="concept-box">

      <strong>Definition:</strong>

      <p>
        Statistical bias occurs when an estimator systematically overestimates or underestimates a population parameter.
      </p>

    </div>

    <p>
      The average is taken over all samples that the sampling process could produce.
      Statistical bias therefore depends on three things: the estimator, the parameter and the way of sampling.
    </p>

    <h2>Mathematical Definition</h2>

    <p>
      For an estimator:
    </p>

    
    \[
    \widehat{\theta}
    \]


    <p>
      estimating:
    </p>

    
    \[
    \theta
    \]


    <p>
      statistical bias is:
    </p>

    
    \[
    \operatorname{Bias}(\widehat\theta)=E[\widehat\theta]-\theta
    \]


    <h2>A Statistical Bias Example</h2>

    <p>
      Suppose the true parameter equals:
    </p>

    <div class="example-box">

      <p>
        θ = 100
      </p>

    </div>

    <p>
      Across repeated samples,
      an estimator averages:
    </p>

    <div class="example-box">

      <p>
        95
      </p>

    </div>

    <p>
      The estimator systematically underestimates the parameter.
    </p>

    <p>
      This is statistical bias.
    </p>

    <h2>Sampling Bias vs Statistical Bias</h2>

    <div class="table-wrap">

      <table>
        <caption>Sampling bias and statistical bias compared</caption>

        <thead>

          <tr>
            <th scope="col">Question</th>
            <th scope="col">Sampling Bias</th>
            <th scope="col">Statistical Bias</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>What is biased?</td>
            <td>The sample</td>
            <td>The estimator</td>
          </tr>

          <tr>
            <td>Source of problem</td>
            <td>Data collection</td>
            <td>Formula or sampling process</td>
          </tr>

          <tr>
            <td>Can random sampling help?</td>
            <td>Yes</td>
            <td>Only the part caused by the sampling</td>
          </tr>

          <tr>
            <td>Can a good estimator fix it?</td>
            <td>Only with outside information, such as known population shares</td>
            <td>Possibly</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>Can Both Occur Together?</h2>

    <p>
      Yes.
    </p>

    <p>
      A study can suffer from:
    </p>

    <ul class="bullets">

      <li>Sampling bias</li>

      <li>Statistical bias</li>

      <li>Both simultaneously</li>

      <li>Neither</li>

    </ul>

    <p>
      The two are not independent of each other. If the sampling favors some groups and the outcome differs between the groups,
      the sample mean is a statistically biased estimator of the population mean.
    </p>

    <h2>Bias from the Formula</h2>

    <p>
      Suppose we collect a perfectly random sample. An estimator can still be biased because of its formula.
    </p>

    <p>
      The variance with divisor n has expected value (n − 1)σ²/n. With n = 10 it is 10% too small on average, and with n = 100 it is 1% too small.
      This kind of bias shrinks as the sample grows.
    </p>

    <h2>Bias from the Sampling</h2>

    <p>
      The sample mean is unbiased under simple random sampling. Under distorted sampling the same formula is usually biased.
    </p>

    <p>
      Example: 30% of a city lives in area A, where the mean income is 70 (thousand). The other 70% lives in area B, with mean 40.
      The true mean is 0.3 × 70 + 0.7 × 40 = 49. A survey reaches people in A twice as easily as people in B:
    </p>

    <ul class="bullets">
    <li>Share of A in the sample: 0.6/(0.6 + 0.7) = 46.2%</li>
    <li>Average estimate: 0.462 × 70 + 0.538 × 40 = 53.8</li>
    <li>Bias: +4.8, for every sample size</li>
    </ul>

    <p>
      A larger survey does not help. It gives a narrower interval around the wrong value.
    </p>

    <div class="concept-box" id="esa-sampbias-lab" aria-labelledby="esa-sampbias-title" style="min-width:0;overflow-wrap:anywhere">
    <h3 id="esa-sampbias-title">Interactive Lab: More Data, Same Bias</h3>
    <p>The city from the example, with a standard deviation of 15 inside each area. Choose how much more easily area A is reached, and the sample size.</p>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:1rem">
    <label>How easily A is reached compared with B (1 = equally)
    <input id="esa-sampbias-k" type="number" min="0.1" max="10" step="any" value="2" style="display:block;width:100%"></label>
    <label>Sample size n
    <input id="esa-sampbias-n" type="number" min="20" max="2000" step="1" value="100" style="display:block;width:100%"></label>
    <label>Random seed
    <input id="esa-sampbias-seed" type="number" min="1" max="2147483646" step="1" value="131" style="display:block;width:100%"></label>
    </div>
    <p style="display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem">
    <button type="button" class="btn btn-outline" id="esa-sampbias-large">n = 1000</button>
    <button type="button" class="btn btn-outline" id="esa-sampbias-fair">Reach both equally</button>
    <button type="button" class="btn btn-outline" id="esa-sampbias-new">New samples</button>
    <button type="button" class="btn btn-outline" id="esa-sampbias-reset">Reset</button>
    </p>
    <p id="esa-sampbias-status" role="status" aria-live="polite"></p>
    <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Bias, standard error and coverage">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
    <caption>Theory and 1,000 simulated surveys</caption>
    <thead><tr><th scope="col">Quantity</th><th scope="col">Theory</th><th scope="col">Simulated</th></tr></thead>
    <tbody id="esa-sampbias-table"></tbody>
    </table>
    </div>
    <figure style="margin:0;max-width:520px">
    <svg id="esa-sampbias-chart" viewBox="0 0 360 230" role="img" aria-label="The first twenty 95% intervals and the true mean 49" style="width:100%;height:auto"></svg>
    <figcaption>The first 20 surveys. Vertical line: true mean 49. Solid blue intervals contain it; dashed red intervals miss it.</figcaption>
    </figure>
    <p>The interval is mean ± 1.96 standard errors. The theoretical coverage uses a normal approximation, so small samples can differ by one or two percentage points.</p>
    </div>
    <script src="/js/sampling-bias-lab.js" defer></script>

    <p>
      With the default values only about 37% of the intervals contain 49, instead of 95%. With n = 1000 almost none do.
    </p>

    <h2>Weighting Can Help</h2>

    <p>
      If the population shares are known, each area can receive its correct weight: 0.3 times the sample mean of A plus 0.7 times the sample mean of B.
      In this example the weighted estimate has no bias, because the people reached inside each area are a random sample of that area.
      If they are not, the weights leave some bias behind.
    </p>

    <h2>Which Problem Is More Serious?</h2>

    <p>
      In practice,
      sampling bias is often considered more dangerous.
    </p>

    <p>
      Bias from a formula can often be calculated and corrected, and it usually shrinks as n grows.
    </p>

    <p>
      Bias from the sampling does not shrink with n, and its size is usually unknown.
    </p>

    <h2>Where These Ideas Appear</h2>

    <div class="table-wrap">

      <table>
        <caption>Main concern in each area</caption>

        <thead>

          <tr>
            <th scope="col">Area</th>
            <th scope="col">Main Concern</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Survey design</td>
            <td>Sampling bias</td>
          </tr>

          <tr>
            <td>Polling</td>
            <td>Sampling bias</td>
          </tr>

          <tr>
            <td>Estimator theory</td>
            <td>Statistical bias</td>
          </tr>

          <tr>
            <td>Machine learning</td>
            <td>Both frequently appear</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>The Data Collection Hierarchy</h2>

    <p>
      Statistical analysis generally follows this order:
    </p>

    <ol>

      <li>Collect representative data</li>

      <li>Choose appropriate estimators</li>

      <li>Quantify uncertainty</li>

      <li>Draw conclusions</li>

    </ol>

    <p>
      Problems introduced early in the process often have the largest impact.
    </p>

    <h2>A Practical Rule</h2>

    <div class="concept-box">

      <strong>Remember:</strong>

      <p>
        If the issue concerns who entered the sample, think sampling bias.
      </p>

      <p>
        If the issue concerns where the estimates are centered over repeated samples, think statistical bias, and check both the formula and the sampling.
      </p>

    </div>

    <h2>The Bigger Picture</h2>

    <p>
      Reliable inference requires both:
    </p>

    <ul class="bullets">

      <li>Representative samples</li>

      <li>Good estimators</li>

    </ul>

    <p>
      Sampling bias threatens representativeness.
    </p>

    <p>
      Statistical bias threatens estimator accuracy.
    </p>

    <p>
      Understanding the difference helps diagnose problems in real-world analyses.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        Sampling bias is a data collection problem. Statistical bias is the average error that results, from the sampling, from the formula, or from both. More data reduce the random error, not the bias from the sampling.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      Statistical inference always aims to answer a practical question:
    </p>

    <div class="example-box">

      <p>
        What conclusions can we legitimately draw from the data?
      </p>
    </div>

    <p>
      The next lesson brings together the major ideas of this block and focuses on the practical limits of statistical claims.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Sampling bias and statistical bias are different concepts</li>

        <li>Sampling bias originates from the data collection process</li>

        <li>Statistical bias is the average error of an estimator under the actual way of sampling</li>

        <li>Sampling bias affects representativeness</li>

        <li>Statistical bias affects estimator accuracy</li>

        <li>A larger biased sample gives a narrower interval around the wrong value</li>

        <li>Sampling bias usually makes the sample mean statistically biased; weighting needs outside information</li>

        <li>Understanding the distinction is essential for evaluating statistical conclusions</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/inference/foundations/independence-and-random-sampling/">
         ← Previous: Independence and Random Sampling
      </a>

      <a class="btn"
         href="/inference/foundations/practical-inference-what-can-we-claim/">
         Next: Practical Inference — What Can We Claim? →
      </a>

    </div>

  </div>

</section>