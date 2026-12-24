---
layout: default
title: Law of Large Numbers
description: Learn how the Law of Large Numbers explains why averages and proportions become more stable as sample sizes increase.
permalink: /probability/lln-clt/law-of-large-numbers/
sidebar: false
learning_resource: true
translation_pair: lln-law-of-large-numbers
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_probability_lln_clt_lesson_v0";

  try {
  localStorage.setItem(KEY, JSON.stringify({
    url: "/probability/lln-clt/law-of-large-numbers/",
    label: "Law of Large Numbers (LLN)",
    ts: Date.now()
  }));
  } catch (_) {
    // Browser storage is optional; the lesson remains usable if it is denied.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Probability</span>
      <span class="badge">Block 6</span>
      <span class="badge">LLN & CLT</span>
      <span class="badge">Core Theorem</span>
    </div>

    <h1>Law of Large Numbers</h1>
    {% include lab-noscript.html %}

    <p><a href="/ar/probability/lln-clt/law-of-large-numbers/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">
      One of the most important results in probability explains why averages become more reliable as we collect more data.
    </p>

    <p class="lead">
      The Law of Large Numbers provides the foundation for statistical estimation, polling, experimentation, and data science.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/probability/lln-clt/convergence-intuition/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/probability/lln-clt/weak-vs-strong-lln/">
         Next: Weak vs Strong LLN →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>What Is the Law of Large Numbers?</h2>

    <p>
      The Law of Large Numbers (LLN) states that sample averages tend to approach the true population mean as the sample size increases.
    </p>

    <div class="concept-box">

      <strong>Core idea:</strong>

      <p>
        More observations lead to more stable averages.
      </p>

    </div>

    <h2>The Big Question</h2>

    <p>
      Suppose we repeatedly observe a random process.
    </p>

    <div class="example-box">

      <p>
        Toss a coin
      </p>

      <p>
        Roll a die
      </p>

      <p>
        Measure customer spending
      </p>

      <p>
        Inspect randomly chosen products
      </p>

    </div>

    <p>
      Will the average eventually settle near the true value?
    </p>

    <p>
      The Law of Large Numbers says yes, if the observations are independent, have the same distribution and have a finite mean.
    </p>

    <h2>A Coin Toss Example</h2>

    <p>
      Let:
    </p>

    <div class="example-box">

      <p>
        Head = 1
      </p>

      <p>
        Tail = 0
      </p>

    </div>

    <p>
      The population mean is:
    </p>

    
    \[
    \mu=E[X]=1(0.5)+0(0.5)=0.5
    \]


    <p>
      because a fair coin lands heads with probability 0.5.
    </p>

    <p>
      After a few tosses,
      the sample average may vary substantially.
    </p>

    <div class="example-box">

      <p>
        1.00
      </p>

      <p>
        0.75
      </p>

      <p>
        0.40
      </p>

      <p>
        0.67
      </p>

    </div>

    <p>
      As the number of tosses grows,
      the average is more and more likely to be close to 0.5.
    </p>

    <h2>The Sample Mean</h2>

    <p>
      For observations:
    </p>

    <div class="example-box">

      <p>
        X₁, X₂, ..., Xₙ
      </p>

    </div>

    <p>
      the sample mean is:
    </p>

    
    \[
    \bar X_n=\frac1n\sum_{i=1}^{n}X_i
    \]


    <p>
      The Law of Large Numbers concerns the behavior of this quantity as n becomes large.
    </p>

    <h2>The Main Result</h2>

    <p>
      If the observations are independent and identically distributed with a finite mean μ,
    </p>

    <p>
      then:
    </p>

    
    \[
    \bar X_n\xrightarrow{P}\mu\quad\text{as }n\to\infty
    \]


    <p>
      as the sample size increases.
    </p>

    <p>
      The sample mean converges toward the population mean.
    </p>

    <h2>What This Means Practically</h2>

    <p>
      Small samples can be misleading.
    </p>

    <p>
      Large samples tend to be more representative.
    </p>

    <div class="example-box">

      <p>
        10 survey responses → unstable estimate
      </p>

      <p>
        10,000 survey responses → much more stable estimate
      </p>

    </div>

    <p>
      The Law of Large Numbers explains why larger datasets are valuable.
    </p>

    <h2>Randomness Does Not Disappear</h2>

    <p>
      A common misconception is that outcomes become deterministic.
    </p>

    <p>
      Individual observations remain random.
    </p>

    <p>
      What becomes stable is the average.
    </p>

    <div class="concept-box">

      <strong>Important:</strong>

      <p>
        The Law of Large Numbers applies to averages, not individual outcomes.
      </p>

    </div>

    <h2>A Die Rolling Example</h2>

    <p>
      Consider repeatedly rolling a fair die.
    </p>

    <p>
      The population mean equals:
    </p>

    
    \[
    \mu=E[X]=3.5
    \]


    <p>
      because:
    </p>

    
    \[
    E[X]=\frac{1+2+3+4+5+6}{6}=3.5
    \]


    <p>
      Early averages may fluctuate considerably.
    </p>

    <p>
      After thousands of rolls,
      the average usually becomes very close to 3.5.
    </p>

    <h2>Why the Law Works</h2>

    <p>
      Early deviations are not corrected by later ones. They are diluted.
    </p>

    <p>
      Suppose the first 100 tosses give 60 heads, 10 more than expected. The next 900 tosses give 450 heads on average. The total is then 510 of 1,000: still 10 heads too many, but the proportion is 0.51 instead of 0.60.
    </p>

    <p>
      Each observation has weight 1/n in the average, so the influence of any single one decreases.
    </p>

    <h2>Connection to Variability</h2>

    <p>
      The variability of the sample mean decreases as sample size grows.
    </p>

    <p>
      Specifically:
    </p>

    
    \[
    \operatorname{Var}(\bar X_n)=\frac{\sigma^2}{n}\quad(\text{i.i.d., finite variance})
    \]


    <p>
      when the observations are independent and identically distributed with a common finite variance.
    </p>

    <p>
      Larger n produces smaller variance.
    </p>

    <h2>Why Polls Improve with Larger Samples</h2>

    <p>
      Election polls estimate population proportions.
    </p>

    <p>
      Small samples can produce large errors.
    </p>

    <p>
      Larger samples usually produce estimates closer to the truth.
    </p>

    <p>
      The Law of Large Numbers provides the theoretical justification.
    </p>

    <h2>Applications of the Law of Large Numbers</h2>

    <ul class="bullets">

      <li>Survey sampling</li>

      <li>Quality control</li>

      <li>Scientific experiments</li>

      <li>Machine learning</li>

      <li>Monte Carlo simulation</li>

      <li>Financial forecasting</li>

      <li>Clinical trials</li>

    </ul>

    <p>
      Nearly every data-driven field relies on this principle.
    </p>

    <h2>When the Conditions Fail</h2>

    <ul class="bullets">
    <li><strong>Daily temperatures</strong> are neither independent nor identically distributed: warm days follow warm days, and summer differs from winter. Laws of large numbers for dependent data exist, but they need their own conditions, and the target must be defined first (for example, the long-run yearly average in a stable climate).</li>
    <li><strong>The Cauchy distribution</strong> has no mean. The average of n observations has exactly the same distribution as one observation, so it never settles.</li>
    <li><strong>A biased sample</strong> converges too, but to the wrong value. See <a href="/inference/foundations/sampling-bias-vs-statistical-bias/">Sampling Bias vs Statistical Bias</a>.</li>
    </ul>

    <div class="concept-box" id="esa-running-lab" aria-labelledby="esa-running-title" style="min-width:0;overflow-wrap:anywhere">
    <h3 id="esa-running-title">Interactive Lab: Watch the Average Settle, or Not</h3>
    <p>Three independent sequences are drawn from the same distribution. The chart shows the average of the first observations of each sequence.</p>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:1rem">
    <label>Distribution
    <select id="esa-running-dist" style="display:block;width:100%"><option value="coin">Fair coin (μ = 0.5)</option><option value="exponential">Exponential (μ = 1)</option><option value="cauchy">Cauchy (no mean)</option></select></label>
    <label>Number of observations
    <input id="esa-running-n" type="number" min="100" max="100000" step="1" value="10000" style="display:block;width:100%"></label>
    <label>Random seed
    <input id="esa-running-seed" type="number" min="1" max="2147483646" step="1" value="131" style="display:block;width:100%"></label>
    </div>
    <p style="display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem">
    <button type="button" class="btn btn-outline" id="esa-running-new">New sequences</button>
    <button type="button" class="btn btn-outline" id="esa-running-reset">Reset</button>
    </p>
    <p id="esa-running-status" role="status" aria-live="polite"></p>
    <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Running means at selected sample sizes">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
    <caption>Average of the first n observations</caption>
    <thead><tr><th scope="col">n</th><th scope="col">Path 1</th><th scope="col">Path 2</th><th scope="col">Path 3</th><th scope="col">σ/√n</th></tr></thead>
    <tbody id="esa-running-table"></tbody>
    </table>
    </div>
    <figure style="margin:0;max-width:520px">
    <svg id="esa-running-chart" viewBox="0 0 360 230" role="img" aria-label="Running means of three sequences against the number of observations" style="width:100%;height:auto"></svg>
    <figcaption>Path 1 solid, path 2 dashed, path 3 dotted. The horizontal axis is logarithmic. The dashed horizontal line is μ. Values outside the chart are drawn at its edge; the table shows the exact values.</figcaption>
    </figure>
    </div>
    <script src="/js/running-mean-lab.js" defer></script>

    <p>
      For the coin and the exponential distribution, the averages gather around μ although about half of the single steps lead away from it.
      For the Cauchy distribution the probability that the average is farther than 1 from the center is 50% at every n.
    </p>

    <h2>What the Law Does Not Say</h2>

    <p>
      The Law of Large Numbers does not guarantee:
    </p>

    <ul class="bullets">

      <li>Perfect estimates</li>

      <li>Fast convergence</li>

      <li>No future fluctuations</li>

      <li>Accurate results from biased data</li>

    </ul>

    <p>
      It states that an average far from the true mean becomes less and less likely as the sample grows.
    </p>

    <h2>The Gambling Misunderstanding</h2>

    <p>
      Some people incorrectly believe the Law of Large Numbers implies short-run balancing.
    </p>

    <div class="example-box">

      <p>
        "Five tails in a row means a head is due."
      </p>

    </div>

    <p>
      This is false.
    </p>

    <p>
      The theorem concerns long-run averages,
      not immediate compensation for recent outcomes.
    </p>

    <h2>Why This Theorem Is Fundamental</h2>

    <p>
      Statistics seeks to learn about populations using samples.
    </p>

    <p>
      That goal would be impossible if sample averages failed to approach population values.
    </p>

    <p>
      The Law of Large Numbers explains why more data of good quality improve estimation.
    </p>

    <h2>Looking Ahead</h2>

    <p>
      Several versions of the Law of Large Numbers exist.
    </p>

    <p>
      The next lesson compares the weak and strong forms of the theorem and explains how they differ mathematically.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>The Law of Large Numbers states that sample averages approach population means</li>

        <li>Larger samples generally produce more stable estimates</li>

        <li>The theorem concerns long-run behavior</li>

        <li>Individual observations remain random</li>

        <li>The variability of sample means decreases as sample size increases</li>

        <li>The theorem underlies polling, experimentation, and statistical estimation</li>

        <li>The Law of Large Numbers does not imply short-run balancing of outcomes</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/probability/lln-clt/convergence-intuition/">
         ← Previous: Convergence Intuition
      </a>

      <a class="btn"
         href="/probability/lln-clt/weak-vs-strong-lln/">
         Next: Weak vs Strong LLN →
      </a>

    </div>

  </div>

</section>