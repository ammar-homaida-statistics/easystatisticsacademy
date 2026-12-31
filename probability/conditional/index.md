---
layout: default
title: Block 2 — Conditional Probability & Bayes
description: Learn conditional probability, the multiplication rule, the law of total probability, Bayes' theorem, and how new information updates uncertainty.
permalink: /probability/conditional/
sidebar: false
learning_resource: true
translation_pair: conditional-hub
---

<!-- SAVE BLOCK PROGRESS -->
<script>
(function () {

  const KEY = "esa_continue_probability_last_block_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/probability/conditional/",
    label: "Block 2 — Conditional Probability & Bayes",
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
        <span class="badge">Block 2</span>
        <span class="badge">Conditioning</span>
        <span class="badge">Bayes</span>
      </div>

      <h1>Block 2 — Conditional Probability & Bayes</h1>

      <p><a href="/ar/probability/conditional/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذه الوحدة بالعربية</a></p>

      <p class="lead">
        Probability changes when information changes.
      </p>

      <p class="lead">
        This block introduces conditional probability and the mathematics of updating beliefs.
        These ideas form the foundation of Bayesian reasoning, statistical inference,
        machine learning, medical testing, and decision-making under uncertainty.
      </p>

      <p class="muted-mini">
        6 lessons • Intermediate foundation • Builds on Probability Basics • Prepares for Random Variables
      </p>

      <div class="hero-actions">
        <a class="btn" href="#lessons">Open Lessons</a>
        <a class="btn btn-outline" href="/probability/">Back to Probability</a>
      </div>

      <div class="hero-highlight">

        <div class="hero-highlight-icon">
          🔄
        </div>

        <div>

          <strong>Why this block matters</strong>

          <p>
            Conditional probability is where probability becomes truly useful.
            Most real-world decisions are made after receiving new information.
            This block teaches how probabilities should change when evidence arrives.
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
          <div class="mini-body">Intermediate foundation</div>
        </div>

        <div class="mini">
          <div class="mini-title">Main skill</div>
          <div class="mini-body">
            Update probabilities using information
          </div>
        </div>

        <div class="mini">
          <div class="mini-title">Next block</div>
          <div class="mini-body">
            Random Variables
          </div>
        </div>

      </div>

    </div>

  </div>

</section>

<!-- CONTINUE READING -->

<section
  class="section"
  id="continue-reading-probability-conditional"
  style="display:none;"
>

  <div class="callout">

    <div class="callout-copy">

      <h2>Continue reading</h2>

      <p
        id="continue-reading-probability-conditional-label"
        class="muted-mini"
      ></p>

      <a
        class="btn"
        id="continue-reading-probability-conditional-btn"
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
      These lessons develop the core tools used whenever probability depends on information.
      Follow them in order because each lesson builds directly on the previous one.
    </p>

  </div>

  <div class="grid grid-2">

    <!-- LESSON 1 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/conditional/what-is-conditional-probability/">
          What Is Conditional Probability?
        </a>
      </h3>

      <p>
        Learn how conditioning restricts the sample space and why new information
        changes probabilities.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Conditional</span>
        <span class="pill">Sample Space</span>
        <span class="pill">Evidence</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/conditional/what-is-conditional-probability/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 2 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/conditional/multiplication-rule/">
          The Multiplication Rule
        </a>
      </h3>

      <p>
        Derive joint probabilities using conditional probability and understand
        the structure of event intersections.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Joint Events</span>
        <span class="pill">Intersection</span>
        <span class="pill">Rule</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/conditional/multiplication-rule/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 3 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/conditional/law-of-total-probability/">
          Law of Total Probability
        </a>
      </h3>

      <p>
        Learn how to partition complex problems into mutually exclusive cases
        and combine them into a complete probability calculation.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Partitions</span>
        <span class="pill">Cases</span>
        <span class="pill">Structure</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/conditional/law-of-total-probability/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 4 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/conditional/bayes-theorem/">
          Bayes' Theorem
        </a>
      </h3>

      <p>
        Learn how to reverse conditioning and update beliefs using priors,
        likelihoods, and posterior probabilities.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Bayes</span>
        <span class="pill">Posterior</span>
        <span class="pill">Updating</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/conditional/bayes-theorem/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 5 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/conditional/tree-diagrams/">
          Tree Diagrams & Structured Reasoning
        </a>
      </h3>

      <p>
        Use tree diagrams to organize conditional probabilities,
        sequential events, and multi-step probability problems.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Trees</span>
        <span class="pill">Visualization</span>
        <span class="pill">Reasoning</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/conditional/tree-diagrams/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 6 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/conditional/base-rate-neglect-and-fallacies/">
          Base-Rate Neglect & Common Fallacies
        </a>
      </h3>

      <p>
        Understand why intuition often fails and learn to avoid common mistakes
        involving medical tests, rare events, and probability updating.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Base Rates</span>
        <span class="pill">Fallacies</span>
        <span class="pill">Critical Thinking</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/conditional/base-rate-neglect-and-fallacies/"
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
        Conditional probability is the bridge between basic probability rules
        and more advanced probability models.
        It explains how information affects uncertainty and prepares you for random variables,
        distributions, inference, and machine learning.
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
              <td>Conditional Probability</td>
              <td>Foundation of inference and statistical reasoning</td>
            </tr>

            <tr>
              <td>Multiplication Rule</td>
              <td>Used in joint distributions and likelihood calculations</td>
            </tr>

            <tr>
              <td>Total Probability</td>
              <td>Supports Bayesian updating and partition models</td>
            </tr>

            <tr>
              <td>Bayes' Theorem</td>
              <td>Core tool in modern statistics and machine learning</td>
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

        <li>Compute conditional probabilities correctly</li>

        <li>Apply the multiplication rule confidently</li>

        <li>Use the law of total probability effectively</li>

        <li>Interpret and apply Bayes' theorem properly</li>

        <li>Use tree diagrams to organize probability problems</li>

        <li>Recognize and avoid base-rate neglect</li>

        <li>Prepare for Random Variables and Probability Distributions</li>

      </ul>

    </div>

    <div class="callout-side">

      <div class="mini">

        <div class="mini-title">Next block</div>

        <div class="mini-body">
          Continue to <strong>Random Variables</strong>
        </div>

      </div>

      <div class="mini">

        <div class="mini-title">Core idea</div>

        <div class="mini-body">
          Information changes probability.
        </div>

      </div>

      <div class="mini">

        <div class="mini-title">Common mistake</div>

        <div class="mini-body">
          Ignoring the base rate when interpreting evidence.
        </div>

      </div>

    </div>

  </div>

</section>

<section class="section" id="self-check" aria-labelledby="esa-cond-check-heading">
  <div class="content-narrow esa-self-check" id="esa-cond-check" data-self-check>
    <h2 id="esa-cond-check-heading">Check Your Understanding: Conditional Probability</h2>
    <p>Six questions about the lessons of this block. After each answer you get an explanation and a link to the lesson. Answers are not saved or transmitted.</p>
    <fieldset data-answer="b" data-lesson="/probability/conditional/what-is-conditional-probability/" data-title="What Is Conditional Probability?">
      <legend>1. A card is drawn from a standard deck of 52. You learn that it is one of the 12 face cards. What is the probability that it is a king?</legend>
      <label><input type="radio" name="esa-cond-check-1" value="a" data-why="This is the probability before you learn anything about the card."> <span>4/52</span></label>
      <label><input type="radio" name="esa-cond-check-1" value="b" data-why="Only the 12 face cards are still possible, and 4 of them are kings."> <span>4/12</span></label>
      <label><input type="radio" name="esa-cond-check-1" value="c" data-why="This is the probability of the information itself, a face card."> <span>12/52</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/probability/conditional/multiplication-rule/" data-title="Multiplication Rule">
      <legend>2. A bag holds 3 red and 2 blue balls. Two balls are drawn without replacement. What is the probability that both are red?</legend>
      <label><input type="radio" name="esa-cond-check-2" value="a" data-why="This is 3/5 × 3/5. It would be right only if the first ball were put back."> <span>0.36</span></label>
      <label><input type="radio" name="esa-cond-check-2" value="b" data-why="This is the probability for the first ball alone."> <span>0.60</span></label>
      <label><input type="radio" name="esa-cond-check-2" value="c" data-why="After a red ball, 2 of the remaining 4 are red: 3/5 × 2/4 = 0.30."> <span>0.30</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/probability/conditional/law-of-total-probability/" data-title="Law of Total Probability">
      <legend>3. Machine A makes 60% of all items, and 2% of its items are defective. Machine B makes 40%, and 5% of its items are defective. What share of all items is defective?</legend>
      <label><input type="radio" name="esa-cond-check-3" value="a" data-why="Each rate is weighted by the share of its machine: 0.60 × 0.02 + 0.40 × 0.05 = 0.032."> <span>3.2%</span></label>
      <label><input type="radio" name="esa-cond-check-3" value="b" data-why="This is the simple average of the two rates. It ignores that A makes more items."> <span>3.5%</span></label>
      <label><input type="radio" name="esa-cond-check-3" value="c" data-why="Conditional probabilities from different groups cannot be added without weights."> <span>7%</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="b" data-lesson="/probability/conditional/bayes-theorem/" data-title="Bayes&#x27; Theorem">
      <legend>4. The same factory: an item is found to be defective. What is the probability that machine B made it?</legend>
      <label><input type="radio" name="esa-cond-check-4" value="a" data-why="This is the share of machine B before you know that the item is defective."> <span>40%</span></label>
      <label><input type="radio" name="esa-cond-check-4" value="b" data-why="Of the 3.2% defective items, 2% come from machine B: 0.020/0.032 = 0.625."> <span>62.5%</span></label>
      <label><input type="radio" name="esa-cond-check-4" value="c" data-why="This is the probability of a defect given machine B. The question asks for the reverse."> <span>5%</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/probability/conditional/tree-diagrams/" data-title="Tree Diagrams">
      <legend>5. In a tree diagram, two different paths lead to the same event. Their probabilities are 0.12 and 0.08. What is the probability of the event?</legend>
      <label><input type="radio" name="esa-cond-check-5" value="a" data-why="You multiply along one path. Different paths are alternatives, so they are added."> <span>0.0096</span></label>
      <label><input type="radio" name="esa-cond-check-5" value="b" data-why="The paths are not averaged. Each adds its full probability."> <span>0.10</span></label>
      <label><input type="radio" name="esa-cond-check-5" value="c" data-why="The two paths cannot happen together, so their probabilities are added."> <span>0.20</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/probability/conditional/base-rate-neglect-and-fallacies/" data-title="Base-Rate Neglect and Fallacies">
      <legend>6. A disease affects 1% of the people tested. The test is positive for 90% of the sick and for 9% of the healthy. How likely is the disease after a positive result?</legend>
      <label><input type="radio" name="esa-cond-check-6" value="a" data-why="Of 10,000 people, 90 sick and 891 healthy people test positive: 90/981 = 9.2%."> <span>About 9%</span></label>
      <label><input type="radio" name="esa-cond-check-6" value="b" data-why="This is the probability of a positive result given the disease, not the reverse."> <span>About 90%</span></label>
      <label><input type="radio" name="esa-cond-check-6" value="c" data-why="This is the share of healthy people with a negative result."> <span>About 91%</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <p class="esa-check-score" role="status" aria-live="polite"></p>
    <button type="button" class="btn btn-outline esa-check-reset">Start again</button>
    <noscript><p class="esa-noscript" role="note">The feedback needs JavaScript. Correct answers: 1: second option; 2: third option; 3: first option; 4: second option; 5: third option; 6: first option.</p></noscript>
  </div>
</section>
<script src="/js/self-check.js" defer></script>

<!-- NAVIGATION -->

<section class="section section-slim">

  <div class="lesson-nav">

    <a class="btn btn-outline" href="/probability/basics/">
      ← Previous Block: Probability Basics
    </a>

    <a class="btn" href="/probability/random-variables/">
      Next Block: Random Variables →
    </a>

  </div>

</section>

<!-- CONTINUE READING SCRIPT -->
<script>
(function () {
  try {
    const KEY = "esa_continue_probability_conditional_lesson_v0";
    const raw = localStorage.getItem(KEY);
    if (!raw) return;
    const data = JSON.parse(raw);
    // Match only exact, published lesson hrefs belonging to this block.
    // Prefix matches are insufficient: queries, fragments, traversal and other blocks are rejected.
    const published = new Set(
      Array.from(document.querySelectorAll("#lessons .lesson-card h3 a[href]"),
        link => link.getAttribute("href"))
        .filter(url => typeof url === "string" &&
          /^\/probability\/conditional\/[a-z0-9-]+\/$/.test(url))
    );
    if (!data || typeof data.url !== "string" ||
        typeof data.label !== "string" || !published.has(data.url)) return;
    // Exact historical labels remain accepted only for their original lesson URL.
    const legacyTitles = {
      "/probability/conditional/multiplication-rule/": "Multiplication Rule",
      "/probability/conditional/tree-diagrams/": "Tree Diagrams",
      "/probability/conditional/base-rate-neglect-and-fallacies/": "Base-Rate Neglect and Fallacies"
    };
    const publishedLesson = Array.from(
      document.querySelectorAll("#lessons .lesson-card h3 a[href]"))
      .find(link => link.getAttribute("href") === data.url);
    if (!publishedLesson) return;
    const currentTitle = publishedLesson.textContent.trim();
    if (data.label !== currentTitle &&
        data.label !== legacyTitles[data.url]) return;
    if (Object.prototype.hasOwnProperty.call(data, "ts") &&
        (!Number.isSafeInteger(data.ts) || data.ts <= 0 ||
         data.ts > Date.now() + 5 * 60 * 1000)) return;

    const wrap = document.getElementById("continue-reading-probability-conditional");
    const label = document.getElementById("continue-reading-probability-conditional-label");
    const btn = document.getElementById("continue-reading-probability-conditional-btn");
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
