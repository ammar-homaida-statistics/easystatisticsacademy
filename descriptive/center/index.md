---
layout: default
title: Block 4 — Measures of Center
description: Learn how to describe typical values correctly using mean, median, mode, weighted means, and robust measures of center.
permalink: /descriptive/center/
sidebar: false
learning_resource: true
translation_pair: center-hub
---

<!-- SAVE LAST VISITED BLOCK -->
<script>
(function () {

  const KEY = "esa_continue_descriptive_last_block_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/descriptive/center/",
      label: "Block 4 — Measures of Center",
      ts: Date.now()
    }));
  } catch (_) {
    // Private browsing or disabled storage must not interrupt the block.
  }

})();
</script>

<!-- HERO -->
<section class="hero hero-section">

  <div class="hero-card hero-split">

    <!-- LEFT -->
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">Block 4</span>
        <span class="badge">Mean</span>
        <span class="badge">Median</span>
        <span class="badge">Robustness</span>
        <span class="badge">Interpretation</span>
      </div>

      <h1>Block 4 — Measures of Center</h1>
      <p><a href="/ar/descriptive/center/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية من هذه الوحدة: مقاييس المركز</a></p>

      <p class="lead">
        Measures of center attempt to describe a “typical” value in a dataset.
      </p>

      <p class="lead">
        This block teaches how to choose and interpret the correct measure of center:
        mean, median, mode, weighted mean, trimmed mean, and robust alternatives —
        while understanding how skewness and outliers change interpretation.
      </p>

      <div class="hero-actions">

        <a class="btn" href="#lessons">
          Start block
        </a>

        <a class="btn btn-outline" href="/descriptive/">
          Descriptive home
        </a>

      </div>

      <!-- BLOCK HIGHLIGHT -->
      <div class="hero-highlight">

        <div class="hero-highlight-icon">
          📍
        </div>

        <div>

          <strong>Why this block matters</strong>

          <p>
            “Average” is one of the most misunderstood ideas in statistics.
            Different measures of center can tell completely different stories
            about the same data.
          </p>

        </div>

      </div>

    </div>

    <!-- RIGHT -->
    <div class="hero-panel">

      <div class="panel-card">

        <h2 class="panel-title">
          What this block covers
        </h2>

        <ul class="block-summary-list">

          <li>
            Meaning of “center”
          </li>

          <li>
            Mean, median, and mode
          </li>

          <li>
            Skewness and outlier effects
          </li>

          <li>
            Weighted and trimmed means
          </li>

          <li>
            Winsorized means
          </li>

          <li>
            Center for ordinal variables
          </li>

          <li>
            Correct reporting and interpretation
          </li>

        </ul>

        <div class="panel-divider"></div>

        <div class="mini-progress">

          <div class="mini-progress-label">
            Core skill
          </div>

          <div class="mini-progress-text">
            Selecting and interpreting the correct “typical value” for data.
          </div>

          <div class="mini-progress-bar">
            <span style="width:56%;"></span>
          </div>

          <div class="mini-progress-text">
            Block 4 of 7 in Descriptive Statistics
          </div>

        </div>

      </div>

    </div>

  </div>

</section>

<!-- CONTINUE READING -->
<section class="section"
         id="continue-reading-block4"
         style="display:none;">

  <div class="callout">

    <div class="callout-copy">

      <h2>Continue reading</h2>

      <p class="muted-mini"
         id="continue-reading-block4-label"
         style="margin:0 0 .75rem 0;">
      </p>

      <a class="btn"
         id="continue-reading-block4-btn"
         href="#">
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
      Work through these lessons in order.
      Each lesson builds intuition for selecting and interpreting center responsibly.
    </p>

  </div>

  <div class="grid grid-2">

    <!-- LESSON 1 -->
    <div class="card lesson-card lesson-block-card">

      <div class="lesson-block-number">01</div>

      <h3>
        <a href="/descriptive/center/what-is-center/">
          What Is “Center” and Why “Average” Can Mislead
        </a>
      </h3>

      <p>
        Learn what statisticians mean by “typical value”
        and why “average” is often used incorrectly.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Foundations</span>
        <span class="pill">Interpretation</span>
      </div>

      <a class="btn btn-outline"
         href="/descriptive/center/what-is-center/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 2 -->
    <div class="card lesson-card lesson-block-card">

      <div class="lesson-block-number">02</div>

      <h3>
        <a href="/descriptive/center/arithmetic-mean/">
          Arithmetic Mean (When It Works — When It Fails)
        </a>
      </h3>

      <p>
        Understand the arithmetic mean,
        its interpretation, and its sensitivity to outliers.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Mean</span>
        <span class="pill">Outliers</span>
      </div>

      <a class="btn btn-outline"
         href="/descriptive/center/arithmetic-mean/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 3 -->
    <div class="card lesson-card lesson-block-card">

      <div class="lesson-block-number">03</div>

      <h3>
        <a href="/descriptive/center/median/">
          Median (Robust Center for Skewed Data)
        </a>
      </h3>

      <p>
        Learn why the median resists outliers
        and becomes preferable for skewed distributions.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Median</span>
        <span class="pill">Robustness</span>
      </div>

      <a class="btn btn-outline"
         href="/descriptive/center/median/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 4 -->
    <div class="card lesson-card lesson-block-card">

      <div class="lesson-block-number">04</div>

      <h3>
        <a href="/descriptive/center/mode/">
          Mode (Most Frequent Value)
        </a>
      </h3>

      <p>
        Use the mode for categorical and discrete data,
        and understand multimodal distributions.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Mode</span>
        <span class="pill">Categorical data</span>
      </div>

      <a class="btn btn-outline"
         href="/descriptive/center/mode/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 5 -->
    <div class="card lesson-card lesson-block-card">

      <div class="lesson-block-number">05</div>

      <h3>
        <a href="/descriptive/center/mean-vs-median/">
          Mean vs Median (Decision Rules)
        </a>
      </h3>

      <p>
        Learn how skewness and outliers determine
        whether mean or median is more appropriate.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Decision rules</span>
        <span class="pill">Skewness</span>
      </div>

      <a class="btn btn-outline"
         href="/descriptive/center/mean-vs-median/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 6 -->
    <div class="card lesson-card lesson-block-card">

      <div class="lesson-block-number">06</div>

      <h3>
        <a href="/descriptive/center/weighted-mean/">
          Weighted Mean
        </a>
      </h3>

      <p>
        Understand weighted averages:
        survey weights, GPA calculations, and aggregated summaries.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Weights</span>
        <span class="pill">Applications</span>
      </div>

      <a class="btn btn-outline"
         href="/descriptive/center/weighted-mean/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 7 -->
    <div class="card lesson-card lesson-block-card">

      <div class="lesson-block-number">07</div>

      <h3>
        <a href="/descriptive/center/trimmed-mean/">
          Trimmed Mean
        </a>
      </h3>

      <p>
        Remove extreme observations to stabilize the mean
        while preserving most of the data.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Robust statistics</span>
        <span class="pill">Trimmed mean</span>
      </div>

      <a class="btn btn-outline"
         href="/descriptive/center/trimmed-mean/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 8 -->
    <div class="card lesson-card lesson-block-card">

      <div class="lesson-block-number">08</div>

      <h3>
        <a href="/descriptive/center/winsorized-mean/">
          Winsorized Mean
        </a>
      </h3>

      <p>
        Learn how winsorization reduces outlier influence
        without deleting observations entirely.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Winsorization</span>
        <span class="pill">Outlier control</span>
      </div>

      <a class="btn btn-outline"
         href="/descriptive/center/winsorized-mean/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 9 -->
    <div class="card lesson-card lesson-block-card">

      <div class="lesson-block-number">09</div>

      <h3>
        <a href="/descriptive/center/center-for-ordinal-data/">
          Center for Ordinal Data
        </a>
      </h3>

      <p>
        Understand why median and mode are valid for ordinal scales —
        while means can become misleading.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Ordinal data</span>
        <span class="pill">Measurement scales</span>
      </div>

      <a class="btn btn-outline"
         href="/descriptive/center/center-for-ordinal-data/">
         Open lesson
      </a>

    </div>

    <!-- LESSON 10 -->
    <div class="card lesson-card lesson-block-card">

      <div class="lesson-block-number">10</div>

      <h3>
        <a href="/descriptive/center/reporting-center-properly/">
          Reporting Center Properly
        </a>
      </h3>

      <p>
        Learn how to report measures of center with context,
        units, sample size, and correct interpretation.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Reporting</span>
        <span class="pill">Interpretation</span>
      </div>

      <a class="btn btn-outline"
         href="/descriptive/center/reporting-center-properly/">
         Open lesson
      </a>

    </div>

  </div>

</section>

<!-- OUTCOME -->
<section class="section section-slim">

  <div class="callout">

    <div class="callout-copy">

      <h2>Outcome of Block 4</h2>

      <ul class="bullets">

        <li>Select appropriate measures of center based on variable type</li>

        <li>Understand how skewness and outliers affect “average” values</li>

        <li>Use robust alternatives responsibly</li>

        <li>Interpret mean, median, and mode correctly</li>

        <li>Report center clearly with context and limitations</li>

      </ul>

    </div>

    <div class="callout-side">

      <div class="mini">

        <div class="mini-title">
          Next block
        </div>

        <div class="mini-body">

          Continue to

          <a href="/descriptive/spread/">
            <strong>Block 5 — Measures of Spread</strong>
          </a>

        </div>

      </div>

      <div class="mini">

        <div class="mini-title">
          Key principle
        </div>

        <div class="mini-body">
          There is no universally “best” average —
          the correct measure depends on the data structure.
        </div>

      </div>

    </div>

  </div>

</section>

<!-- SELF-CHECK -->
<section class="section" id="self-check" aria-labelledby="esa-center-check-heading">
  <div class="content-narrow esa-self-check" id="esa-center-check" data-self-check>
    <h2 id="esa-center-check-heading">Check Your Understanding: Measures of Center</h2>
    <p>Six questions about the lessons of this block. After each answer you get an explanation and a link to the lesson. Answers are not saved or transmitted.</p>
    <fieldset data-answer="a" data-lesson="/descriptive/center/mean-vs-median/" data-title="Mean vs Median">
      <legend>1. Five values are 3, 4, 4, 5 and 9. By mistake, 9 is typed as 90. What happens?</legend>
      <label><input type="radio" name="esa-center-check-1" value="a" data-why="The mean uses the size of every value. The middle value of the ordered data is still 4."> <span>The mean rises from 5 to 21.2, and the median stays at 4.</span></label>
      <label><input type="radio" name="esa-center-check-1" value="b" data-why="The median depends on the order, and the order of the values has not changed."> <span>Both the mean and the median rise strongly.</span></label>
      <label><input type="radio" name="esa-center-check-1" value="c" data-why="It is the other way round: the mean contains the sum of all values."> <span>The median changes, and the mean stays the same.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/descriptive/center/arithmetic-mean/" data-title="Arithmetic Mean">
      <legend>2. You know the number of households in a town. Which summary of their incomes also gives you the total income?</legend>
      <label><input type="radio" name="esa-center-check-2" value="a" data-why="The median says where the middle is, but not how large the other incomes are."> <span>The median</span></label>
      <label><input type="radio" name="esa-center-check-2" value="b" data-why="The mode gives only the most frequent value."> <span>The mode</span></label>
      <label><input type="radio" name="esa-center-check-2" value="c" data-why="The mean is the total divided by the number, so total = mean × number."> <span>The mean</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="b" data-lesson="/descriptive/center/weighted-mean/" data-title="Weighted Mean">
      <legend>3. A group of 10 students has mean 60, and a group of 30 students has mean 80. What is the mean of all 40 students?</legend>
      <label><input type="radio" name="esa-center-check-3" value="a" data-why="This is the simple average of the two means. It is right only for groups of equal size."> <span>70</span></label>
      <label><input type="radio" name="esa-center-check-3" value="b" data-why="Weight each mean by its group size: (10 × 60 + 30 × 80) / 40 = 75."> <span>75</span></label>
      <label><input type="radio" name="esa-center-check-3" value="c" data-why="The smaller group also counts, so the mean lies below 80."> <span>80</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/descriptive/center/trimmed-mean/" data-title="Trimmed Mean">
      <legend>4. For 0, 1, 3, 4 and 6, the mean is 2.8 and the median is 3. What is the trimmed mean after removing the smallest and the largest value?</legend>
      <label><input type="radio" name="esa-center-check-4" value="a" data-why="(1 + 3 + 4) / 3 = 2.67. A trimmed mean does not have to lie between the mean and the median."> <span>2.67</span></label>
      <label><input type="radio" name="esa-center-check-4" value="b" data-why="This is the mean of all five values, without trimming."> <span>2.8</span></label>
      <label><input type="radio" name="esa-center-check-4" value="c" data-why="This is the median. It would be the result if two values were removed at each end."> <span>3</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/descriptive/center/center-for-ordinal-data/" data-title="Center for Ordinal Data">
      <legend>5. Answers are coded 1 = poor, 2 = fair, 3 = good, 4 = excellent. Which summary would name the same category if the codes were 1, 2, 5 and 10?</legend>
      <label><input type="radio" name="esa-center-check-5" value="a" data-why="The mean depends on the distances between the codes, and these were chosen freely."> <span>The mean of the codes</span></label>
      <label><input type="radio" name="esa-center-check-5" value="b" data-why="The sum changes with the codes, just like the mean."> <span>The sum of the codes</span></label>
      <label><input type="radio" name="esa-center-check-5" value="c" data-why="The median uses only the order of the categories, and the new codes keep that order."> <span>The median category of an odd number of answers</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="b" data-lesson="/descriptive/center/reporting-center-properly/" data-title="Reporting Center Properly">
      <legend>6. A report gives a mean income of $72,000 and a median of $58,000. What is a careful conclusion?</legend>
      <label><input type="radio" name="esa-center-check-6" value="a" data-why="The gap is a clue. The rule about mean and median has exceptions."> <span>The gap proves that the distribution is right-skewed.</span></label>
      <label><input type="radio" name="esa-center-check-6" value="b" data-why="For incomes a long right tail is common, but only the distribution itself shows the shape."> <span>Right skewness is plausible, and a graph should confirm it.</span></label>
      <label><input type="radio" name="esa-center-check-6" value="c" data-why="The two measures answer different questions, and both can be right."> <span>One of the two numbers must be wrong.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <p class="esa-check-score" role="status" aria-live="polite"></p>
    <button type="button" class="btn btn-outline esa-check-reset">Start again</button>
    <noscript><p class="esa-noscript" role="note">The feedback needs JavaScript. Correct answers: 1: first option; 2: third option; 3: second option; 4: first option; 5: third option; 6: second option.</p></noscript>
  </div>
</section>
<script src="/js/self-check.js" defer></script>

<!-- CONTINUE READING -->
<script>
(function () {
  try {
    const KEY = "esa_continue_descriptive_center_lesson_v0";
    const raw = localStorage.getItem(KEY);
    if (!raw) return;
    const data = JSON.parse(raw);
    // Published writer labels are canonical and exact for their respective routes.
    const canonical = Object.freeze({
          "/descriptive/center/arithmetic-mean/": "Arithmetic Mean",
          "/descriptive/center/center-for-ordinal-data/": "Center for Ordinal Data",
          "/descriptive/center/mean-vs-median/": "Mean vs Median",
          "/descriptive/center/median/": "Median",
          "/descriptive/center/mode/": "Mode",
          "/descriptive/center/reporting-center-properly/": "Reporting Center Properly",
          "/descriptive/center/trimmed-mean/": "Trimmed Mean",
          "/descriptive/center/weighted-mean/": "Weighted Mean",
          "/descriptive/center/what-is-center/": "What Is Center?",
          "/descriptive/center/winsorized-mean/": "Winsorized Mean"
    });
    if (!data || typeof data !== "object" || Array.isArray(data) ||
        typeof data.url !== "string" ||
        !Object.prototype.hasOwnProperty.call(canonical,data.url) ||
        typeof data.label !== "string" || data.label !== canonical[data.url] ||
        (Object.prototype.hasOwnProperty.call(data,"ts") &&
         (!Number.isSafeInteger(data.ts) || data.ts<=0 ||
          data.ts>Date.now()+300000))) return;

    const wrap = document.getElementById("continue-reading-block4");
    const label = document.getElementById("continue-reading-block4-label");
    const btn = document.getElementById("continue-reading-block4-btn");
    if (!wrap || !label || !btn) return;

    const emphasis = document.createElement("strong");
    emphasis.textContent = data.label;
    label.replaceChildren(document.createTextNode("You last visited: "), emphasis);
    btn.href = data.url;
    wrap.style.display = "block";
  } catch (_) {
    // Corrupt JSON or unavailable storage must not disrupt lesson navigation.
  }
})();
</script>
