---
layout: default
title: Cumulative Distribution Function (CDF)
description: Learn how cumulative distribution functions describe probabilities up to a given value and provide a unified framework for both discrete and continuous random variables.
permalink: /probability/random-variables/cumulative-distribution-function/
sidebar: false
translation_pair: cumulative-distribution-function
learning_resource: true
math: true
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_probability_random_variables_lesson_v0";

  try {
  localStorage.setItem(KEY, JSON.stringify({
    url: "/probability/random-variables/cumulative-distribution-function/",
    label: "Cumulative Distribution Function (CDF)",
    ts: Date.now()
  }));
  } catch (_) {
    // Browser storage may be unavailable; reading the lesson must still work.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Probability</span>
      <span class="badge">Block 3</span>
      <span class="badge">Random Variables</span>
      <span class="badge">Distributions</span>
    </div>

    <h1>Cumulative Distribution Function (CDF)</h1>
{% include lab-noscript.html %}
    <p><a href="/ar/probability/random-variables/cumulative-distribution-function/" lang="ar" dir="rtl">اقرأ الدرس بالعربية — دالة التوزيع التراكمي</a></p>

    <p class="lead">
      Probability mass functions and probability density functions describe probabilities differently.
    </p>

    <p class="lead">
      The cumulative distribution function provides a single framework that works for both discrete and continuous random variables.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/probability/random-variables/continuous-random-variables/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/probability/random-variables/expectation/">
         Next: Expectation →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>Why We Need the CDF</h2>

    <p>
      We have already seen two types of random variables:
    </p>

    <ul class="bullets">

      <li>Discrete random variables</li>

      <li>Continuous random variables</li>

    </ul>

    <p>
      Discrete variables use probability mass functions.
    </p>

    <p>
      Continuous variables use probability density functions.
    </p>

    <p>
      The cumulative distribution function provides a common language for both.
    </p>

    <div class="concept-box">

      <strong>Key idea:</strong>

      <p>
        A cumulative distribution function gives the probability that a random variable is less than or equal to a specified value.
      </p>

    </div>

    <h2>The Definition of a CDF</h2>

    <p>
      The cumulative distribution function of a random variable X is defined as:
    </p>

    
    <div class="esa-cdf-equation" role="region" tabindex="0" aria-label="Cumulative distribution formula 1">
\[
    F_X(x)=P(X\le x)
    \]
</div>


    <p>
      This formula represents the probability that X takes a value less than or equal to x.
    </p>

    <h2>Understanding the Word "Cumulative"</h2>

    <p>
      The term cumulative means that probabilities accumulate as we move from left to right along the number line.
    </p>

    <p>
      Every value less than or equal to x contributes to the total probability.
    </p>

    <div class="example-box">

      <p>
        Instead of focusing on a single value,
        the CDF considers all values up to that point.
      </p>

    </div>

    <h2>A Discrete Example</h2>

    <p>
      Suppose a fair die is rolled.
    </p>

    <p>
      Let:
    </p>

    <div class="example-box">

      <p>
        X = Number shown on the die
      </p>

    </div>

    <p>
      What is:
    </p>

    <div class="example-box">

      <p>
        F(3)
      </p>

    </div>

    <p>
      By definition:
    </p>

    
    <div class="esa-cdf-equation" role="region" tabindex="0" aria-label="Cumulative distribution formula 2">
\[
    F_X(3)=P(X\le3)
    \]
</div>


    <p>
      The values satisfying this condition are:
    </p>

    <div class="example-box">

      <p>
        1, 2, 3
      </p>

    </div>

    <p>
      Therefore:
    </p>

    
    <div class="esa-cdf-equation" role="region" tabindex="0" aria-label="Cumulative distribution formula 3">
\[
    F_X(3)=P(X\in\{1,2,3\})=\frac36=0.5
    \]
</div>


    <h2>A Continuous Example</h2>

    <p>
      Suppose X represents height.
    </p>

    <p>
      Then:
    </p>

    <div class="example-box">

      <p>
        F(170)
      </p>

    </div>

    <p>
      represents:
    </p>

    <div class="example-box">

      <p>
        Probability that height is 170 cm or less.
      </p>

    </div>

    <p>
      For continuous variables,
      the CDF corresponds to accumulated area under the density curve.
    </p>

    <h2>The CDF and Area Under the Curve</h2>

    <p>
      For continuous random variables:
    </p>

    <div class="concept-box">

      <strong>Interpretation:</strong>

      <p>
        The CDF at x equals the area under the PDF to the left of x.
      </p>

    </div>

    <p>
      As more area is accumulated,
      the CDF increases.
    </p>

    <h2>Properties of Every CDF</h2>

    <p>
      Regardless of the type of random variable,
      all cumulative distribution functions satisfy several important properties.
    </p>

    <h3>Property 1: Values Are Between 0 and 1</h3>

    
    <div class="esa-cdf-equation" role="region" tabindex="0" aria-label="Cumulative distribution formula 4">
\[
    0\le F_X(x)\le1\quad\text{for all }x
    \]
</div>


    <p>
      Since probabilities range from 0 to 1,
      the CDF must also remain within these bounds.
    </p>

    <h3>Property 2: The CDF Never Decreases</h3>

    <p>
      As x increases,
      additional probability may be accumulated.
    </p>

    <p>
      Probability cannot be lost.
    </p>

    <p>
      Therefore,
      the CDF is always nondecreasing.
    </p>

    <h3>Property 3: The CDF Approaches One</h3>

    <p>
      Eventually all possible outcomes are included.
    </p>

    <p>
      Therefore:
    </p>

    <div class="example-box">

      <p>
        Far to the right:
        F(x) → 1
      </p>

    </div>

    <h3>Property 4: The CDF Approaches Zero</h3>

    <p>
      Far to the left,
      no outcomes have yet been accumulated.
    </p>

    <div class="example-box">

      <p>
        Far to the left:
        F(x) → 0
      </p>

    </div>

    <h3>Property 5: The CDF Is Continuous from the Right</h3>

    <p>
      At a jump, F(x) already includes the probability of x itself, because the definition uses X ≤ x. The size of the jump is P(X = x). These properties are also sufficient: every function that has all of them is the CDF of some random variable.
    </p>

    <h2>What a CDF Graph Looks Like</h2>

    <p>
      A cumulative distribution function begins near zero and gradually increases toward one.
    </p>

    <p>
      It never moves downward.
    </p>

    <p>
      The exact shape depends on the underlying distribution.
    </p>

    <h2>Discrete CDFs</h2>

    <p>
      For discrete variables,
      the CDF appears as a staircase.
    </p>

    <p>
      Each jump corresponds to probability assigned to a particular value.
    </p>

    <div class="example-box">

      <p>
        Probability accumulates in steps.
      </p>

    </div>

    <h2>Continuous CDFs</h2>

    <p>
      For continuous variables, the CDF has no jumps. It can have corners: the CDF of a uniform variable is made of straight lines.
    </p>

    <p>
      Probability accumulates continuously as x increases.
    </p>

    <div class="example-box">

      <p>
        Probability accumulates gradually.
      </p>

    </div>


    <style>
      /* Keep wide mathematical equations readable without 320px document overflow. */
      .esa-cdf-equation{max-width:100%;min-width:0;overflow-x:auto}
      .esa-cdf-equation mjx-container[display="true"]{width:max-content;min-width:100%;text-align:left}
      .esa-cdf-equation:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
    </style>
    <!-- Batch #63: discrete/continuous CDF explorer -->
    <section class="concept-box" id="esa-cdf-explorer" aria-labelledby="esa-cdf-explorer-title">
      <h2 id="esa-cdf-explorer-title">Interactive Cumulative Distribution Function Explorer</h2>
      <p>Compare a discrete <strong>Bernoulli</strong> distribution (support 0 and 1) with a continuous <strong>Uniform[a,b]</strong> distribution. Change parameters and x, then compare <strong>F(x)=P(X≤x)</strong> and <strong>P(L&lt;X≤R)=F(R)−F(L)</strong>.</p>
      <div class="esa-cdf-grid">
        <div><label for="esa-cdf-kind">Distribution</label>
          <select id="esa-cdf-kind"><option value="bernoulli">Bernoulli (discrete)</option><option value="uniform">Uniform (continuous)</option></select></div>
        <div id="esa-cdf-bernoulli-options"><label for="esa-cdf-p">Success probability p: <output id="esa-cdf-p-label">0.35</output></label>
          <input id="esa-cdf-p" type="range" min="0" max="1" step="0.05" value="0.35"></div>
        <div id="esa-cdf-uniform-options" hidden><label for="esa-cdf-a">Uniform lower endpoint a: <output id="esa-cdf-a-label">0.0</output></label>
          <input id="esa-cdf-a" type="range" min="-1" max="1.5" step="0.5" value="0">
          <label for="esa-cdf-b">Uniform upper endpoint b: <output id="esa-cdf-b-label">2.0</output></label>
          <input id="esa-cdf-b" type="range" min="0" max="3" step="0.5" value="2"></div>
        <div><label for="esa-cdf-x">Evaluate at x = <output id="esa-cdf-x-label">0.50</output></label>
          <input id="esa-cdf-x" type="range" min="-1.5" max="3.5" step="0.05" value="0.5"></div>
        <div><label for="esa-cdf-left">Interval lower bound L (excluded)</label>
          <input id="esa-cdf-left" type="number" step="any" min="-1.5" max="3.5" value="0"></div>
        <div><label for="esa-cdf-right">Interval upper bound R (included)</label>
          <input id="esa-cdf-right" type="number" step="any" min="-1.5" max="3.5" value="1"></div>
      </div>
      <p id="esa-cdf-error" role="alert" hidden></p>
      <div class="esa-cdf-figure">
        <svg id="esa-cdf-chart" role="img" viewBox="0 0 400 242" aria-label="Cumulative distribution graph"></svg>
      </div>
      <div id="esa-cdf-results" role="status" aria-live="polite" aria-atomic="true">
        <p><strong>Cumulative probability F(x):</strong> <output id="esa-cdf-fx">—</output></p>
        <p><strong>Interval probability P(L &lt; X ≤ R):</strong> <output id="esa-cdf-interval">—</output></p>
        <p id="esa-cdf-description"></p>
      </div>
      <button type="button" id="esa-cdf-reset" class="btn btn-outline">Reset CDF example</button>
      <p class="muted-mini"><strong>How to interpret:</strong> A Bernoulli CDF is a right-continuous step function; a uniform CDF is continuous. The interval excludes the lower endpoint L and includes the upper endpoint R, which can affect discrete probabilities. These idealized models do not cover every possible CDF.</p>
    </section>
    <style>
      #esa-cdf-explorer{min-width:0;max-width:100%;overflow-wrap:anywhere}
      #esa-cdf-explorer .esa-cdf-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:12px 0}
      #esa-cdf-explorer .esa-cdf-grid>div{min-width:0}
      #esa-cdf-explorer label{display:block;font-weight:650;margin:4px 0 8px}
      #esa-cdf-explorer input[type="range"],#esa-cdf-explorer input[type="number"],#esa-cdf-explorer select{
        box-sizing:border-box;display:block;width:100%;min-width:0;max-width:100%;font:inherit;background:var(--surface);color:var(--text)}
      #esa-cdf-explorer input[type="number"],#esa-cdf-explorer select{
        border:1px solid var(--border-strong);border-radius:8px;padding:10px}
      #esa-cdf-explorer :is(input,select,button):focus-visible{outline:2px solid var(--accent);outline-offset:2px}
      #esa-cdf-explorer .esa-cdf-figure svg{display:block;width:100%;max-width:560px;height:auto;margin:10px auto}
      #esa-cdf-explorer [hidden]{display:none!important}
      #esa-cdf-explorer #esa-cdf-error{color:#b42318;font-weight:650}
      #esa-cdf-explorer output{font-variant-numeric:tabular-nums}
      @media(max-width:600px){#esa-cdf-explorer .esa-cdf-grid{grid-template-columns:minmax(0,1fr)}}
    </style>
    <script src="{{ '/js/cdf-bernoulli-uniform-explorer.js' | relative_url }}" defer></script>

    <h2>Finding Probabilities Using the CDF</h2>

    <p>
      One major advantage of the CDF is that interval probabilities can be computed easily.
    </p>

    <p>
      For any two values a and b:
    </p>

    
    <div class="esa-cdf-equation" role="region" tabindex="0" aria-label="Cumulative distribution formula 5">
\[
    P(a<X\le b)=F_X(b)-F_X(a)\quad(a<b)
    \]
</div>


    <p>
      This formula works for many probability calculations.
    </p>

    <h2>An Example of an Interval Probability</h2>

    <p>
      Suppose:
    </p>

    <div class="example-box">

      <p>
        F(10) = 0.80
      </p>

      <p>
        F(5) = 0.35
      </p>

    </div>

    <p>
      Then:
    </p>

    
    <div class="esa-cdf-equation" role="region" tabindex="0" aria-label="Cumulative distribution formula 6">
\[
    P(5<X\le10)=F_X(10)-F_X(5)=0.80-0.35=0.45
    \]
</div>


    <p>
      The probability that X is greater than 5 and at most 10 is 0.45. For a continuous variable, including the lower endpoint does not change the probability; for a discrete variable it can.
    </p>

    <h2>Mixed Distributions</h2>
<p>Some variables are neither discrete nor continuous. A customer finds no queue with probability 0.3 and then waits 0 minutes. Otherwise the waiting time is exponential with mean 5 minutes. For x ≥ 0 the CDF is</p>
<div class="esa-cdf-equation" role="region" tabindex="0" aria-label="CDF of the mixed waiting time">
\[
F_X(x)=1-0.7\,e^{-x/5}
\]
</div>
<p>and F(x) = 0 for x &lt; 0. The CDF jumps from 0 to 0.3 at x = 0 and then rises continuously. This variable has neither a PMF nor a PDF that describes all of it, but it has a CDF. Its mean is 0.7 × 5 = 3.5 minutes.</p>
<h2>Quantiles: Reading the CDF Backwards</h2>
<p>The CDF starts with a value and gives a probability. A quantile starts with a probability u and gives a value:</p>
<div class="esa-cdf-equation" role="region" tabindex="0" aria-label="Definition of the quantile">
\[
Q(u)=\min\{x:\ F_X(x)\ge u\},\qquad 0&lt;u&lt;1
\]
</div>
<p>The median is Q(0.5). For the waiting time it is 5 × log(0.7/0.5) = 1.68 minutes, and Q(0.2) = 0.</p>
<ul class="bullets">
<li>If the CDF is continuous, then F(Q(u)) = u.</li>
<li>If the CDF has a jump, F(Q(u)) can be larger than u. Here F(Q(0.2)) = 0.3.</li>
<li>If U is uniform between 0 and 1, then Q(U) has the CDF F. Software uses this rule to generate random numbers.</li>
</ul>
<div class="concept-box" id="esa-quant-lab" aria-labelledby="esa-quant-title" style="min-width:0;overflow-wrap:anywhere">
<h3 id="esa-quant-title">Interactive Lab: Jumps and Quantiles</h3>
<p>Choose a distribution, a value x and a probability u. The lab also generates 5000 values with the rule X = Q(U), where U is uniform between 0 and 1.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:1rem">
<label>Distribution
<select id="esa-quant-dist" style="display:block;width:100%;max-width:100%"><option value="die">Fair die (discrete)</option><option value="wait">Exponential waiting time, mean 5 (continuous)</option><option value="mixed" selected>Mixed waiting time: zero with probability 0.3</option></select></label>
<label>Value x
<input id="esa-quant-x" type="number" min="-100" max="100" step="any" value="0" style="display:block;width:100%"></label>
<label>Probability u
<input id="esa-quant-u" type="number" min="0.001" max="0.999" step="any" value="0.5" style="display:block;width:100%"></label>
<label>Random seed
<input id="esa-quant-seed" type="number" min="1" max="2147483646" step="1" value="135" style="display:block;width:100%"></label>
</div>
<p style="display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem">
<button type="button" class="btn btn-outline" id="esa-quant-low">Probability below the jump</button>
<button type="button" class="btn btn-outline" id="esa-quant-reset">Reset</button>
</p>
<p id="esa-quant-status" role="status" aria-live="polite"></p>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Values at x and u">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>Values at x and u</caption>
<thead><tr><th scope="col">Quantity</th><th scope="col">Value</th></tr></thead>
<tbody id="esa-quant-table"></tbody>
</table>
</div>
<figure style="margin:0;max-width:460px">
<svg id="esa-quant-chart" viewBox="0 0 360 204" role="img" aria-label="Cumulative distribution function" style="width:100%;height:auto"></svg>
<figcaption>Blue line: the CDF. Dashed line: from the probability u to the quantile Q(u).</figcaption>
</figure>
</div>
<script src="/js/quantile-cdf-lab.js" defer></script>

    <h2>Why the CDF Is Important</h2>

    <p>
      The cumulative distribution function is one of the most fundamental objects in probability.
    </p>

    <p>
      In fact,
      a probability distribution can be completely described by its CDF.
    </p>

    <p>
      Knowing the CDF means knowing the entire distribution.
    </p>

    <h2>Applications of CDFs</h2>

    <ul class="bullets">

      <li>Probability calculations</li>

      <li>Percentiles</li>

      <li>Risk analysis</li>

      <li>Statistical inference</li>

      <li>Reliability engineering</li>

      <li>Machine learning</li>

    </ul>

    <p>
      CDFs appear throughout modern statistics and data science.
    </p>

    <h2>The Bridge to Expectation</h2>

    <p>
      So far,
      we have focused on describing probabilities and distributions.
    </p>

    <p>
      Another important question is:
    </p>

    <div class="example-box">

      <p>
        What value should we expect to observe on average?
      </p>

    </div>

    <p>
      This question leads to one of the most important concepts in probability:
      expectation.
    </p>

    <h2>Looking Ahead</h2>

    <p>
      The next lesson introduces expectation,
      often called the expected value or mean of a random variable.
    </p>

    <p>
      Expectation summarizes the center of a probability distribution and plays a central role throughout probability and statistics.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>The cumulative distribution function is defined as F(x) = P(X ≤ x)</li>

        <li>The CDF accumulates probability from left to right</li>

        <li>The CDF works for both discrete and continuous random variables</li>

        <li>For continuous variables, the CDF represents accumulated area under the PDF</li>

        <li>Every CDF is nondecreasing, continuous from the right and ranges from 0 to 1</li>

        <li>Interval probabilities can be found using differences of CDF values</li>

        <li>A probability distribution is completely determined by its CDF</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/probability/random-variables/continuous-random-variables/">
         ← Previous: Continuous Random Variables
      </a>

      <a class="btn"
         href="/probability/random-variables/expectation/">
         Next: Expectation →
      </a>

    </div>

  </div>

</section>