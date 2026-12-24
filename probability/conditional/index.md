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

          <thead>

            <tr>
              <th>Concept</th>
              <th>Why it matters later</th>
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
