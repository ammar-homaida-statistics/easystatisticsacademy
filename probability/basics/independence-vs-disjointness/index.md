---
layout: default
title: Independence vs Disjointness
description: Learn the critical difference between independent events and mutually exclusive events, one of the most commonly misunderstood concepts in probability.
permalink: /probability/basics/independence-vs-disjointness/
sidebar: false
learning_resource: true
translation_pair: basics-independence-vs-disjointness
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_probability_basics_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/probability/basics/independence-vs-disjointness/",
    label: "Independence vs Disjointness",
    ts: Date.now()
    }));
  } catch (_) {
    // Continue Reading progress is optional when browser storage is unavailable.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Probability</span>
      <span class="badge">Block 1</span>
      <span class="badge">Basics</span>
      <span class="badge">Core Concepts</span>
    </div>

    <h1>Independence vs Disjointness</h1>
{% include lab-noscript.html %}

    <p><a href="/ar/probability/basics/independence-vs-disjointness/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">
      One of the most common mistakes in probability is confusing independent events with mutually exclusive events.
    </p>

    <p class="lead">
      Although both concepts describe relationships between events, they mean fundamentally different things and lead to very different probability calculations.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/probability/basics/equally-likely-and-counting-intuition/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/probability/basics/conditional-language-traps/">
         Next: Conditional Language Traps →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>Why This Topic Matters</h2>

    <p>
      Students often use the words independent and mutually exclusive as if they mean the same thing.
    </p>

    <p>
      In probability,
      they describe completely different situations.
    </p>

    <p>
      Understanding the distinction is essential because many later topics rely on it,
      including conditional probability,
      Bayes' theorem,
      and statistical inference.
    </p>

    <div class="concept-box">

      <strong>Key idea:</strong>

      <p>
        Two events are independent when learning that one occurred does not change the probability of the other. Mutually exclusive events cannot occur together.
      </p>

    </div>

    <h2>What Does Independent Mean?</h2>

    <p>
      Two events are independent if the occurrence of one event does not change the probability of the other.
    </p>

    <p>
      Knowing that one event occurred provides no information about the other event.
    </p>

    <div class="example-box">

      <p>
        Event A: First coin toss is Heads
      </p>

      <p>
        Event B: Second coin toss is Heads
      </p>

    </div>

    <p>
      The result of the first toss does not influence the result of the second toss.
    </p>

    <p>
      Therefore,
      the events are independent.
    </p>

    <h2>The Independence Rule</h2>

    <p>
      For independent events:
    </p>

    
    \[
    P(A\cap B)=P(A)P(B)
    \]


    <p>
      The probability that both events occur equals the product of their individual probabilities.
    </p>

    <h2>Independence Example</h2>

    <p>
      Suppose two fair coin tosses are performed.
    </p>

    <div class="example-box">

      <p>
        P(Heads on first toss) = 0.5
      </p>

      <p>
        P(Heads on second toss) = 0.5
      </p>

    </div>

    <p>
      Since the events are independent:
    </p>

    
    \[
    P(A\cap B)=0.5\times0.5=0.25
    \]


    <p>
      The probability of obtaining heads on both tosses is 0.25.
    </p>

    <h2>What Does Mutually Exclusive Mean?</h2>

    <p>
      Two events are mutually exclusive when they cannot occur at the same time.
    </p>

    <p>
      If one event occurs,
      the other event cannot occur.
    </p>

    <div class="example-box">

      <p>
        Event A: Roll a 2
      </p>

      <p>
        Event B: Roll a 5
      </p>

    </div>

    <p>
      A single die roll cannot be both 2 and 5 simultaneously.
    </p>

    <p>
      Therefore,
      the events are mutually exclusive.
    </p>

    <h2>The Disjointness Rule</h2>

    <p>
      For mutually exclusive events:
    </p>

    
    \[
    A\cap B=\varnothing\quad\Longrightarrow\quad P(A\cap B)=0
    \]


    <p>
      There is no overlap between the events.
    </p>

    <p>
      Their intersection is empty.
    </p>

    <h2>Visualizing Mutually Exclusive Events</h2>

    <p>
      In a Venn diagram,
      mutually exclusive events appear as separate circles with no overlap.
    </p>

    <p>
      No outcome belongs to both events simultaneously.
    </p>

    <div class="example-box">

      <p>
        A ∩ B = ∅
      </p>

    </div>

    <h2>Visualizing Independent Events</h2>

    <p>
      Independent events can overlap.
    </p>

    <p>
      If both have a positive probability, they must be able to occur together, because P(A)P(B) is then greater than 0.
    </p>

    <p>
      Independence compares probabilities. It does not say whether one event causes the other.
    </p>

    <div class="concept-box">

      <strong>Important:</strong>

      <p>
        Independence is about probabilities. Disjointness is about outcomes.
      </p>

    </div>

    <h2>The Critical Difference</h2>

    <div class="table-wrap">

      <table>
<caption>Independent and mutually exclusive events compared</caption>

        <thead>

          <tr>
            <th scope="col">Independent Events</th>
            <th scope="col">Mutually Exclusive Events</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Can occur together</td>
            <td>Cannot occur together</td>
          </tr>

          <tr>
            <td>May overlap</td>
            <td>No overlap</td>
          </tr>

          <tr>
            <td>One does not change the probability of the other</td>
            <td>Occurrence of one prevents the other</td>
          </tr>

          <tr>
            <td>P(A ∩ B) = P(A)P(B)</td>
            <td>P(A ∩ B) = 0</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>Can Events Be Both?</h2>

    <p>
      This is where many students become surprised.
    </p>

    <p>
      Except for special cases,
      events cannot be both independent and mutually exclusive.
    </p>

    <h2>Why Not?</h2>

    <p>
      Suppose A and B are mutually exclusive.
    </p>

    <p>
      Then:
    </p>

    
    \[
    P(A\cap B)=0
    \]


    <p>
      But if they are also independent:
    </p>

    
    \[
    P(A\cap B)=P(A)P(B)
    \]


    <p>
      Combining these statements gives:
    </p>

    
    \[
    P(A)P(B)=0
    \]


    <p>
      Therefore, at least one event must have probability zero. A probability-zero event is independent
      of every event, but independence does not imply that its intersection with another event is empty.
      Disjointness still requires an empty intersection.
    </p>

    <p>
      Otherwise,
      both conditions cannot be true simultaneously.
    </p>


    <!-- EVENT RELATIONSHIP EXPLORER: independent, disjoint, both or neither -->
    <div class="concept-box esa-basics-event-lab" id="esa-basics-event-lab"
         role="group" aria-labelledby="esa-basics-lab-heading">
      <h2 id="esa-basics-lab-heading">Explore Independence versus Disjointness</h2>
      <p>Move the sliders to define two events A and B in an illustrative model with
         100 equally likely elementary outcomes. Each 0.01 represents one outcome,
         so a region of probability zero is empty in this model.
         The intersection is constrained to the mathematically feasible range;
         the four non-overlapping regions always sum to 1.
         Independence is a probability relationship, while disjointness is a set relationship.</p>
      <div class="esa-basics-lab-fields">
        <div>
          <label for="esa-basics-p-a"><strong>Probability of A:
            <output for="esa-basics-p-a" id="esa-basics-p-a-value">0.50</output></strong></label>
          <input type="range" min="0" max="1" step="0.05" value="0.5" id="esa-basics-p-a">
        </div>
        <div>
          <label for="esa-basics-p-b"><strong>Probability of B:
            <output for="esa-basics-p-b" id="esa-basics-p-b-value">0.50</output></strong></label>
          <input type="range" min="0" max="1" step="0.05" value="0.5" id="esa-basics-p-b">
        </div>
        <div>
          <label for="esa-basics-p-ab"><strong>Probability of A and B:
            <output for="esa-basics-p-ab" id="esa-basics-p-ab-value">0.25</output></strong></label>
          <input type="range" min="0" max="0.5" step="0.01" value="0.25"
                 id="esa-basics-p-ab" aria-describedby="esa-basics-lab-range">
        </div>
      </div>
      <p class="muted-mini" id="esa-basics-lab-range">
        Feasible overlap: <output id="esa-basics-overlap-min">0.00</output>
        through <output id="esa-basics-overlap-max">0.50</output>.
        The bounds are max(0, P(A) + P(B) − 1) and min(P(A), P(B)).
      </p>
      <h3>Partition of the sample space</h3>
      <div class="esa-basics-regions" id="esa-basics-region-bars"
           role="img" aria-label="Four mutually exclusive regions: both 0.25, A only 0.25, B only 0.25, neither 0.25">
        <span id="esa-basics-bar-both" class="esa-basics-bar esa-basics-bar-both" style="width:25%"></span>
        <span id="esa-basics-bar-only-a" class="esa-basics-bar esa-basics-bar-a" style="width:25%"></span>
        <span id="esa-basics-bar-only-b" class="esa-basics-bar esa-basics-bar-b" style="width:25%"></span>
        <span id="esa-basics-bar-neither" class="esa-basics-bar esa-basics-bar-neither" style="width:25%"></span>
      </div>
      <dl class="esa-basics-lab-legend">
        <div><dt><span class="esa-basics-swatch esa-basics-bar-both"></span>Both A and B</dt>
          <dd><output id="esa-basics-both">0.25</output></dd></div>
        <div><dt><span class="esa-basics-swatch esa-basics-bar-a"></span>A only</dt>
          <dd><output id="esa-basics-only-a">0.25</output></dd></div>
        <div><dt><span class="esa-basics-swatch esa-basics-bar-b"></span>B only</dt>
          <dd><output id="esa-basics-only-b">0.25</output></dd></div>
        <div><dt><span class="esa-basics-swatch esa-basics-bar-neither"></span>Neither A nor B</dt>
          <dd><output id="esa-basics-neither">0.25</output></dd></div>
      </dl>
      <div class="esa-basics-lab-results" role="status" aria-live="polite" aria-atomic="true">
        <p><strong>Check independence:</strong> P(A)P(B) =
          <output id="esa-basics-product">0.2500</output>;
          actual P(A ∩ B) = <output id="esa-basics-joint">0.2500</output>.
          <strong id="esa-basics-independent">Independent: Yes</strong>.</p>
        <p><strong>Check disjointness:</strong> P(A ∩ B) = 0 is required.
          <strong id="esa-basics-disjoint">Disjoint: No</strong>.</p>
        <p><strong id="esa-basics-verdict">These events are independent but not mutually exclusive.</strong></p>
      </div>
      <div class="esa-basics-lab-presets">
        <button type="button" class="btn btn-outline" id="esa-basics-preset-independent">Independent example</button>
        <button type="button" class="btn btn-outline" id="esa-basics-preset-disjoint">Disjoint example</button>
        <button type="button" class="btn btn-outline" id="esa-basics-preset-both">Both (zero-probability event)</button>
        <button type="button" class="btn btn-outline" id="esa-basics-preset-neither">Neither example</button>
      </div>
      <p class="muted-mini">
        At least one zero-probability event is necessary for two events to be both
        independent and disjoint. In this discrete model of 100 equally likely outcomes,
        zero probability means an empty region. In general probability spaces, an event
        may have probability zero without being empty; outside this finite model,
        zero overlap probability alone does not establish set disjointness.
      </p>
    </div>
    <style>
      #esa-basics-event-lab {box-sizing:border-box;width:100%;max-width:100%;min-width:0;overflow-wrap:anywhere}
      #esa-basics-event-lab .esa-basics-lab-fields {
        display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));
        gap:14px;margin:18px 0
      }
      #esa-basics-event-lab .esa-basics-lab-fields>div {min-width:0}
      #esa-basics-event-lab label {display:block;margin-bottom:9px}
      #esa-basics-event-lab input[type="range"] {
        display:block;box-sizing:border-box;width:100%;max-width:100%;min-width:0;
        margin:0;padding:0
      }
      #esa-basics-event-lab h3 {font-size:1.05em;margin:15px 0 10px}
      #esa-basics-event-lab .esa-basics-regions {
        display:flex;box-sizing:border-box;width:100%;max-width:100%;height:35px;
        border-radius:5px;overflow:hidden;margin:8px 0 12px
      }
      #esa-basics-event-lab .esa-basics-bar {box-sizing:border-box;display:block;height:100%;min-width:0}
      #esa-basics-event-lab .esa-basics-bar-both {background-color:#0d9488}
      #esa-basics-event-lab .esa-basics-bar-a {background-color:#64748b}
      #esa-basics-event-lab .esa-basics-bar-b {background-color:#a3a3a3}
      #esa-basics-event-lab .esa-basics-bar-neither {background-color:#d4d4d8}
      #esa-basics-event-lab .esa-basics-lab-legend {
        display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,190px),1fr));gap:10px;margin:0
      }
      #esa-basics-event-lab .esa-basics-lab-legend>div {
        display:flex;justify-content:space-between;align-items:center;gap:10px;min-width:0
      }
      #esa-basics-event-lab .esa-basics-lab-legend dt,
      #esa-basics-event-lab .esa-basics-lab-legend dd {margin:0}
      #esa-basics-event-lab .esa-basics-swatch {
        display:inline-block;width:12px;height:12px;margin-right:7px;border-radius:2px;vertical-align:middle
      }
      #esa-basics-event-lab .esa-basics-lab-results {margin:15px 0}
      #esa-basics-event-lab .esa-basics-lab-results p {margin:10px 0}
      #esa-basics-event-lab .esa-basics-lab-presets {
        display:flex;flex-wrap:wrap;gap:8px;margin:15px 0
      }
    </style>
    <script src="/js/event-relationship-lab.js" defer></script>

    <h2>A Coin Toss Example</h2>

    <p>
      Consider a single coin toss.
    </p>

    <div class="example-box">

      <p>
        A = Heads
      </p>

      <p>
        B = Tails
      </p>

    </div>

    <p>
      These events are mutually exclusive.
    </p>

    <p>
      If heads occurs,
      tails cannot occur.
    </p>

    <p>
      Therefore:
    </p>

    
    \[
    P(A\cap B)=P(\text{Heads}\cap\text{Tails})=0
    \]


    <p>
      However:
    </p>

    
    \[
    P(A)P(B)=0.5\times0.5=0.25
    \]


    <p>
      The values are not equal.
    </p>

    <p>
      Therefore,
      the events are not independent.
    </p>

    <h2>A Genuine Independence Example</h2>

    <p>
      Suppose two fair coins are tossed.
    </p>

    <div class="example-box">

      <p>
        A = First toss is Heads
      </p>

      <p>
        B = Second toss is Heads
      </p>

    </div>

    <p>
      These events can occur together.
    </p>

    <p>
      The outcome HH belongs to both events.
    </p>

    <p>
      Because one toss does not affect the other,
      the events are independent.
    </p>

    <h2>Independence Within One Roll</h2>

    <p>
      Independent events do not need separate experiments. Roll one fair die:
    </p>

    <div class="example-box">

      <p>
        A = Even number = {2, 4, 6}, so P(A) = 1/2
      </p>

      <p>
        B = At most 4 = {1, 2, 3, 4}, so P(B) = 2/3
      </p>

      <p>
        A ∩ B = {2, 4}, so P(A ∩ B) = 1/3
      </p>
    </div>

    <p>
      Since 1/2 × 2/3 = 1/3, the events are independent, although the same roll decides both.
      Knowing that the number is at most 4 leaves the probability of an even number at 1/2.
    </p>

    <p>
      Now change B to “at most 3”. Then P(A ∩ B) = 1/6, but P(A)P(B) = 1/2 × 1/2 = 1/4. These events are dependent.
      Only the calculation shows the difference.
    </p>

    <h2>Another Way to Think About It</h2>

    <p>
      Ask two questions:
    </p>

    <ul class="bullets">

      <li>Can the events occur together?</li>

      <li>Does knowing that one event occurred change the probability of the other?</li>

    </ul>

    <p>
      The first question concerns disjointness.
    </p>

    <p>
      The second concerns independence.
    </p>

    <h2>A Practical Test for Independence</h2>

    <p>
      If knowing Event A occurred changes the probability of Event B,
      then the events are not independent.
    </p>

    <p>
      If the probability remains unchanged,
      the events are independent. This comparison needs P(A) &gt; 0.
    </p>

    <p>
      Later lessons will formalize this idea using conditional probability.
    </p>

    <h2>Why Students Confuse These Concepts</h2>

    <p>
      Both concepts involve relationships between events,
      but they focus on different aspects of those relationships.
    </p>

    <ul class="bullets">

      <li>Disjointness concerns overlap.</li>

      <li>Independence concerns probabilities.</li>

    </ul>

    <p>
      Keeping these ideas separate prevents many probability errors.
    </p>

    <h2>Looking Ahead</h2>

    <p>
      Independence is closely connected to conditional probability.
    </p>

    <p>
      In fact,
      independence can be defined using conditional probabilities.
    </p>

    <p>
      Before introducing formal conditional probability,
      we first need to understand how probability language can sometimes be misleading.
    </p>

    <p>
      The next lesson examines common conditional language traps and how to interpret probability statements carefully.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Learning that one of two independent events occurred does not change the probability of the other</li>

        <li>Mutually exclusive events cannot occur together</li>

        <li>Independence is checked by calculation, not by whether the events seem related</li>

        <li>Disjointness means that no outcome belongs to both events</li>

        <li>Independent events satisfy P(A ∩ B) = P(A)P(B)</li>

        <li>Mutually exclusive events satisfy P(A ∩ B) = 0</li>

        <li>Except for probability-zero cases, events cannot be both independent and mutually exclusive</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/probability/basics/equally-likely-and-counting-intuition/">
         ← Previous: Equally Likely and Counting Intuition
      </a>

      <a class="btn"
         href="/probability/basics/conditional-language-traps/">
         Next: Conditional Language Traps →
      </a>

    </div>

  </div>

</section>