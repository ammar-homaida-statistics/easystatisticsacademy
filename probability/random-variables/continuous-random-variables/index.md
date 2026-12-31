---
layout: default
title: Continuous Random Variables
description: Learn how continuous random variables differ from discrete variables and why probabilities are represented using areas rather than individual values.
permalink: /probability/random-variables/continuous-random-variables/
sidebar: false
learning_resource: true
translation_pair: continuous-random-variables
math: true
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_probability_random_variables_lesson_v0";

  try {
  localStorage.setItem(KEY, JSON.stringify({
    url: "/probability/random-variables/continuous-random-variables/",
    label: "Continuous Random Variables & PDF",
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
      <span class="badge">Continuous Variables</span>
    </div>

    <h1>Continuous Random Variables</h1><p><a href="/ar/probability/random-variables/continuous-random-variables/" lang="ar" dir="rtl">اقرأ الدرس بالعربية</a></p>

    <p class="lead">
      Many real-world quantities are measured rather than counted.
    </p>

    <p class="lead">
      Continuous random variables describe measurements that can take infinitely many possible values within a range.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/probability/random-variables/discrete-random-variables/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/probability/random-variables/cumulative-distribution-function/">
         Next: Cumulative Distribution Function →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->
<noscript><p role="status">The interactive calculator requires JavaScript; the lesson explanations and formulas remain available without it.</p></noscript>
<section class="concept-box" id="esa-uniform-pdf-lab" aria-labelledby="esa-updf-heading" style="min-width:0;overflow-wrap:anywhere">
<h2 id="esa-updf-heading">Interactive Continuous Probability Density Laboratory</h2>
<p>Explore a uniform continuous distribution <strong>X ~ Uniform(a,b)</strong>, with a &lt; b. Change the support [a,b] and the interval [c,d] to see probability as shaded area. The interval may extend beyond the support.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,150px),1fr));gap:12px">
<label for="esa-updf-a">Support lower bound a<input id="esa-updf-a" aria-describedby="esa-updf-error" type="number" step="any" value="0" style="width:100%"></label>
<label for="esa-updf-b">Support upper bound b<input id="esa-updf-b" aria-describedby="esa-updf-error" type="number" step="any" value="4" style="width:100%"></label>
<label for="esa-updf-c">Interval lower bound c<input id="esa-updf-c" aria-describedby="esa-updf-error" type="number" step="any" value="1" style="width:100%"></label>
<label for="esa-updf-d">Interval upper bound d<input id="esa-updf-d" aria-describedby="esa-updf-error" type="number" step="any" value="3" style="width:100%"></label>
</div>
<p role="alert" id="esa-updf-error" hidden></p>
<div id="esa-updf-results" aria-live="polite">
<p><strong>Density height:</strong> <output id="esa-updf-density">—</output>; <strong>shaded interval probability:</strong> <output id="esa-updf-probability">—</output>.</p>
<p>Total area under density: <output id="esa-updf-integral">—</output>; probability at a single point: <output id="esa-updf-pointProbability">—</output>.</p>
<p>Mean: <output id="esa-updf-mean">—</output>; variance: <output id="esa-updf-variance">—</output>.</p>
<p id="esa-updf-interpretation"></p></div>
<svg id="esa-updf-chart" viewBox="0 0 610 235" style="width:100%;height:auto;display:block" role="img" aria-label="Uniform probability density and shaded probability interval"></svg>
<button id="esa-updf-reset" class="btn btn-outline" type="button">Reset example</button>
<p>For a continuous distribution with a density, an individual point has probability zero. A density is <em>not</em> itself a probability and may exceed 1 when the support width is less than 1. Interval probability equals the integrated density over the overlap with the support. This model assumes a constant density across [a,b].</p>
</section>
<script defer src="/js/uniform-pdf-interval-explorer.js"></script>

<section>

  <div class="content-narrow">

    <h2>What Is a Continuous Random Variable?</h2>

    <p>
      A random variable is continuous if no single value has a positive probability. In practice its probabilities come from a density, and its values fill an interval or a collection of intervals.
    </p>

    <p>
      An interval of possible values is not enough. A waiting time that is exactly 0 with probability 0.3 can also take every positive value, but it is not continuous. The next lesson returns to this example.
    </p>

    <p>
      Unlike the values of a discrete variable, these values cannot be written as a list, not even as an infinite list.
    </p>

    <div class="concept-box">

      <strong>Key idea:</strong>

      <p>
        A continuous random variable spreads its probability over intervals. No single value has a positive probability.
      </p>

    </div>

    <h2>Examples of Continuous Random Variables</h2>

    <div class="example-box">

      <p>
        Height of a person
      </p>

      <p>
        Weight of a package
      </p>

      <p>
        Temperature
      </p>

      <p>
        Time required to complete a task
      </p>

      <p>
        Amount of rainfall
      </p>

    </div>

    <p>
      Each of these variables can take values with arbitrary precision.
    </p>

    <h2>Why Continuous Variables Are Different</h2>

    <p>
      Consider measuring a person's height.
    </p>

    <p>
      Possible values include:
    </p>

    <div class="example-box">

      <p>
        170 cm
      </p>

      <p>
        170.1 cm
      </p>

      <p>
        170.12 cm
      </p>

      <p>
        170.123 cm
      </p>

    </div>

    <p>
      No matter how precise a measurement becomes,
      additional values can always exist between two nearby numbers.
    </p>

    <p>
      This alone does not define a continuous variable. Between two fractions there is always another fraction, and yet all fractions can be written as an infinite list. What counts is how the probability is spread: over intervals, with none left on a single value.
    </p>

    <h2>Discrete Versus Continuous</h2>

    <div class="table-wrap">

      <table>
<caption>Discrete and continuous random variables compared</caption>

        <thead>

          <tr>
            <th scope="col">Discrete</th>
            <th scope="col">Continuous</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Counts</td>
            <td>Measurements</td>
          </tr>

          <tr>
            <td>Countable values</td>
            <td>Infinite values in intervals</td>
          </tr>

          <tr>
            <td>PMF used</td>
            <td>PDF used</td>
          </tr>

          <tr>
            <td>Individual values can have probability</td>
            <td>Individual values have probability zero</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>The Surprising Property</h2>

    <p>
      One of the most surprising ideas in probability is:
    </p>

    <div class="concept-box">

      <strong>Important:</strong>

      <p>
        The probability of any single value of a continuous random variable is zero.
      </p>

    </div>

    <p>
      For example:
    </p>

    
    \[
    P(X=170\ \mathrm{cm})=0\quad\text{for an idealized continuous height variable}
    \]


    <p>
      even though 170 cm is a possible height.
    </p>

    <h2>Why Is the Probability Zero?</h2>

    <p>
      Infinitely many possible values are not the reason. The number of trials until the first success can be 1, 2, 3, and so on without end, and each of these values has a positive probability.
    </p>

    <p>
      The reason is the density. The probability of an interval is the area above it. If the interval around 170 cm becomes shorter and shorter, this area shrinks to zero, and a single point has no width at all.
    </p>

    <p>
      Probability is assigned to intervals rather than individual values.
    </p>

    <h2>Probabilities Are About Ranges</h2>

    <p>
      Instead of asking:
    </p>

    <div class="example-box">

      <p>
        What is the probability that height equals exactly 170 cm?
      </p>

    </div>

    <p>
      we ask:
    </p>

    <div class="example-box">

      <p>
        What is the probability that height lies between 165 cm and 175 cm?
      </p>

    </div>

    <p>
      Continuous probability focuses on intervals.
    </p>

    <h2>Probability Density Functions (PDFs)</h2>

    <p>
      Continuous random variables use a probability density function rather than a probability mass function.
    </p>

    <div class="concept-box">

      <strong>Definition:</strong>

      <p>
        A probability density function describes how probability is distributed across the values of a continuous random variable.
      </p>

    </div>

    <h2>Density Is Not Probability</h2>

    <p>
      A common misconception is that the value of a density function is itself a probability.
    </p>

    <p>
      This is incorrect.
    </p>

    <p>
      Density indicates how concentrated probability is around a location.
    </p>

    <p>
      Actual probabilities are obtained from areas under the density curve.
    </p>

    <h2>The Area Interpretation</h2>

    <p>
      For continuous variables:
    </p>

    <div class="concept-box">

      <strong>Core principle:</strong>

      <p>
        Probability equals area under the density curve.
      </p>

    </div>

    <p>
      This interpretation is central to continuous probability theory.
    </p>

    <h2>Total Probability Equals One</h2>

    <p>
      Just as PMFs must sum to one,
      PDFs must satisfy an equivalent condition.
    </p>

    <p>
      The total area under the density curve must equal one.
    </p>

    <div class="example-box">

      <p>
        Entire area under the PDF = 1
      </p>

    </div>

    <p>
      This ensures that some value of the random variable must occur.
    </p>

    <h2>Probability Between Two Values</h2>

    <p>
      For continuous variables,
      probabilities are calculated over intervals.
    </p>

    <p>
      For example:
    </p>

    <div class="example-box">

      <p>
        Probability that height lies between 165 cm and 175 cm
      </p>

    </div>

    <p>
      corresponds to the area under the density curve between those values.
    </p>

    <h2>Continuous Variables in Practice</h2>

    <p>
      Many scientific and engineering measurements are modeled as continuous variables.
    </p>

    <ul class="bullets">

      <li>Temperature</li>

      <li>Pressure</li>

      <li>Distance</li>

      <li>Time</li>

      <li>Speed</li>

      <li>Voltage</li>

    </ul>

    <p>
      Continuous models often provide accurate approximations even when measurements are recorded with finite precision.
    </p>

    <h2>The Normal Distribution Example</h2>

    <p>
      One of the most famous continuous distributions is the normal distribution.
    </p>

    <p>
      It produces the familiar bell-shaped curve.
    </p>

    <p>
      Many naturally occurring measurements are approximately normal.
    </p>

    <p>
      Later lessons will examine this distribution in detail.
    </p>

    <h2>Continuous Variables and Data Science</h2>

    <p>
      Continuous random variables appear throughout data science and analytics.
    </p>

    <div class="example-box">

      <p>
        Customer spending
      </p>

      <p>
        Response times
      </p>

      <p>
        Sensor measurements
      </p>

      <p>
        Financial returns
      </p>

    </div>

    <p>
      Continuous probability models help describe uncertainty in these measurements.
    </p>

    <h2>A Different Probability Mindset</h2>

    <p>
      Discrete probability focuses on individual outcomes.
    </p>

    <p>
      Continuous probability focuses on intervals and areas.
    </p>

    <p>
      This conceptual shift is one of the most important transitions in probability theory.
    </p>

    <h2>Connecting Discrete and Continuous Variables</h2>

    <p>
      Both discrete and continuous random variables describe uncertainty.
    </p>

    <p>
      The difference lies in the set of possible values and the way probabilities are represented.
    </p>

    <p>
      Understanding both types is essential before studying probability distributions more deeply.
    </p>

    <h2>Looking Ahead</h2>

    <p>
      We now understand the two major categories of random variables. Some variables combine both, and the next lesson shows an example.
    </p>

    <p>
      The next lesson introduces the cumulative distribution function (CDF),
      a tool that applies to both discrete and continuous random variables and provides a unified way to describe probabilities.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Continuous random variables represent measurements</li>

        <li>They can take infinitely many values within intervals</li>

        <li>Individual values have probability zero</li>

        <li>Probabilities are assigned to ranges of values</li>

        <li>Continuous variables use probability density functions (PDFs)</li>

        <li>Probability corresponds to area under a density curve</li>

        <li>The total area under a PDF equals one</li>

        <li>Continuous models are widely used in science, engineering, and data science</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/probability/random-variables/discrete-random-variables/">
         ← Previous: Discrete Random Variables
      </a>

      <a class="btn"
         href="/probability/random-variables/cumulative-distribution-function/">
         Next: Cumulative Distribution Function →
      </a>

    </div>

  </div>

</section>