---
layout: default
title: Block 3 — Random Variables
description: Learn how random variables transform probability into quantitative models through PMFs, PDFs, CDFs, expectation, and variance.
permalink: /probability/random-variables/
sidebar: false
learning_resource: true
translation_pair: random-variables-hub
---

<!-- SAVE BLOCK PROGRESS -->
<script>
(function () {

  const KEY = "esa_continue_probability_last_block_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/probability/random-variables/",
    label: "Block 3 — Random Variables",
    ts: Date.now()
  }));
  } catch (_) {
    // Progress is optional when browser storage access is blocked.
  }

})();
</script>

<!-- HERO -->
<section class="hero hero-section">

  <div class="hero-card hero-split">

    <!-- LEFT -->

    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">Probability</span>
        <span class="badge">Block 3</span>
        <span class="badge">Random Variables</span>
        <span class="badge">Distributions</span>
      </div>

      <h1>Block 3 — Random Variables</h1>

      <p><a href="/ar/probability/random-variables/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذه الوحدة بالعربية</a></p>

      <p class="lead">
        Random variables transform uncertainty into numbers.
      </p>

      <p class="lead">
        This block moves probability from events and sets into quantitative models.
        It introduces probability distributions, expectation, variance,
        and the mathematical language used throughout modern statistics.
      </p>

      <p class="muted-mini">
        6 lessons • Core probability theory • Builds on Conditional Probability • Prepares for Expectation & Variability
      </p>

      <div class="hero-actions">

        <a class="btn" href="#lessons">
          Open Lessons
        </a>

        <a class="btn btn-outline" href="/probability/">
          Back to Probability
        </a>

      </div>

      <div class="hero-highlight">

        <div class="hero-highlight-icon">
          📈
        </div>

        <div>

          <strong>Why this block matters</strong>

          <p>
            Statistical inference, machine learning, forecasting,
            and data science all rely on probability distributions.
            Random variables provide the framework that makes these ideas possible.
          </p>

        </div>

      </div>

    </div>

    <!-- RIGHT -->

    <div class="hero-panel">

      <div class="panel-card">

        <h2 class="panel-title">Block overview</h2>

        <div class="mini">
          <div class="mini-title">Lessons</div>
          <div class="mini-body">6 structured lessons</div>
        </div>

        <div class="mini">
          <div class="mini-title">Level</div>
          <div class="mini-body">Core theory</div>
        </div>

        <div class="mini">
          <div class="mini-title">Main skill</div>
          <div class="mini-body">
            Model uncertainty numerically
          </div>
        </div>

        <div class="mini">
          <div class="mini-title">Next block</div>
          <div class="mini-body">
            Expectation & Variability
          </div>
        </div>

      </div>

    </div>

  </div>

</section>

<!-- CONTINUE READING -->

<section
  class="section"
  id="continue-reading-probability-rv"
  style="display:none;"
>

  <div class="callout">

    <div class="callout-copy">

      <h2>Continue reading</h2>

      <p
        id="continue-reading-probability-rv-label"
        class="muted-mini"
      ></p>

      <a
        class="btn"
        id="continue-reading-probability-rv-btn"
        href="#"
      >
        Continue
      </a>

    </div>

  </div>

</section>

<!-- LESSONS -->

<section class="section" id="lessons">

  <div class="section-head">

    <h2>Lessons</h2>

    <p>
      These lessons introduce the mathematical objects that connect
      probability theory to statistical modeling and inference.
    </p>

  </div>

  <div class="grid grid-2">

    <!-- LESSON 1 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/random-variables/what-is-a-random-variable/">
          What Is a Random Variable?
        </a>
      </h3>

      <p>
        Learn how random variables assign numerical values to outcomes
        and why this idea transforms probability into mathematics.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Definition</span>
        <span class="pill">Mapping</span>
        <span class="pill">Foundation</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/random-variables/what-is-a-random-variable/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 2 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/random-variables/discrete-random-variables/">
          Discrete Random Variables & PMF
        </a>
      </h3>

      <p>
        Learn probability mass functions,
        supports, summation rules,
        and modeling with discrete outcomes.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Discrete</span>
        <span class="pill">PMF</span>
        <span class="pill">Counting</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/random-variables/discrete-random-variables/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 3 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/random-variables/continuous-random-variables/">
          Continuous Random Variables & PDF
        </a>
      </h3>

      <p>
        Learn density functions,
        integration,
        and why individual values have probability zero.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Continuous</span>
        <span class="pill">PDF</span>
        <span class="pill">Density</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/random-variables/continuous-random-variables/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 4 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/random-variables/cumulative-distribution-function/">
          Cumulative Distribution Function (CDF)
        </a>
      </h3>

      <p>
        Learn the CDF,
        the one probability function that works for both
        discrete and continuous random variables.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">CDF</span>
        <span class="pill">Probability</span>
        <span class="pill">Distribution</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/random-variables/cumulative-distribution-function/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 5 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/random-variables/expectation/">
          Expectation (Mean of a Random Variable)
        </a>
      </h3>

      <p>
        Learn weighted averages,
        expected values,
        and one of the most important concepts in probability.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Expectation</span>
        <span class="pill">Mean</span>
        <span class="pill">Average</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/random-variables/expectation/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 6 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/random-variables/variance-and-standard-deviation/">
          Variance & Standard Deviation
        </a>
      </h3>

      <p>
        Learn how probability models measure variability,
        uncertainty,
        and dispersion around expected values.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Variance</span>
        <span class="pill">Spread</span>
        <span class="pill">Uncertainty</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/random-variables/variance-and-standard-deviation/"
      >
        Open lesson
      </a>

    </div>

  </div>

</section>

<!-- BLOCK MAP -->

<section class="section section-slim">

  <div class="callout">

    <div class="callout-copy">

      <h2>How this block fits into probability</h2>

      <p>
        Previous blocks focused on events and probabilities.
        This block introduces probability distributions,
        which become the primary objects studied throughout statistics.
      </p>

      <div class="table-wrap">

        <table>
<caption>Concepts of this block and why they matter later</caption>

          <thead>

            <tr>
              <th scope="col">Concept</th>
              <th scope="col">Why it matters later</th>
            </tr>

          </thead>

          <tbody>

            <tr>
              <td>Random Variables</td>
              <td>Foundation of statistical models</td>
            </tr>

            <tr>
              <td>PMF & PDF</td>
              <td>Describe probability distributions</td>
            </tr>

            <tr>
              <td>CDF</td>
              <td>Supports probability calculations and theory</td>
            </tr>

            <tr>
              <td>Expectation</td>
              <td>Central concept in inference and prediction</td>
            </tr>

            <tr>
              <td>Variance</td>
              <td>Measures uncertainty and variability</td>
            </tr>

          </tbody>

        </table>

      </div>

    </div>

  </div>

</section>

<!-- GOALS -->

<section class="section section-slim">

  <div class="callout">

    <div class="callout-copy">

      <h2>Goal of this block</h2>

      <ul class="bullets">

        <li>Translate random experiments into random variables</li>

        <li>Work correctly with PMFs and PDFs</li>

        <li>Interpret cumulative distribution functions</li>

        <li>Compute expectations and expected values</li>

        <li>Compute variance and standard deviation</li>

        <li>Understand probability distributions as models of uncertainty</li>

        <li>Prepare for Expectation & Variability</li>

      </ul>

    </div>

    <div class="callout-side">

      <div class="mini">

        <div class="mini-title">Next block</div>

        <div class="mini-body">
          Continue to <strong>Expectation & Variability</strong>
        </div>

      </div>

      <div class="mini">

        <div class="mini-title">Core idea</div>

        <div class="mini-body">
          Random variables convert uncertainty into mathematics.
        </div>

      </div>

      <div class="mini">

        <div class="mini-title">Big transition</div>

        <div class="mini-body">
          This is where probability becomes statistical modeling.
        </div>

      </div>

    </div>

  </div>

</section>

<section class="section" id="self-check" aria-labelledby="esa-rv-check-heading">
  <div class="content-narrow esa-self-check" id="esa-rv-check" data-self-check>
    <h2 id="esa-rv-check-heading">Check Your Understanding: Random Variables</h2>
    <p>Six questions about the lessons of this block. After each answer you get an explanation and a link to the lesson. Answers are not saved or transmitted.</p>
    <fieldset data-answer="b" data-lesson="/probability/random-variables/what-is-a-random-variable/" data-title="What Is a Random Variable?">
      <legend>1. You toss a coin three times, and X is the number of heads. What is X?</legend>
      <label><input type="radio" name="esa-rv-check-1" value="a" data-why="HHT is an outcome. X gives it the value 2."> <span>One of the results, such as HHT.</span></label>
      <label><input type="radio" name="esa-rv-check-1" value="b" data-why="For example, X gives HHT the number 2 and TTT the number 0."> <span>A function that gives every result a number.</span></label>
      <label><input type="radio" name="esa-rv-check-1" value="c" data-why="A probability is a fixed number. X changes with the result of the experiment."> <span>The probability of heads.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/probability/random-variables/discrete-random-variables/" data-title="Discrete Random Variables">
      <legend>2. X takes only the values 0, 1 and 2, with p(0) = 0.2 and p(1) = 0.5. What is p(2)?</legend>
      <label><input type="radio" name="esa-rv-check-2" value="a" data-why="The probabilities of all values add up to 1, so p(2) = 1 − 0.7."> <span>0.3</span></label>
      <label><input type="radio" name="esa-rv-check-2" value="b" data-why="This is p(0) + p(1), the probability of a value below 2."> <span>0.7</span></label>
      <label><input type="radio" name="esa-rv-check-2" value="c" data-why="This is p(0) × p(1). The missing probability comes from a sum, not from a product."> <span>0.1</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/probability/random-variables/continuous-random-variables/" data-title="Continuous Random Variables">
      <legend>3. X is uniform on the interval from 0 to 0.5, so its density there is 2. Which statement is correct?</legend>
      <label><input type="radio" name="esa-rv-check-3" value="a" data-why="This limit holds for probabilities. A density can be larger than 1 on a short interval."> <span>The density is wrong, because it cannot exceed 1.</span></label>
      <label><input type="radio" name="esa-rv-check-3" value="b" data-why="A density is not a probability. For a continuous variable, each single value has probability 0."> <span>P(X = 0.25) = 2</span></label>
      <label><input type="radio" name="esa-rv-check-3" value="c" data-why="Probabilities are areas under the density, and the total area is 1."> <span>The area under the density is 0.5 × 2 = 1, as it must be.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="b" data-lesson="/probability/random-variables/cumulative-distribution-function/" data-title="Cumulative Distribution Function (CDF)">
      <legend>4. The CDF of X has F(2) = 0.6 and F(5) = 0.9. What is P(2 &lt; X ≤ 5)?</legend>
      <label><input type="radio" name="esa-rv-check-4" value="a" data-why="This is P(X ≤ 5) and includes the values up to 2."> <span>0.9</span></label>
      <label><input type="radio" name="esa-rv-check-4" value="b" data-why="P(X ≤ 5) − P(X ≤ 2) = 0.9 − 0.6 = 0.3."> <span>0.3</span></label>
      <label><input type="radio" name="esa-rv-check-4" value="c" data-why="This is P(X &gt; 5) = 1 − 0.9."> <span>0.1</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/probability/random-variables/expectation/" data-title="Expectation">
      <legend>5. A ticket pays 10 dollars with probability 0.1 and nothing otherwise. What is the expected payout?</legend>
      <label><input type="radio" name="esa-rv-check-5" value="a" data-why="10 × 0.1 + 0 × 0.9 = 1. This is the average per ticket over many tickets, although no ticket pays 1 dollar."> <span>1 dollar</span></label>
      <label><input type="radio" name="esa-rv-check-5" value="b" data-why="This is the most likely payout, not the expected one."> <span>Nothing</span></label>
      <label><input type="radio" name="esa-rv-check-5" value="c" data-why="This would be correct if both payouts had the same probability."> <span>5 dollars</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/probability/random-variables/variance-and-standard-deviation/" data-title="Variance and Standard Deviation">
      <legend>6. X is 0 or 10, each with probability 0.5. What is its standard deviation?</legend>
      <label><input type="radio" name="esa-rv-check-6" value="a" data-why="This is the variance. The standard deviation is its square root."> <span>25</span></label>
      <label><input type="radio" name="esa-rv-check-6" value="b" data-why="This is the distance between the two values, not the spread around the mean."> <span>10</span></label>
      <label><input type="radio" name="esa-rv-check-6" value="c" data-why="The mean is 5, both values are 5 away from it, and √25 = 5."> <span>5</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <p class="esa-check-score" role="status" aria-live="polite"></p>
    <button type="button" class="btn btn-outline esa-check-reset">Start again</button>
    <noscript><p class="esa-noscript" role="note">The feedback needs JavaScript. Correct answers: 1: second option; 2: first option; 3: third option; 4: second option; 5: first option; 6: third option.</p></noscript>
  </div>
</section>
<script src="/js/self-check.js" defer></script>

<!-- NAVIGATION -->

<section class="section section-slim">

  <div class="lesson-nav">

    <a class="btn btn-outline" href="/probability/conditional/">
      ← Previous Block: Conditional Probability & Bayes
    </a>

    <a class="btn" href="/probability/expectation-variance/">
      Next Block: Expectation & Variability →
    </a>

  </div>

</section>

<!-- CONTINUE READING SCRIPT -->
<script>
(function () {
  try {
    const KEY = "esa_continue_probability_random_variables_lesson_v0";
    const raw = localStorage.getItem(KEY);
    if (!raw) return;
    const data = JSON.parse(raw);
    // Match only exact, published lesson hrefs belonging to this block.
    // Prefix matches are insufficient: queries, fragments, traversal and other blocks are rejected.
    const published = new Set([
      "/probability/random-variables/what-is-a-random-variable/",
      "/probability/random-variables/discrete-random-variables/",
      "/probability/random-variables/continuous-random-variables/",
      "/probability/random-variables/cumulative-distribution-function/",
      "/probability/random-variables/expectation/",
      "/probability/random-variables/variance-and-standard-deviation/"
    ]);
    if (!data || typeof data.url !== "string" ||
        typeof data.label !== "string" || !published.has(data.url)) return;
    // Only the published card title, or its exactly mapped historical title.
    const legacyTitles = {
      "/probability/random-variables/discrete-random-variables/": "Discrete Random Variables",
      "/probability/random-variables/continuous-random-variables/": "Continuous Random Variables",
      "/probability/random-variables/expectation/": "Expectation",
      "/probability/random-variables/variance-and-standard-deviation/": "Variance and Standard Deviation"
};
    const card = Array.from(document.querySelectorAll("#lessons .lesson-card h3 a[href]"))
      .find(a => a.getAttribute("href") === data.url);
    if (!card) return;
    const canonical = card.textContent.trim();
    if (data.label !== canonical && data.label !== legacyTitles[data.url]) return;
    // Missing timestamps are a supported legacy format. Invalid/future values aren't.
    if (Object.prototype.hasOwnProperty.call(data, "ts") &&
        (!Number.isSafeInteger(data.ts) || data.ts <= 0 ||
         data.ts > Date.now() + 300000)) return;

    const wrap = document.getElementById("continue-reading-probability-rv");
    const label = document.getElementById("continue-reading-probability-rv-label");
    const btn = document.getElementById("continue-reading-probability-rv-btn");
    if (!wrap || !label || !btn) return;
    const strong = document.createElement("strong");
    strong.textContent = data.label;
    label.replaceChildren("You last visited: ", strong);
    btn.href = data.url;
    wrap.style.display = "block";
  } catch (_) {
    // Malformed saved data and denied storage must never prevent navigation.
  }
})();
</script>
