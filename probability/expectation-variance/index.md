---
layout: default
title: Block 4 — Expectation & Variability
description: Deepen your understanding of expectation, variance, covariance, correlation, and indicator variables—the mathematical tools that power statistical modeling and inference.
permalink: /probability/expectation-variance/
sidebar: false
learning_resource: true
translation_pair: expectation-variance-hub
---

<!-- SAVE BLOCK PROGRESS -->
<script>
(function () {

  const KEY = "esa_continue_probability_last_block_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/probability/expectation-variance/",
    label: "Block 4 — Expectation & Variability",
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
        <span class="badge">Block 4</span>
        <span class="badge">Expectation</span>
        <span class="badge">Variability</span>
      </div>

      <h1>Block 4 — Expectation & Variability</h1>

    <p><a href="/ar/probability/expectation-variance/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذه الوحدة بالعربية</a></p>

      <p class="lead">
        Probability distributions describe uncertainty.
      </p>

      <p class="lead">
        This block develops the mathematical tools used to summarize,
        compare, and analyze random variables. These ideas are essential
        for statistical inference, regression, machine learning,
        and quantitative decision-making.
      </p>

      <p class="muted-mini">
        6 lessons • Mathematical foundations • Builds on Random Variables • Prepares for Common Distributions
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
          📐
        </div>

        <div>

          <strong>Why this block matters</strong>

          <p>
            Expectation and variance are among the most important concepts
            in all of probability and statistics.
            They allow us to quantify long-run averages,
            uncertainty, and, through covariance, linear dependence.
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
          <div class="mini-body">Core probability theory</div>
        </div>

        <div class="mini">
          <div class="mini-title">Main skill</div>
          <div class="mini-body">
            Analyze random variables mathematically
          </div>
        </div>

        <div class="mini">
          <div class="mini-title">Next block</div>
          <div class="mini-body">
            Common Distributions
          </div>
        </div>

      </div>

    </div>

  </div>

</section>

<!-- CONTINUE READING -->

<section
  class="section"
  id="continue-reading-probability-ev"
  style="display:none;"
>

  <div class="callout">

    <div class="callout-copy">

      <h2>Continue reading</h2>

      <p
        id="continue-reading-probability-ev-label"
        class="muted-mini"
      ></p>

      <a
        class="btn"
        id="continue-reading-probability-ev-btn"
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
      These lessons develop the mathematical operators used throughout
      probability, statistical inference, machine learning, and quantitative modeling.
    </p>

  </div>

  <div class="grid grid-2">

    <!-- LESSON 1 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/expectation-variance/linearity-of-expectation/">
          Linearity of Expectation
        </a>
      </h3>

      <p>
        Learn the most powerful rule in probability:
        expectations combine linearly even when variables are not independent.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Expectation</span>
        <span class="pill">Linearity</span>
        <span class="pill">Core Rule</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/expectation-variance/linearity-of-expectation/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 2 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/expectation-variance/variance-rules-and-sums/">
          Variance Rules & Sums of Variables
        </a>
      </h3>

      <p>
        Learn how variance changes under scaling,
        shifting, and addition,
        and when variances can be added directly.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Variance</span>
        <span class="pill">Sums</span>
        <span class="pill">Variability</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/expectation-variance/variance-rules-and-sums/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 3 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/expectation-variance/covariance/">
          Covariance
        </a>
      </h3>

      <p>
        Learn how covariance measures whether random variables
        tend to move together and why it appears in variance formulas.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Covariance</span>
        <span class="pill">Dependence</span>
        <span class="pill">Joint Behavior</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/expectation-variance/covariance/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 4 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/expectation-variance/correlation/">
          Correlation
        </a>
      </h3>

      <p>
        Learn how correlation standardizes covariance,
        how to interpret it correctly,
        and why correlation does not imply causation.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Correlation</span>
        <span class="pill">Association</span>
        <span class="pill">Interpretation</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/expectation-variance/correlation/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 5 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/expectation-variance/indicator-random-variables/">
          Indicator Random Variables
        </a>
      </h3>

      <p>
        Transform events into algebraic objects and simplify
        complex counting and expectation problems.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Indicators</span>
        <span class="pill">Counting</span>
        <span class="pill">Technique</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/expectation-variance/indicator-random-variables/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 6 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/expectation-variance/applications-mini-cases/">
          Applications: Mini Cases
        </a>
      </h3>

      <p>
        Apply expectation, variance, covariance,
        and indicator-variable techniques to realistic probability problems.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Applications</span>
        <span class="pill">Modeling</span>
        <span class="pill">Practice</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/expectation-variance/applications-mini-cases/"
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
        Random variables describe uncertainty.
        This block develops the mathematical tools used to summarize
        and compare random variables before studying the major probability distributions.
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
              <td>Expectation</td>
              <td>Foundation of statistical estimation and prediction</td>
            </tr>

            <tr>
              <td>Variance</td>
              <td>Measures uncertainty and sampling variability</td>
            </tr>

            <tr>
              <td>Covariance</td>
              <td>Used in multivariate statistics and regression</td>
            </tr>

            <tr>
              <td>Correlation</td>
              <td>Measures association between variables</td>
            </tr>

            <tr>
              <td>Indicator Variables</td>
              <td>Powerful tools for probability proofs and counting</td>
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

        <li>Use linearity of expectation confidently</li>

        <li>Apply variance rules correctly</li>

        <li>Understand when variances add</li>

        <li>Interpret covariance appropriately</li>

        <li>Interpret correlation correctly and cautiously</li>

        <li>Use indicator variables to simplify probability problems</li>

        <li>Prepare for Common Probability Distributions</li>

      </ul>

    </div>

    <div class="callout-side">

      <div class="mini">

        <div class="mini-title">Next block</div>

        <div class="mini-body">
          Continue to <strong>Common Distributions</strong>
        </div>

      </div>

      <div class="mini">

        <div class="mini-title">Core idea</div>

        <div class="mini-body">
          Expectation is the long-run average, and variance measures the spread around it. The expectation need not be a typical value: a fair die has expectation 3.5.
        </div>

      </div>

      <div class="mini">

        <div class="mini-title">Big transition</div>

        <div class="mini-body">
          These tools become the language used to compare probability models.
        </div>

      </div>

    </div>

  </div>

</section>

<section class="section" id="self-check" aria-labelledby="esa-ev-check-heading">
  <div class="content-narrow esa-self-check" id="esa-ev-check" data-self-check>
    <h2 id="esa-ev-check-heading">Check Your Understanding: Expectation &amp; Variability</h2>
    <p>Six questions about the lessons of this block. After each answer you get an explanation and a link to the lesson. Answers are not saved or transmitted.</p>
    <fieldset data-answer="b" data-lesson="/probability/expectation-variance/linearity-of-expectation/" data-title="Linearity of Expectation">
      <legend>1. E(X) = 3 and E(Y) = 5, and X and Y are dependent. What is E(2X + Y)?</legend>
      <label><input type="radio" name="esa-ev-check-1" value="a" data-why="Linearity of expectation does not need independence."> <span>It cannot be found without knowing the dependence.</span></label>
      <label><input type="radio" name="esa-ev-check-1" value="b" data-why="2 × 3 + 5 = 11, whether or not X and Y are independent."> <span>11</span></label>
      <label><input type="radio" name="esa-ev-check-1" value="c" data-why="This is E(X + Y). The factor 2 is missing."> <span>8</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/probability/expectation-variance/variance-rules-and-sums/" data-title="Variance Rules and Sums">
      <legend>2. X and Y are independent with variances 4 and 9. What is Var(X − Y)?</legend>
      <label><input type="radio" name="esa-ev-check-2" value="a" data-why="A variance cannot be negative."> <span>−5</span></label>
      <label><input type="radio" name="esa-ev-check-2" value="b" data-why="This is (3 − 2)², the result for a correlation of 1."> <span>1</span></label>
      <label><input type="radio" name="esa-ev-check-2" value="c" data-why="For independent variables the variances add up, also for a difference: 4 + 9 = 13."> <span>13</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/probability/expectation-variance/covariance/" data-title="Covariance">
      <legend>3. The covariance of X and Y is 0. What can you conclude?</legend>
      <label><input type="radio" name="esa-ev-check-3" value="a" data-why="For example, if X is −1, 0 or 1 with equal probability and Y = X², the covariance is 0 although X determines Y."> <span>There is no linear association, but X and Y may be dependent.</span></label>
      <label><input type="radio" name="esa-ev-check-3" value="b" data-why="The reverse is true: independence gives covariance 0 when the means exist."> <span>X and Y are independent.</span></label>
      <label><input type="radio" name="esa-ev-check-3" value="c" data-why="The covariance does not compare the means."> <span>X and Y have the same mean.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/probability/expectation-variance/correlation/" data-title="Correlation">
      <legend>4. The correlation of height in centimetres and weight is 0.6. Height is now recorded in metres. What is the correlation?</legend>
      <label><input type="radio" name="esa-ev-check-4" value="a" data-why="The covariance is divided by 100, and so is the standard deviation of height."> <span>0.006</span></label>
      <label><input type="radio" name="esa-ev-check-4" value="b" data-why="A correlation always lies between −1 and 1."> <span>60</span></label>
      <label><input type="radio" name="esa-ev-check-4" value="c" data-why="The correlation has no unit, so a change of unit does not affect it."> <span>0.6</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/probability/expectation-variance/indicator-random-variables/" data-title="Indicator Random Variables">
      <legend>5. Each of 10 people wins a prize with probability 0.2. The results are not independent. What is the expected number of winners?</legend>
      <label><input type="radio" name="esa-ev-check-5" value="a" data-why="The number of winners is a sum of 10 indicators with expectation 0.2 each. Expectations add without independence."> <span>2</span></label>
      <label><input type="radio" name="esa-ev-check-5" value="b" data-why="The dependence changes the variance of the number, not its expectation."> <span>It is unknown because of the dependence.</span></label>
      <label><input type="radio" name="esa-ev-check-5" value="c" data-why="This is the expectation of the indicator for one person."> <span>0.2</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="b" data-lesson="/probability/expectation-variance/applications-mini-cases/" data-title="Applications and Mini Cases">
      <legend>6. Two investments each have standard deviation 10, and their correlation is 0. You put half of the money into each. What is the standard deviation of the result?</legend>
      <label><input type="radio" name="esa-ev-check-6" value="a" data-why="This would be the result for a correlation of 1, where dividing the money does not reduce the risk."> <span>10</span></label>
      <label><input type="radio" name="esa-ev-check-6" value="b" data-why="The variance is 0.25 × 100 + 0.25 × 100 = 50, and √50 ≈ 7.1."> <span>About 7.1</span></label>
      <label><input type="radio" name="esa-ev-check-6" value="c" data-why="This halves the risk. For two investments of equal risk it would need a correlation of −0.5."> <span>5</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <p class="esa-check-score" role="status" aria-live="polite"></p>
    <button type="button" class="btn btn-outline esa-check-reset">Start again</button>
    <noscript><p class="esa-noscript" role="note">The feedback needs JavaScript. Correct answers: 1: second option; 2: third option; 3: first option; 4: third option; 5: first option; 6: second option.</p></noscript>
  </div>
</section>
<script src="/js/self-check.js" defer></script>

<!-- NAVIGATION -->

<section class="section section-slim">

  <div class="lesson-nav">

    <a class="btn btn-outline" href="/probability/random-variables/">
      ← Previous Block: Random Variables
    </a>

    <a class="btn" href="/probability/distributions/">
      Next Block: Common Distributions →
    </a>

  </div>

</section>

<!-- CONTINUE READING SCRIPT -->
<script>
(function () {
  try {
    const KEY = "esa_continue_probability_expectation_variance_lesson_v0";
    const raw = localStorage.getItem(KEY);
    if (!raw) return;
    const data = JSON.parse(raw);
    // Match only exact, published lesson hrefs belonging to this block.
    // Prefix matches are insufficient: queries, fragments, traversal and other blocks are rejected.
    const publishedTitles = {
      "/probability/expectation-variance/linearity-of-expectation/": "Linearity of Expectation",
      "/probability/expectation-variance/variance-rules-and-sums/": "Variance Rules & Sums of Variables",
      "/probability/expectation-variance/covariance/": "Covariance",
      "/probability/expectation-variance/correlation/": "Correlation",
      "/probability/expectation-variance/indicator-random-variables/": "Indicator Random Variables",
      "/probability/expectation-variance/applications-mini-cases/": "Applications: Mini Cases"
};
    // Exact routes and canonical labels only, with route-specific historical aliases.
    const historical = {
      "/probability/expectation-variance/variance-rules-and-sums/": ["Variance Rules and Sums"],
      "/probability/expectation-variance/applications-mini-cases/": ["Applications and Mini Cases"]
    };
    if (!data || typeof data !== "object" || Array.isArray(data) ||
        typeof data.url !== "string" || typeof data.label !== "string" ||
        !Object.prototype.hasOwnProperty.call(publishedTitles,data.url) ||
        (data.label !== publishedTitles[data.url] &&
         !(historical[data.url] || []).includes(data.label)) ||
        (Object.prototype.hasOwnProperty.call(data,"ts") &&
         (!Number.isSafeInteger(data.ts) || data.ts <= 0 ||
          data.ts > Date.now() + 5 * 60 * 1000))) return;

    const wrap = document.getElementById("continue-reading-probability-ev");
    const label = document.getElementById("continue-reading-probability-ev-label");
    const btn = document.getElementById("continue-reading-probability-ev-btn");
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
