---
layout: default
title: Block 7 — Sampling Distributions
description: Understand sampling distributions, standard error, z and t statistics, chi-square and F distributions, and how probability becomes statistical inference.
permalink: /probability/sampling-distributions/
sidebar: false
learning_resource: true
translation_pair: sampling-distributions-hub
---

<!-- SAVE BLOCK PROGRESS -->
<script>
(function () {

  const KEY = "esa_continue_probability_last_block_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/probability/sampling-distributions/",
    label: "Block 7 — Sampling Distributions",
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
        <span class="badge">Block 7</span>
        <span class="badge">Sampling</span>
        <span class="badge">Inference Bridge</span>
      </div>

      <h1>Block 7 — Sampling Distributions</h1>

      <p><a href="/ar/probability/sampling-distributions/" lang="ar" dir="rtl" hreflang="ar">افتح هذه الوحدة بالعربية</a></p>

      <p class="lead">
        A statistic is a random variable.
      </p>

      <p class="lead">
        This block explains why sample statistics have distributions,
        how standard error measures estimator uncertainty,
        and how z, t, chi-square, and F distributions become the foundation
        of statistical inference.
      </p>

      <p class="muted-mini">
        6 lessons • Final probability block • Builds on LLN & CLT • Prepares for Statistical Inference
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
          🧪
        </div>

        <div>

          <strong>Why this block matters</strong>

          <p>
            Sampling distributions explain how sample results vary from sample to sample.
            They are the mathematical bridge between probability theory and confidence intervals,
            hypothesis tests, regression, ANOVA, and statistical decision-making.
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
          <div class="mini-body">Inference bridge</div>
        </div>

        <div class="mini">
          <div class="mini-title">Main skill</div>
          <div class="mini-body">
            Understand distributions of statistics
          </div>
        </div>

        <div class="mini">
          <div class="mini-title">Next section</div>
          <div class="mini-body">
            Statistical Inference
          </div>
        </div>

      </div>

    </div>

  </div>

</section>

<!-- CONTINUE READING -->

<section
  class="section"
  id="continue-reading-probability-sampling"
  style="display:none;"
>

  <div class="callout">

    <div class="callout-copy">

      <h2>Continue reading</h2>

      <p
        id="continue-reading-probability-sampling-label"
        class="muted-mini"
      ></p>

      <a
        class="btn"
        id="continue-reading-probability-sampling-btn"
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
      These lessons complete the Probability unit by showing how probability
      distributions become the working machinery of statistical inference.
    </p>

  </div>

  <div class="grid grid-2">

    <!-- LESSON 1 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/sampling-distributions/what-is-a-sampling-distribution/">
          What Is a Sampling Distribution?
        </a>
      </h3>

      <p>
        Learn why statistics vary from sample to sample
        and why every statistic has its own probability distribution.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Sampling</span>
        <span class="pill">Statistic</span>
        <span class="pill">Distribution</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/sampling-distributions/what-is-a-sampling-distribution/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 2 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/sampling-distributions/standard-error-and-estimators/">
          Standard Error & Estimators
        </a>
      </h3>

      <p>
        Understand standard error as the uncertainty scale of an estimator
        and connect it to bias, variability, and consistency.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Standard Error</span>
        <span class="pill">Estimators</span>
        <span class="pill">Uncertainty</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/sampling-distributions/standard-error-and-estimators/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 3 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/sampling-distributions/z-statistic-and-ci/">
          z-Statistic & Confidence Intervals
        </a>
      </h3>

      <p>
        Learn how normal logic creates z-statistics and confidence intervals
        when the population standard deviation is known.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">z-Statistic</span>
        <span class="pill">Confidence Interval</span>
        <span class="pill">Normal</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/sampling-distributions/z-statistic-and-ci/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 4 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/sampling-distributions/t-distribution-and-t-test/">
          t-Distribution & the t-Statistic
        </a>
      </h3>

      <p>
        Understand why the t distribution replaces the normal distribution
        when population variability is unknown.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">t Distribution</span>
        <span class="pill">Degrees of Freedom</span>
        <span class="pill">Unknown σ</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/sampling-distributions/t-distribution-and-t-test/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 5 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/sampling-distributions/chi-square-and-variance/">
          Chi-Square Distribution & Variance Inference
        </a>
      </h3>

      <p>
        Learn how the chi-square distribution arises from sample variance
        and supports inference about population variance.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Chi-Square</span>
        <span class="pill">Variance</span>
        <span class="pill">Inference</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/sampling-distributions/chi-square-and-variance/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 6 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/sampling-distributions/f-distribution-and-anova-preview/">
          F Distribution & ANOVA Preview
        </a>
      </h3>

      <p>
        Understand F distributions as ratios of variances
        and preview their role in ANOVA and regression testing.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">F Distribution</span>
        <span class="pill">ANOVA</span>
        <span class="pill">Ratios</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/sampling-distributions/f-distribution-and-anova-preview/"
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
        Probability studies random variables.
        Inference studies statistics computed from samples.
        Sampling distributions connect these two worlds by treating sample statistics
        as random variables with predictable behavior.
      </p>

      <div class="table-wrap">

        <table>
<caption>Concepts of this block and why they matter for inference</caption>

          <thead>

            <tr>
              <th scope="col">Concept</th>
              <th scope="col">Why it matters for inference</th>
            </tr>

          </thead>

          <tbody>

            <tr>
              <td>Sampling Distribution</td>
              <td>Describes how a statistic varies across repeated samples</td>
            </tr>

            <tr>
              <td>Standard Error</td>
              <td>Quantifies estimator uncertainty</td>
            </tr>

            <tr>
              <td>z Statistic</td>
              <td>Supports normal-based confidence intervals and tests</td>
            </tr>

            <tr>
              <td>t Distribution</td>
              <td>Handles unknown population variability</td>
            </tr>

            <tr>
              <td>Chi-Square Distribution</td>
              <td>Supports variance inference</td>
            </tr>

            <tr>
              <td>F Distribution</td>
              <td>Supports variance comparisons, ANOVA, and regression tests</td>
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

        <li>Explain what a sampling distribution is</li>

        <li>Understand why statistics vary from sample to sample</li>

        <li>Use standard error as the uncertainty scale of estimation</li>

        <li>Understand z and t statistics</li>

        <li>Understand chi-square logic for variance inference</li>

        <li>Understand F distributions as ratios of variances</li>

        <li>Prepare for confidence intervals and hypothesis testing</li>

      </ul>

    </div>

    <div class="callout-side">

      <div class="mini">

        <div class="mini-title">Next section</div>

        <div class="mini-body">
          Continue to <strong>Statistical Inference</strong>
        </div>

      </div>

      <div class="mini">

        <div class="mini-title">Core idea</div>

        <div class="mini-body">
          Statistics are random variables because samples are random.
        </div>

      </div>

      <div class="mini">

        <div class="mini-title">Big transition</div>

        <div class="mini-body">
          This block completes the bridge from probability to inference.
        </div>

      </div>

    </div>

  </div>

</section>

<section class="section" id="self-check" aria-labelledby="esa-samp-check-heading">
  <div class="content-narrow esa-self-check" id="esa-samp-check" data-self-check>
    <h2 id="esa-samp-check-heading">Check Your Understanding: Sampling Distributions</h2>
    <p>Six questions about the lessons of this block. After each answer you get an explanation and a link to the lesson. Answers are not saved or transmitted.</p>
    <fieldset data-answer="b" data-lesson="/probability/sampling-distributions/what-is-a-sampling-distribution/" data-title="What Is a Sampling Distribution?">
      <legend>1. What does the sampling distribution of the mean describe?</legend>
      <label><input type="radio" name="esa-samp-check-1" value="a" data-why="That is the distribution of the data in the sample."> <span>The values in one sample</span></label>
      <label><input type="radio" name="esa-samp-check-1" value="b" data-why="A sampling distribution belongs to a statistic. It shows how the statistic varies from sample to sample."> <span>The means of all possible samples of the same size</span></label>
      <label><input type="radio" name="esa-samp-check-1" value="c" data-why="That is the population distribution. It does not depend on a sample size."> <span>The values in the population</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/probability/sampling-distributions/standard-error-and-estimators/" data-title="Standard Error and Estimators">
      <legend>2. The standard error of a mean is 2 with n = 100 independent observations. What is it with n = 400 from the same population?</legend>
      <label><input type="radio" name="esa-samp-check-2" value="a" data-why="The standard error is proportional to 1/√n. Four times the data halve it."> <span>1</span></label>
      <label><input type="radio" name="esa-samp-check-2" value="b" data-why="This divides by the factor for n. The standard error falls only with the square root of n."> <span>0.5</span></label>
      <label><input type="radio" name="esa-samp-check-2" value="c" data-why="More data make the mean more precise, not less."> <span>8</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/probability/sampling-distributions/z-statistic-and-ci/" data-title="Z Statistic and Confidence Intervals">
      <legend>3. An estimate of 50 with a standard error of 3 gives the 95% interval 44.12 to 55.88. Which statement is correct?</legend>
      <label><input type="radio" name="esa-samp-check-3" value="a" data-why="The interval is about the parameter, not about single observations."> <span>95% of the data lie between 44.12 and 55.88.</span></label>
      <label><input type="radio" name="esa-samp-check-3" value="b" data-why="The parameter is fixed. The 95% belongs to the method, not to one finished interval."> <span>The parameter lies in this interval with probability 95%.</span></label>
      <label><input type="radio" name="esa-samp-check-3" value="c" data-why="The confidence level describes the long-run success of the method."> <span>Intervals built in this way contain the parameter in about 95% of samples.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/probability/sampling-distributions/t-distribution-and-t-test/" data-title="t Distribution and t Test">
      <legend>4. A small sample comes from a normal population with unknown σ. Why is the t distribution used for the mean?</legend>
      <label><input type="radio" name="esa-samp-check-4" value="a" data-why="The extra variation from estimating σ gives the t distribution its heavier tails."> <span>Because s replaces σ and varies from sample to sample</span></label>
      <label><input type="radio" name="esa-samp-check-4" value="b" data-why="The sample mean is unbiased for every sample size."> <span>Because the mean is biased in small samples</span></label>
      <label><input type="radio" name="esa-samp-check-4" value="c" data-why="The population is normal here. The t distribution is not a correction for skewness."> <span>Because the population is skewed</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="b" data-lesson="/probability/sampling-distributions/chi-square-and-variance/" data-title="Chi-Square and Variance">
      <legend>5. A 95% interval for σ² is built with the chi-square distribution, but the population has much heavier tails than the normal distribution. What happens to the coverage in larger samples?</legend>
      <label><input type="radio" name="esa-samp-check-5" value="a" data-why="The theorem helps the mean. The chi-square interval for σ² depends on normality at every sample size."> <span>It reaches 95% because of the central limit theorem.</span></label>
      <label><input type="radio" name="esa-samp-check-5" value="b" data-why="The variance of S² depends on the tails of the population, and a larger sample does not repair this."> <span>It stays below 95%.</span></label>
      <label><input type="radio" name="esa-samp-check-5" value="c" data-why="This happens with lighter tails than normal, not with heavier ones."> <span>It rises above 95%.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/probability/sampling-distributions/f-distribution-and-anova-preview/" data-title="F Distribution and ANOVA Preview">
      <legend>6. An ANOVA of three groups gives F = 1.93 and p = 0.165. What can you conclude at the 5% level?</legend>
      <label><input type="radio" name="esa-samp-check-6" value="a" data-why="A non-significant result does not prove equality. The sample may be too small."> <span>The three population means are equal.</span></label>
      <label><input type="radio" name="esa-samp-check-6" value="b" data-why="ANOVA does not say which means differ, and here it does not even show a difference."> <span>The group with the largest mean differs from the others.</span></label>
      <label><input type="radio" name="esa-samp-check-6" value="c" data-why="Differences of this size are not unusual when all population means are equal."> <span>The data do not show a difference, but one may exist.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <p class="esa-check-score" role="status" aria-live="polite"></p>
    <button type="button" class="btn btn-outline esa-check-reset">Start again</button>
    <noscript><p class="esa-noscript" role="note">The feedback needs JavaScript. Correct answers: 1: second option; 2: first option; 3: third option; 4: first option; 5: second option; 6: third option.</p></noscript>
  </div>
</section>
<script src="/js/self-check.js" defer></script>

<!-- NAVIGATION -->

<section class="section section-slim">

  <div class="lesson-nav">

    <a class="btn btn-outline" href="/probability/lln-clt/">
      ← Previous Block: Law of Large Numbers & CLT
    </a>

    <a class="btn" href="/inference/">
      Next Section: Statistical Inference →
    </a>

  </div>

</section>

<!-- CONTINUE READING SCRIPT -->
<script>
(function () {
  try {
    const KEY = "esa_continue_probability_sampling_distributions_lesson_v0";
    const raw = localStorage.getItem(KEY);
    if (!raw) return;
    const data = JSON.parse(raw);
    // Match only exact, published lesson hrefs belonging to this block.
    // Prefix matches are insufficient: queries, fragments, traversal and other blocks are rejected.
    const published = new Set(
      Array.from(document.querySelectorAll("#lessons .lesson-card h3 a[href]"),
        link => link.getAttribute("href"))
        .filter(url => typeof url === "string" &&
          /^\/probability\/sampling-distributions\/[a-z0-9-]+\/$/.test(url))
    );
    if (!data || typeof data.url !== "string" ||
        typeof data.label !== "string" || !published.has(data.url)) return;
    // Accept only the canonical title for this published lesson, or the one
    // historically saved by that same lesson URL; never trust arbitrary labels.
    const legacyTitles = {
      "/probability/sampling-distributions/standard-error-and-estimators/": "Standard Error and Estimators",
      "/probability/sampling-distributions/z-statistic-and-ci/": "Z Statistic and Confidence Intervals",
      "/probability/sampling-distributions/t-distribution-and-t-test/": "t Distribution and t Test",
      "/probability/sampling-distributions/chi-square-and-variance/": "Chi-Square and Variance",
      "/probability/sampling-distributions/f-distribution-and-anova-preview/": "F Distribution and ANOVA Preview"
    };
    const lesson = Array.from(
      document.querySelectorAll("#lessons .lesson-card h3 a[href]"))
      .find(link => link.getAttribute("href") === data.url);
    if (!lesson) return;
    const currentTitle = lesson.textContent.trim();
    if (data.label !== currentTitle && data.label !== legacyTitles[data.url]) return;
    // Historical records without a ts field are still valid.
    if (Object.prototype.hasOwnProperty.call(data, "ts") &&
        (!Number.isSafeInteger(data.ts) || data.ts <= 0 ||
         data.ts > Date.now() + 5 * 60 * 1000)) return;

    const wrap = document.getElementById("continue-reading-probability-sampling");
    const label = document.getElementById("continue-reading-probability-sampling-label");
    const btn = document.getElementById("continue-reading-probability-sampling-btn");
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
