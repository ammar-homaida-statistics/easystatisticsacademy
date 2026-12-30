---
layout: default
title: Block 3 — Hypothesis Testing
description: "Learn the logic of hypothesis testing: null models, test statistics, p-values, Type I and II errors, power, and decision-making under uncertainty."
permalink: /inference/hypothesis-testing/
sidebar: false
learning_resource: true
translation_pair: hypothesis-testing-hub
---

<!-- SAVE BLOCK PROGRESS -->
<script>
(function () {

  const KEY = "esa_continue_inference_last_block_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/inference/hypothesis-testing/",
    label: "Block 3 — Hypothesis Testing",
    ts: Date.now()
  }));
  } catch (_) {
    // Resume progress is optional when localStorage is denied.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card hero-split">

    <!-- LEFT -->

    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">Inference</span>
        <span class="badge">Block 3</span>
        <span class="badge">Testing</span>
        <span class="badge">p-values</span>
      </div>

      <h1>Block 3 — Hypothesis Testing</h1>

      <p><a href="/ar/inference/hypothesis-testing/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذه الوحدة بالعربية</a></p>

      <p class="lead">
        Hypothesis testing provides a formal framework for evaluating evidence
        and making decisions under uncertainty.
      </p>

      <p class="lead">
        This block develops testing logic from first principles,
        focusing on null models,
        p-values,
        error rates,
        and the interpretation of statistical evidence.
      </p>

      <p class="muted-mini">
        10 lessons • Core inferential reasoning • Builds on Confidence Intervals • Prepares for Classical Tests
      </p>

      <div class="hero-actions">

        <a class="btn" href="#lessons">
          Open Lessons
        </a>

        <a class="btn btn-outline" href="/inference/hypothesis-testing/summary/">
          Printable Summary
        </a>

        <a class="btn btn-outline" href="/inference/">
          Back to Statistical Inference
        </a>

      </div>

      <div class="hero-highlight">

        <div class="hero-highlight-icon">
          ⚖️
        </div>

        <div>

          <strong>Why this block matters</strong>

          <p>
            Hypothesis testing is one of the most widely used tools in statistics.
            Understanding its logic is essential for interpreting scientific evidence,
            evaluating claims,
            and avoiding common statistical misconceptions.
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
          <div class="mini-body">10 structured lessons</div>
        </div>

        <div class="mini">
          <div class="mini-title">Level</div>
          <div class="mini-body">Core statistical inference</div>
        </div>

        <div class="mini">
          <div class="mini-title">Main skill</div>
          <div class="mini-body">
            Evaluate evidence using formal tests
          </div>
        </div>

        <div class="mini">
          <div class="mini-title">Next block</div>
          <div class="mini-body">
            Classical Tests
          </div>
        </div>

      </div>

    </div>

  </div>

</section>

<!-- CONTINUE READING -->

<section
  class="section"
  id="continue-reading-inference-testing"
  style="display:none;"
>

  <div class="callout">

    <div class="callout-copy">

      <h2>Continue reading</h2>

      <p
        id="continue-reading-inference-testing-label"
        class="muted-mini"
      ></p>

      <a
        class="btn"
        id="continue-reading-inference-testing-btn"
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
      These lessons build the conceptual foundations of hypothesis testing
      before introducing specific statistical procedures.
    </p>

  </div>

  <div class="grid grid-2">

    <!-- LESSON 1 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/inference/hypothesis-testing/what-is-a-hypothesis-test/">
          What Is a Hypothesis Test?
        </a>
      </h3>

      <p>
        Learn how hypothesis tests formalize decision-making
        under uncertainty.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Testing</span>
        <span class="pill">Evidence</span>
        <span class="pill">Foundations</span>
      </div>

      <a
        class="btn btn-outline"
        href="/inference/hypothesis-testing/what-is-a-hypothesis-test/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 2 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/inference/hypothesis-testing/null-and-alternative/">
          Null and Alternative Hypotheses
        </a>
      </h3>

      <p>
        Understand the roles of H₀ and H₁
        and how hypotheses are formulated.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">H₀</span>
        <span class="pill">Alternative</span>
        <span class="pill">Setup</span>
      </div>

      <a
        class="btn btn-outline"
        href="/inference/hypothesis-testing/null-and-alternative/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 3 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/inference/hypothesis-testing/test-statistic-standardization/">
          Test Statistics and Standardization
        </a>
      </h3>

      <p>
        Learn how observed signals are converted
        into standardized evidence measures.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Test Statistic</span>
        <span class="pill">SE Units</span>
        <span class="pill">Standardization</span>
      </div>

      <a
        class="btn btn-outline"
        href="/inference/hypothesis-testing/test-statistic-standardization/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 4 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/inference/hypothesis-testing/p-value-meaning/">
          The p-Value: Meaning and Misinterpretation
        </a>
      </h3>

      <p>
        Understand what p-values represent,
        how they are computed,
        and common interpretation errors.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">p-value</span>
        <span class="pill">Interpretation</span>
        <span class="pill">Evidence</span>
      </div>

      <a
        class="btn btn-outline"
        href="/inference/hypothesis-testing/p-value-meaning/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 5 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/inference/hypothesis-testing/significance-level-alpha/">
          Significance Level (α) and Decision Rules
        </a>
      </h3>

      <p>
        Learn how significance levels control
        false positive risk and testing decisions.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Alpha</span>
        <span class="pill">Decision Rule</span>
        <span class="pill">Significance</span>
      </div>

      <a
        class="btn btn-outline"
        href="/inference/hypothesis-testing/significance-level-alpha/"
      >
        Open lesson
      </a>

    </div>

<!-- LESSON 6 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/inference/hypothesis-testing/type1-type2-errors/">
          Type I and Type II Errors
        </a>
      </h3>

      <p>
        Understand false positives,
        false negatives,
        and the trade-off between the two types of errors.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Type I</span>
        <span class="pill">Type II</span>
        <span class="pill">Errors</span>
      </div>

      <a
        class="btn btn-outline"
        href="/inference/hypothesis-testing/type1-type2-errors/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 7 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/inference/hypothesis-testing/power-and-effect-size/">
          Power and Effect Size
        </a>
      </h3>

      <p>
        Learn how statistical power relates to effect size,
        sample size,
        and the ability to detect real effects.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Power</span>
        <span class="pill">Effect Size</span>
        <span class="pill">Detection</span>
      </div>

      <a
        class="btn btn-outline"
        href="/inference/hypothesis-testing/power-and-effect-size/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 8 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/inference/hypothesis-testing/one-sided-vs-two-sided/">
          One-Sided vs Two-Sided Tests
        </a>
      </h3>

      <p>
        Learn when directional hypotheses are appropriate
        and how tail choices affect conclusions.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">One-Sided</span>
        <span class="pill">Two-Sided</span>
        <span class="pill">Tails</span>
      </div>

      <a
        class="btn btn-outline"
        href="/inference/hypothesis-testing/one-sided-vs-two-sided/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 9 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/inference/hypothesis-testing/ci-and-test-connection/">
          Connection Between CIs and Tests
        </a>
      </h3>

      <p>
        Discover why confidence intervals and hypothesis tests
        are different views of the same inferential framework.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">CI</span>
        <span class="pill">Testing</span>
        <span class="pill">Connection</span>
      </div>

      <a
        class="btn btn-outline"
        href="/inference/hypothesis-testing/ci-and-test-connection/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 10 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/inference/hypothesis-testing/practical-significance/">
          Statistical vs Practical Significance
        </a>
      </h3>

      <p>
        Learn why statistical significance does not automatically imply
        practical importance.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Significance</span>
        <span class="pill">Effect Size</span>
        <span class="pill">Interpretation</span>
      </div>

      <a
        class="btn btn-outline"
        href="/inference/hypothesis-testing/practical-significance/"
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

      <h2>How this block fits into inference</h2>

      <p>
        Confidence intervals quantify uncertainty.
        Hypothesis testing uses that same uncertainty framework
        to evaluate claims and make decisions based on evidence.
      </p>

      <div class="table-wrap">

        <table>
          <caption>Concepts of this block and where they are used later</caption>

          <thead>

            <tr>
              <th scope="col">Concept</th>
              <th scope="col">Why it matters later</th>
            </tr>

          </thead>

          <tbody>

            <tr>
              <td>Null Hypothesis</td>
              <td>Provides the reference model for testing</td>
            </tr>

            <tr>
              <td>Test Statistic</td>
              <td>Measures evidence in standardized units</td>
            </tr>

            <tr>
              <td>p-Value</td>
              <td>Quantifies compatibility with the null model</td>
            </tr>

            <tr>
              <td>Error Types</td>
              <td>Explain risks associated with decisions</td>
            </tr>

            <tr>
              <td>Power</td>
              <td>Determines ability to detect meaningful effects</td>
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

        <li>Understand hypothesis testing as evidence evaluation under uncertainty</li>

        <li>Formulate null and alternative hypotheses correctly</li>

        <li>Interpret test statistics and p-values appropriately</li>

        <li>Understand significance levels and decision rules</li>

        <li>Distinguish Type I and Type II errors</li>

        <li>Explain statistical power and effect size</li>

        <li>Connect confidence intervals and hypothesis tests</li>

        <li>Distinguish statistical significance from practical significance</li>

        <li>Prepare for Classical Tests</li>

      </ul>

    </div>

    <div class="callout-side">

      <div class="mini">

        <div class="mini-title">Next block</div>

        <div class="mini-body">
          Continue to <strong>Classical Tests</strong>
        </div>

      </div>

      <div class="mini">

        <div class="mini-title">Core idea</div>

        <div class="mini-body">
          Hypothesis testing measures how compatible observed data are with a null model.
        </div>

      </div>

      <div class="mini">

        <div class="mini-title">Big transition</div>

        <div class="mini-body">
          The testing framework developed here becomes the foundation for t-tests, chi-square tests, and other classical procedures.
        </div>

      </div>

    </div>

  </div>

</section>



<!-- SELF-CHECK -->
<section class="section" id="self-check" aria-labelledby="esa-ht-check-heading">
  <div class="content-narrow esa-self-check" id="esa-ht-check" data-self-check>
    <h2 id="esa-ht-check-heading">Check Your Understanding: Hypothesis Testing</h2>
    <p>Six questions about the lessons of this block. After each answer you get an explanation and a link to the lesson. Answers are not saved or transmitted.</p>
    <fieldset data-answer="b" data-lesson="/inference/hypothesis-testing/p-value-meaning/" data-title="What a p-value means">
      <legend>1. A study reports p = 0.03. What does this number mean?</legend>
      <label><input type="radio" name="esa-ht-check-1" value="a" data-why="The p-value is calculated under the assumption that the null hypothesis is true, so it cannot be the probability of that hypothesis."> <span>There is a 3% probability that the null hypothesis is true.</span></label>
      <label><input type="radio" name="esa-ht-check-1" value="b" data-why="The p-value describes how unusual the data are under the null model."> <span>If the null hypothesis and the other assumptions are true, a result at least this extreme occurs in about 3% of samples.</span></label>
      <label><input type="radio" name="esa-ht-check-1" value="c" data-why="A small p-value is evidence against the null model, but it does not give the probability of any hypothesis."> <span>There is a 97% probability that the effect is real.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/inference/hypothesis-testing/what-is-a-hypothesis-test/" data-title="What Is a Hypothesis Test?">
      <legend>2. A test with α = 0.05 gives p = 0.20. Which conclusion is correct?</legend>
      <label><input type="radio" name="esa-ht-check-2" value="a" data-why="A test can fail to find evidence against a false null hypothesis, especially in a small sample."> <span>The null hypothesis is true.</span></label>
      <label><input type="radio" name="esa-ht-check-2" value="b" data-why="The p-value is not the probability of a hypothesis."> <span>The null hypothesis is true with probability 0.20.</span></label>
      <label><input type="radio" name="esa-ht-check-2" value="c" data-why="Not rejecting is a statement about the evidence, not a proof of no effect."> <span>The data do not give enough evidence against the null hypothesis, which may still be false.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/inference/hypothesis-testing/significance-level-alpha/" data-title="Significance Level (α)">
      <legend>3. The null hypothesis is true in 1,000 independent studies, and each uses a valid test with α = 0.05. About how many studies reject it?</legend>
      <label><input type="radio" name="esa-ht-check-3" value="a" data-why="The expected number of false rejections is 1,000 × 0.05 = 50."> <span>50</span></label>
      <label><input type="radio" name="esa-ht-check-3" value="b" data-why="This would be the result for α = 0.005."> <span>5</span></label>
      <label><input type="radio" name="esa-ht-check-3" value="c" data-why="A true null hypothesis is still rejected with probability α."> <span>0, because the null hypothesis is true</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="b" data-lesson="/inference/hypothesis-testing/type1-type2-errors/" data-title="Type I and Type II Errors">
      <legend>4. A test has power 0.80 against a certain effect. What is the probability of a Type II error if this effect is real?</legend>
      <label><input type="radio" name="esa-ht-check-4" value="a" data-why="This is a common value of α, the probability of a Type I error."> <span>0.05</span></label>
      <label><input type="radio" name="esa-ht-check-4" value="b" data-why="A Type II error is a missed effect, so its probability is 1 − 0.80 = 0.20."> <span>0.20</span></label>
      <label><input type="radio" name="esa-ht-check-4" value="c" data-why="This is the probability of detecting the effect, not of missing it."> <span>0.80</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/inference/hypothesis-testing/one-sided-vs-two-sided/" data-title="One-Sided vs Two-Sided Tests">
      <legend>5. A z-test gives z = 1.80. The two-sided p-value is 0.072. What is the p-value of a one-sided test for an increase that was planned before the data were seen?</legend>
      <label><input type="radio" name="esa-ht-check-5" value="a" data-why="The observed effect is in the planned direction, so only one tail counts: 0.072 / 2 = 0.036."> <span>0.036</span></label>
      <label><input type="radio" name="esa-ht-check-5" value="b" data-why="This value counts both tails."> <span>0.072</span></label>
      <label><input type="radio" name="esa-ht-check-5" value="c" data-why="A one-sided p-value in the planned direction is half of the two-sided one, not twice as large."> <span>0.144</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/inference/hypothesis-testing/practical-significance/" data-title="Practical Significance">
      <legend>6. A diet study with 10,000 people finds a mean weight loss of 0.5 kg, with 95% confidence interval 0.2 to 0.8 kg. Experts consider less than 2 kg unimportant. What follows?</legend>
      <label><input type="radio" name="esa-ht-check-6" value="a" data-why="The interval excludes 0, so the two-sided test at the 5% level rejects the hypothesis of no effect."> <span>The effect is not statistically significant.</span></label>
      <label><input type="radio" name="esa-ht-check-6" value="b" data-why="A large sample makes the estimate precise. It does not make the effect large."> <span>The effect is important because the sample is large.</span></label>
      <label><input type="radio" name="esa-ht-check-6" value="c" data-why="The interval excludes 0, and all its values are below 2 kg."> <span>The effect is statistically significant but too small to matter in practice.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <p class="esa-check-score" role="status" aria-live="polite"></p>
    <button type="button" class="btn btn-outline esa-check-reset">Start again</button>
    <noscript><p class="esa-noscript" role="note">The feedback needs JavaScript. Correct answers: 1: second option; 2: third option; 3: first option; 4: second option; 5: first option; 6: third option.</p></noscript>
  </div>
</section>
<script src="/js/self-check.js" defer></script>

<!-- NAVIGATION -->

<section class="section section-slim">

  <div class="lesson-nav">

    <a class="btn btn-outline" href="/inference/confidence-intervals/">
      ← Previous Block: Confidence Intervals
    </a>

    <a class="btn" href="/inference/classical-tests/">
      Next Block: Classical Tests →
    </a>

  </div>

</section>

<!-- CONTINUE READING SCRIPT -->

<script>
(function () {

  try {

    const KEY =
      "esa_continue_inference_hypothesis_testing_lesson_v0";

    const raw = localStorage.getItem(KEY);

    if (!raw) return;

    const data = JSON.parse(raw);

    // Only allow the ten reviewed lesson destinations and their exact titles.
    const titles = {
      "/inference/hypothesis-testing/what-is-a-hypothesis-test/": "What Is a Hypothesis Test?",
      "/inference/hypothesis-testing/null-and-alternative/": "Null and Alternative Hypotheses",
      "/inference/hypothesis-testing/test-statistic-standardization/": "Test Statistics and Standardization",
      "/inference/hypothesis-testing/p-value-meaning/": "The p-Value: Meaning and Misinterpretation",
      "/inference/hypothesis-testing/significance-level-alpha/": "Significance Level (α) and Decision Rules",
      "/inference/hypothesis-testing/type1-type2-errors/": "Type I and Type II Errors",
      "/inference/hypothesis-testing/power-and-effect-size/": "Power and Effect Size",
      "/inference/hypothesis-testing/one-sided-vs-two-sided/": "One-Sided vs Two-Sided Tests",
      "/inference/hypothesis-testing/ci-and-test-connection/": "Connection Between CIs and Tests",
      "/inference/hypothesis-testing/practical-significance/": "Statistical vs Practical Significance"
};
    const legacy = {
      "/inference/hypothesis-testing/test-statistic-standardization/": [
            "Test Statistic and Standardization"
      ],
      "/inference/hypothesis-testing/p-value-meaning/": [
            "p-Value Meaning"
      ],
      "/inference/hypothesis-testing/significance-level-alpha/": [
            "Significance Level (α)"
      ],
      "/inference/hypothesis-testing/ci-and-test-connection/": [
            "Confidence Intervals and Tests"
      ],
      "/inference/hypothesis-testing/practical-significance/": [
            "Practical Significance"
      ]
};
    if (!data || typeof data !== "object" || Array.isArray(data) ||
        typeof data.url !== "string" || typeof data.label !== "string" ||
        !Object.prototype.hasOwnProperty.call(titles,data.url) ||
        (data.label !== titles[data.url] &&
         !(legacy[data.url] || []).includes(data.label)) ||
        (Object.prototype.hasOwnProperty.call(data, "ts") &&
         (!Number.isSafeInteger(data.ts) || data.ts <= 0 ||
          data.ts > Date.now() + 5 * 60 * 1000))) return;

    const wrap =
      document.getElementById(
        "continue-reading-inference-testing"
      );

    const label =
      document.getElementById(
        "continue-reading-inference-testing-label"
      );

    const btn =
      document.getElementById(
        "continue-reading-inference-testing-btn"
      );

    if (!wrap || !label || !btn) return;

    const strong = document.createElement("strong");
    strong.textContent = data.label;
    label.replaceChildren("You last visited: ", strong);

    btn.href = data.url;

    wrap.style.display = "block";

  } catch (e) {}

})();
</script>