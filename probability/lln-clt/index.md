---
layout: default
title: Block 6 — Law of Large Numbers & CLT
description: Understand convergence, why averages stabilize, why normal distributions emerge, and the theoretical foundations that make statistical inference possible.
permalink: /probability/lln-clt/
sidebar: false
learning_resource: true
translation_pair: lln-clt-hub
---

<!-- SAVE BLOCK PROGRESS -->
<script>
(function () {

  const KEY = "esa_continue_probability_last_block_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/probability/lln-clt/",
    label: "Block 6 — Law of Large Numbers & CLT",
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
        <span class="badge">Block 6</span>
        <span class="badge">LLN</span>
        <span class="badge">CLT</span>
      </div>

      <h1>Block 6 — Law of Large Numbers & CLT</h1>

    <p><a href="/ar/probability/lln-clt/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذه الوحدة بالعربية</a></p>

      <p class="lead">
        Why do averages stabilize?
      </p>

      <p class="lead">
        Why does the normal distribution appear almost everywhere?
        This block introduces the most important convergence ideas in probability
        and explains why statistical inference works in practice.
      </p>

      <p class="muted-mini">
        6 lessons • Core probability theory • Builds on Common Distributions • Prepares for Sampling Distributions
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
          🎯
        </div>

        <div>

          <strong>Why this block matters</strong>

          <p>
            The Law of Large Numbers and the Central Limit Theorem are among the
            theoretical foundations of modern statistics. Many confidence
            intervals and hypothesis tests rely on them, especially in large samples.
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
          <div class="mini-body">Advanced foundations</div>
        </div>

        <div class="mini">
          <div class="mini-title">Main skill</div>
          <div class="mini-body">
            Understand convergence and approximation
          </div>
        </div>

        <div class="mini">
          <div class="mini-title">Next block</div>
          <div class="mini-body">
            Sampling Distributions
          </div>
        </div>

      </div>

    </div>

  </div>

</section>

<!-- CONTINUE READING -->

<section
  class="section"
  id="continue-reading-probability-lln"
  style="display:none;"
>

  <div class="callout">

    <div class="callout-copy">

      <h2>Continue reading</h2>

      <p
        id="continue-reading-probability-lln-label"
        class="muted-mini"
      ></p>

      <a
        class="btn"
        id="continue-reading-probability-lln-btn"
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
      These lessons explain why probability theory successfully predicts
      the behavior of large samples and repeated experiments.
    </p>

  </div>

  <div class="grid grid-2">

    <!-- LESSON 1 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/lln-clt/convergence-intuition/">
          Convergence Intuition
        </a>
      </h3>

      <p>
        Develop an intuitive understanding of convergence
        before studying formal probability results.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Convergence</span>
        <span class="pill">Intuition</span>
        <span class="pill">Foundation</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/lln-clt/convergence-intuition/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 2 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/lln-clt/law-of-large-numbers/">
          Law of Large Numbers (LLN)
        </a>
      </h3>

      <p>
        Learn why sample averages move closer to the population mean
        as sample size increases.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">LLN</span>
        <span class="pill">Averages</span>
        <span class="pill">Convergence</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/lln-clt/law-of-large-numbers/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 3 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/lln-clt/weak-vs-strong-lln/">
          Weak vs Strong LLN
        </a>
      </h3>

      <p>
        Compare convergence in probability and almost sure convergence,
        and understand their practical meaning.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Weak LLN</span>
        <span class="pill">Strong LLN</span>
        <span class="pill">Theory</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/lln-clt/weak-vs-strong-lln/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 4 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/lln-clt/central-limit-theorem/">
          Central Limit Theorem (CLT)
        </a>
      </h3>

      <p>
        Learn why standardized sums and averages become approximately
        normal under broad conditions.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">CLT</span>
        <span class="pill">Normal</span>
        <span class="pill">Approximation</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/lln-clt/central-limit-theorem/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 5 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/lln-clt/normal-approximation/">
          Normal Approximation
        </a>
      </h3>

      <p>
        Apply the CLT to approximate probabilities for binomial
        and other distributions.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Approximation</span>
        <span class="pill">Normal</span>
        <span class="pill">Applications</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/lln-clt/normal-approximation/"
      >
        Open lesson
      </a>

    </div>

    <!-- LESSON 6 -->

    <div class="card lesson-card lesson-block-card">

      <h3>
        <a href="/probability/lln-clt/inference-bridge/">
          Why Inference Works
        </a>
      </h3>

      <p>
        Connect LLN and CLT to confidence intervals,
        estimation, and hypothesis testing.
      </p>

      <div class="lesson-card-tags">
        <span class="pill">Inference</span>
        <span class="pill">Bridge</span>
        <span class="pill">Applications</span>
      </div>

      <a
        class="btn btn-outline"
        href="/probability/lln-clt/inference-bridge/"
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
        Earlier blocks introduced probability models and distributions.
        This block explains what happens when observations accumulate
        and why statistical procedures become reliable with larger samples.
      </p>

      <div class="table-wrap">

        <table>
<caption>Concepts of this block and their main ideas</caption>

          <thead>

            <tr>
              <th scope="col">Concept</th>
              <th scope="col">Main idea</th>
            </tr>

          </thead>

          <tbody>

            <tr>
              <td>Convergence</td>
              <td>Random quantities stabilize</td>
            </tr>

            <tr>
              <td>Law of Large Numbers</td>
              <td>Averages approach expectations</td>
            </tr>

            <tr>
              <td>Weak vs Strong LLN</td>
              <td>Different types of convergence</td>
            </tr>

            <tr>
              <td>Central Limit Theorem</td>
              <td>Normality emerges from aggregation</td>
            </tr>

            <tr>
              <td>Normal Approximation</td>
              <td>Practical probability calculations</td>
            </tr>

            <tr>
              <td>Inference Bridge</td>
              <td>Foundation of statistical methods</td>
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

        <li>Understand convergence intuitively and formally</li>

        <li>Explain why sample averages stabilize</li>

        <li>Understand the Law of Large Numbers</li>

        <li>Interpret the Central Limit Theorem correctly</li>

        <li>Apply normal approximations appropriately</li>

        <li>Understand the theoretical basis of statistical inference</li>

        <li>Prepare for Sampling Distributions</li>

      </ul>

    </div>

    <div class="callout-side">

      <div class="mini">

        <div class="mini-title">Next block</div>

        <div class="mini-body">
          Continue to <strong>Sampling Distributions</strong>
        </div>

      </div>

      <div class="mini">

        <div class="mini-title">Core idea</div>

        <div class="mini-body">
          Large samples reveal stable probabilistic behavior.
        </div>

      </div>

      <div class="mini">

        <div class="mini-title">Big transition</div>

        <div class="mini-body">
          This block explains why statistical inference is mathematically justified.
        </div>

      </div>

    </div>

  </div>

</section>

<section class="section" id="self-check" aria-labelledby="esa-lln-check-heading">
  <div class="content-narrow esa-self-check" id="esa-lln-check" data-self-check>
    <h2 id="esa-lln-check-heading">Check Your Understanding: Law of Large Numbers and CLT</h2>
    <p>Six questions about the lessons of this block. After each answer you get an explanation and a link to the lesson. Answers are not saved or transmitted.</p>
    <fieldset data-answer="c" data-lesson="/probability/lln-clt/convergence-intuition/" data-title="Convergence Intuition">
      <legend>1. You toss a fair coin 10,000 times. What should you expect?</legend>
      <label><input type="radio" name="esa-lln-check-1" value="a" data-why="This single value has a probability of only about 0.8%."> <span>Exactly 5,000 heads.</span></label>
      <label><input type="radio" name="esa-lln-check-1" value="b" data-why="The difference between the two counts typically grows with √n. Here a difference of about 80 is usual."> <span>The numbers of heads and tails differ by at most one or two.</span></label>
      <label><input type="radio" name="esa-lln-check-1" value="c" data-why="The standard error of the proportion is 0.005. The proportion settles, but the counts need not become equal."> <span>A proportion of heads close to 0.5, although the two counts may differ by dozens.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/probability/lln-clt/law-of-large-numbers/" data-title="Law of Large Numbers">
      <legend>2. The first 10 tosses of a fair coin gave 8 heads. You toss it 990 more times. What happens to the proportion of heads?</legend>
      <label><input type="radio" name="esa-lln-check-2" value="a" data-why="The expected total is 8 + 495 = 503 heads in 1,000 tosses, a proportion of 0.503."> <span>It moves toward 0.5, because the first ten tosses carry less and less weight.</span></label>
      <label><input type="radio" name="esa-lln-check-2" value="b" data-why="The coin does not compensate. In the next 990 tosses heads and tails are equally likely."> <span>It moves toward 0.5, because tails now appear more often.</span></label>
      <label><input type="radio" name="esa-lln-check-2" value="c" data-why="This would need a coin with a probability of 0.8 for heads."> <span>It stays near 0.8.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="b" data-lesson="/probability/lln-clt/weak-vs-strong-lln/" data-title="Weak vs Strong LLN">
      <legend>3. What does the strong law say about the running mean?</legend>
      <label><input type="radio" name="esa-lln-check-3" value="a" data-why="This is the weak law. It looks at one n at a time."> <span>At each large n, the mean is probably close to μ, and nothing more.</span></label>
      <label><input type="radio" name="esa-lln-check-3" value="b" data-why="It is a statement about the whole path. For any distance, the mean eventually stays within it."> <span>With probability 1, the whole sequence of means converges to μ.</span></label>
      <label><input type="radio" name="esa-lln-check-3" value="c" data-why="Convergence means closer and closer. The mean need never be equal to μ."> <span>From some n on, the mean is exactly equal to μ.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="c" data-lesson="/probability/lln-clt/central-limit-theorem/" data-title="Central Limit Theorem">
      <legend>4. Waiting times have an exponential distribution. You take samples of 100 waiting times. What is approximately normal?</legend>
      <label><input type="radio" name="esa-lln-check-4" value="a" data-why="A histogram of the observations keeps the skewed shape of the population, however large the sample."> <span>The 100 waiting times in one sample.</span></label>
      <label><input type="radio" name="esa-lln-check-4" value="b" data-why="The population does not change when you take a sample."> <span>The population, because the sample is large.</span></label>
      <label><input type="radio" name="esa-lln-check-4" value="c" data-why="The theorem is about standardized sums and means. It needs independent observations and a finite variance."> <span>The distribution of the sample mean over many samples.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="a" data-lesson="/probability/lln-clt/normal-approximation/" data-title="Normal Approximation">
      <legend>5. X is the number of heads in 100 tosses of a fair coin. You approximate P(X ≥ 60) by a normal distribution with a continuity correction. Where does the area begin?</legend>
      <label><input type="radio" name="esa-lln-check-5" value="a" data-why="The bar for 60 runs from 59.5 to 60.5 and must be included. This gives 0.0287; the exact value is 0.0284."> <span>At 59.5.</span></label>
      <label><input type="radio" name="esa-lln-check-5" value="b" data-why="This leaves out half of the bar for 60 and gives 0.0228, which is too small."> <span>At 60.</span></label>
      <label><input type="radio" name="esa-lln-check-5" value="c" data-why="This leaves out 60 altogether. It approximates P(X &gt; 60)."> <span>At 60.5.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <fieldset data-answer="b" data-lesson="/probability/lln-clt/inference-bridge/" data-title="Inference Bridge">
      <legend>6. 100,000 visitors of one website choose to answer a survey. What does the large number guarantee?</legend>
      <label><input type="radio" name="esa-lln-check-6" value="a" data-why="Only a suitable way of sampling can justify this. A larger number does not remove selection bias."> <span>Their average is close to the average of the whole country.</span></label>
      <label><input type="radio" name="esa-lln-check-6" value="b" data-why="The mean settles at the mean of the group that is really sampled. That group can differ from the population of interest."> <span>At most that their average is close to the mean of the people who choose to answer.</span></label>
      <label><input type="radio" name="esa-lln-check-6" value="c" data-why="The shape of the answers does not depend on their number."> <span>Their answers follow a normal distribution.</span></label>
      <p class="esa-check-feedback" role="status" aria-live="polite"></p>
    </fieldset>
    <p class="esa-check-score" role="status" aria-live="polite"></p>
    <button type="button" class="btn btn-outline esa-check-reset">Start again</button>
    <noscript><p class="esa-noscript" role="note">The feedback needs JavaScript. Correct answers: 1: third option; 2: first option; 3: second option; 4: third option; 5: first option; 6: second option.</p></noscript>
  </div>
</section>
<script src="/js/self-check.js" defer></script>

<!-- NAVIGATION -->

<section class="section section-slim">

  <div class="lesson-nav">

    <a class="btn btn-outline" href="/probability/distributions/">
      ← Previous Block: Common Distributions
    </a>

    <a class="btn" href="/probability/sampling-distributions/">
      Next Block: Sampling Distributions →
    </a>

  </div>

</section>

<!-- CONTINUE READING SCRIPT -->
<script>
(function () {
  try {
    const KEY = "esa_continue_probability_lln_clt_lesson_v0";
    const raw = localStorage.getItem(KEY);
    if (!raw) return;
    const data = JSON.parse(raw);
    // Match only exact, published lesson hrefs belonging to this block.
    // Prefix matches are insufficient: queries, fragments, traversal and other blocks are rejected.
    const published = new Set(
      Array.from(document.querySelectorAll("#lessons .lesson-card h3 a[href]"),
        link => link.getAttribute("href"))
        .filter(url => typeof url === "string" &&
          /^\/probability\/lln-clt\/[a-z0-9-]+\/$/.test(url))
    );
    if (!data || typeof data.url !== "string" ||
        typeof data.label !== "string" || !published.has(data.url)) return;
    // Match the published link title exactly or its specific legacy value.
    // Do not trust arbitrary saved HTML/labels or URLs from localStorage.
    const legacyTitles = {
      "/probability/lln-clt/law-of-large-numbers/": "Law of Large Numbers",
      "/probability/lln-clt/central-limit-theorem/": "Central Limit Theorem",
      "/probability/lln-clt/inference-bridge/": "Inference Bridge"
    };
    const lesson = Array.from(
      document.querySelectorAll("#lessons .lesson-card h3 a[href]"))
      .find(link => link.getAttribute("href") === data.url);
    if (!lesson) return;
    const currentTitle = lesson.textContent.trim();
    if (data.label !== currentTitle &&
        data.label !== legacyTitles[data.url]) return;
    if (Object.prototype.hasOwnProperty.call(data, "ts") &&
        (!Number.isSafeInteger(data.ts) || data.ts <= 0 ||
         data.ts > Date.now() + 5 * 60 * 1000)) return;

    const wrap = document.getElementById("continue-reading-probability-lln");
    const label = document.getElementById("continue-reading-probability-lln-label");
    const btn = document.getElementById("continue-reading-probability-lln-btn");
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
