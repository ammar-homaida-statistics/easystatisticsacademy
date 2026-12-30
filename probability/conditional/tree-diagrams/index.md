---
layout: default
title: Tree Diagrams
seo_title: "Probability Tree Diagrams"
description: Learn how tree diagrams organize sequential probability problems and simplify conditional probability calculations.
permalink: /probability/conditional/tree-diagrams/
sidebar: false
learning_resource: true
translation_pair: tree-diagrams
math: true
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_probability_conditional_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/probability/conditional/tree-diagrams/",
    label: "Tree Diagrams & Structured Reasoning",
    ts: Date.now()
    }));
  } catch (_) {
    // Persisting progress is optional; unavailable storage must not interrupt lessons.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Probability</span>
      <span class="badge">Block 2</span>
      <span class="badge">Conditional Probability</span>
      <span class="badge">Visualization</span>
    </div>

    <h1>Tree Diagrams</h1>
{% include lab-noscript.html %}
<p><a href="/ar/probability/conditional/tree-diagrams/" lang="ar" dir="rtl">اقرأ الدرس بالعربية</a></p>

    <p class="lead">
      Conditional probability problems often involve multiple stages and possible pathways.
    </p>

    <p class="lead">
      Tree diagrams provide a visual framework for organizing these pathways and applying the multiplication rule systematically.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/probability/conditional/bayes-theorem/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/probability/conditional/base-rate-neglect-and-fallacies/">
         Next: Base-Rate Neglect and Fallacies →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>Why Tree Diagrams Matter</h2>

    <p>
      Many probability problems involve a sequence of events.
    </p>

    <div class="example-box">

      <p>
        Toss a coin twice.
      </p>

      <p>
        Draw two cards from a deck.
      </p>

      <p>
        Take a medical test after screening.
      </p>

    </div>

    <p>
      As the number of stages increases,
      it becomes difficult to keep track of all possible outcomes mentally.
    </p>

    <p>
      Tree diagrams help organize the possibilities.
    </p>

    <div class="concept-box">

      <strong>Key idea:</strong>

      <p>
        A tree diagram displays all possible pathways through a sequential process.
      </p>

    </div>

    <h2>What Is a Tree Diagram?</h2>

    <p>
      A tree diagram is a branching structure used to represent possible outcomes.
    </p>

    <p>
      Each branch corresponds to a possible result at a particular stage.
    </p>

    <p>
      Following a path from the start to an endpoint represents one complete outcome sequence.
    </p>

    <h2>A Simple Coin Toss Example</h2>

    <p>
      Suppose a fair coin is tossed twice.
    </p>

    <p>
      The first toss can produce:
    </p>

    <ul class="bullets">

      <li>Heads</li>

      <li>Tails</li>

    </ul>

    <p>
      From each of these outcomes,
      the second toss can again produce heads or tails.
    </p>

    <div class="example-box">

      <p>
        HH
      </p>

      <p>
        HT
      </p>

      <p>
        TH
      </p>

      <p>
        TT
      </p>

    </div>

    <p>
      These four paths form the complete sample space.
    </p>

    <h2>Reading a Tree Diagram</h2>

    <p>
      Each level of the tree corresponds to a stage of the experiment.
    </p>

    <p>
      Each branch represents a possible outcome at that stage.
    </p>

    <p>
      The endpoints represent complete outcome sequences.
    </p>

    <h2>Assigning Probabilities to Branches</h2>

    <p>
      Every branch receives a probability.
    </p>

    <p>
      For a fair coin:
    </p>

    <div class="example-box">

      <p>
        P(H) = 0.5
      </p>

      <p>
        P(T) = 0.5
      </p>

    </div>

    <p>
      These probabilities are written on the corresponding branches.
    </p>

    <h2>Multiplying Along a Path</h2>

    <p>
      The multiplication rule applies naturally to tree diagrams.
    </p>

    <p>
      To find the probability of a complete path:
    </p>

    <ul class="bullets">

      <li>Multiply the probabilities along that path.</li>

    </ul>

    <p>
      For example:
    </p>

    <div class="example-box">

      <p>
        HH
      </p>
    </div>

    <p>
      has probability:
    </p>

    
    \[
    P(HH)=0.5\times0.5=0.25
    \]


    <h2>Why Multiplication Works</h2>

    <p>
      Each branch represents a conditional probability.
    </p>

    <p>
      The probability of the entire sequence equals the probability of moving through every branch in the path.
    </p>

    <p>
      This is exactly the multiplication rule.
    </p>

    <h2>Adding Across Paths</h2>

    <p>
      Sometimes an event can occur through multiple pathways.
    </p>

    <p>
      In that case:
    </p>

    <ul class="bullets">

      <li>Calculate the probability of each path.</li>

      <li>Add the path probabilities.</li>

    </ul>

    <p>
      This idea comes directly from the Law of Total Probability.
    </p>

    <div class="concept-box">

      <strong>Memory rule:</strong>

      <p>
        Multiply along branches. Add across paths.
      </p>

    </div>

    <h2>Example: At Least One Head</h2>

    <p>
      For two coin tosses:
    </p>

    <div class="example-box">

      <p>
        HH
      </p>

      <p>
        HT
      </p>

      <p>
        TH
      </p>

      <p>
        TT
      </p>

    </div>

    <p>
      The event "at least one head" includes:
    </p>

    <div class="example-box">

      <p>
        HH, HT, TH
      </p>

    </div>

    <p>
      Therefore:
    </p>

    
    \[
    P(\text{at least one head})=P(HH)+P(HT)+P(TH)=3(0.25)=0.75
    \]


    <p>
      The probability is 0.75.
    </p>

    <h2>Tree Diagrams and Conditional Probability</h2>

    <p>
      Tree diagrams become even more useful when probabilities change from stage to stage.
    </p>

    <p>
      This often occurs when events are dependent.
    </p>

    <div class="example-box">

      <p>
        Drawing cards without replacement
      </p>
    </div>

    <p>
      The probability of the second draw depends on the first draw.
    </p>

    <h2>Example: Drawing Two Cards</h2>

    <p>
      Suppose a deck contains:
    </p>

    <ul class="bullets">

      <li>4 aces</li>

      <li>48 non-aces</li>

    </ul>

    <p>
      Let:
    </p>

    <div class="example-box">

      <p>
        A = Ace
      </p>

      <p>
        N = Non-ace
      </p>

    </div>

    <p>
      After drawing an ace,
      the probabilities for the second draw change.
    </p>

    <p>
      Two cards are drawn without replacement. The tree has four paths, and the second factor depends on the first card:
    </p>

    <div class="table-wrap"><table style="display:table;min-width:0;white-space:normal"><caption>The four paths for two cards</caption><thead><tr><th scope="col">Path</th><th scope="col">Product</th><th scope="col">Probability</th></tr></thead><tbody>
<tr><td>Ace, then ace</td><td>4/52 × 3/51</td><td>0.0045</td></tr>
<tr><td>Ace, then non-ace</td><td>4/52 × 48/51</td><td>0.0724</td></tr>
<tr><td>Non-ace, then ace</td><td>48/52 × 4/51</td><td>0.0724</td></tr>
<tr><td>Non-ace, then non-ace</td><td>48/52 × 47/51</td><td>0.8507</td></tr>
</tbody></table></div>

    <p>
      The four probabilities add up to 1. Exactly one ace occurs on two paths: 0.0724 + 0.0724 = 0.1448. At least one ace has probability 1 − 0.8507 = 0.1493.
    </p>

    <h2>Visualizing Bayes' Theorem</h2>

    <p>
      Tree diagrams are frequently used to solve Bayesian problems.
    </p>

    <p>
      A tree can represent:
    </p>

    <ul class="bullets">

      <li>Disease or no disease</li>

      <li>Positive or negative test</li>

    </ul>

    <p>
      Path probabilities are then combined to calculate posterior probabilities.
    </p>

    <p>
      Many Bayes' theorem problems become easier when drawn as trees.
    </p>

    <!-- INTERACTIVE CONDITIONAL PROBABILITY TREE -->
    <div class="concept-box esa-conditional-tree" id="esa-conditional-tree-explorer"
         role="group" aria-labelledby="esa-conditional-tree-heading">
      <h2 id="esa-conditional-tree-heading">Interactive Conditional Probability Tree</h2>
      <p>Explore a hypothetical population of students. A student either studies or does not study,
         and then either passes or does not pass. Multiply down a branch, add disjoint
         passing branches, and use Bayes' theorem to reverse a conditional probability.</p>
      <div class="esa-conditional-tree-fields">
        <div>
          <label for="esa-tree-study"><strong>Probability of studying:
            <output id="esa-tree-study-value" for="esa-tree-study">0.60</output></strong></label>
          <input id="esa-tree-study" type="range" min="0.05" max="0.95" step="0.05" value="0.6">
        </div>
        <div>
          <label for="esa-tree-pass-study"><strong>Probability of passing given studying:
            <output id="esa-tree-pass-study-value" for="esa-tree-pass-study">0.90</output></strong></label>
          <input id="esa-tree-pass-study" type="range" min="0" max="1" step="0.05" value="0.9">
        </div>
        <div>
          <label for="esa-tree-pass-no-study"><strong>Probability of passing given no studying:
            <output id="esa-tree-pass-no-study-value" for="esa-tree-pass-no-study">0.40</output></strong></label>
          <input id="esa-tree-pass-no-study" type="range" min="0" max="1" step="0.05" value="0.4">
        </div>
      </div>
      <p class="muted-mini">All three sliders describe illustrative probabilities, not causal effects.
         Each second-stage split has complementary pass and fail probabilities. The first-stage
         branches have positive probability, so the input conditional probabilities are defined.</p>
      <div class="esa-tree-results" role="status" aria-live="polite" aria-atomic="true">
        <h3>Two-stage probability tree</h3>
        <ul class="esa-tree-root">
          <li>
            <strong>Studies — P(Study) = <output id="esa-tree-p-study">0.6000</output></strong>
            <ul>
              <li>Pass: P(Pass | Study) = <output id="esa-tree-p-pass-study">0.9000</output>
                <span class="esa-tree-path">Joint P(Study and Pass) = <output id="esa-tree-joint-study-pass">0.5400</output></span>
              </li>
              <li>No pass: P(No Pass | Study) = <output id="esa-tree-p-fail-study">0.1000</output>
                <span class="esa-tree-path">Joint P(Study and No Pass) = <output id="esa-tree-joint-study-fail">0.0600</output></span>
              </li>
            </ul>
          </li>
          <li>
            <strong>No study — P(No Study) = <output id="esa-tree-p-no-study">0.4000</output></strong>
            <ul>
              <li>Pass: P(Pass | No Study) = <output id="esa-tree-p-pass-no-study">0.4000</output>
                <span class="esa-tree-path">Joint P(No Study and Pass) = <output id="esa-tree-joint-no-study-pass">0.1600</output></span>
              </li>
              <li>No pass: P(No Pass | No Study) = <output id="esa-tree-p-fail-no-study">0.6000</output>
                <span class="esa-tree-path">Joint P(No Study and No Pass) = <output id="esa-tree-joint-no-study-fail">0.2400</output></span>
              </li>
            </ul>
          </li>
        </ul>
        <h3>Follow the paths</h3>
        <p><strong>Multiply:</strong> P(Study and Pass) = P(Study) × P(Pass | Study) =
          <output id="esa-tree-multiply">0.5400</output>.</p>
        <p><strong>Add:</strong> P(Pass) = P(Study and Pass) + P(No Study and Pass) =
          <output id="esa-tree-total-pass">0.7000</output>.</p>
        <p><strong>Bayes:</strong> P(Study | Pass) = P(Study and Pass) / P(Pass) =
          <output id="esa-tree-bayes">0.7714</output>.</p>
        <p id="esa-tree-undefined-note" hidden>
          A reverse conditional probability given Pass is undefined when P(Pass) = 0:
          an event with zero probability cannot be used as the conditioning event.</p>
      </div>
      <svg id="esa-tree-chart" role="img" viewBox="0 0 620 260" dir="ltr" style="display:block;width:100%;height:auto" aria-label="Four path probabilities"></svg>
      <button id="esa-tree-reset" class="btn btn-outline" type="button">Reset probability tree</button>
      <p class="muted-mini">The four final joint probabilities sum to 1 (apart from displayed rounding).
         The same example is worked out in the <a href="/probability/conditional/law-of-total-probability/">Law of Total Probability</a> lesson.
         See <a href="/probability/conditional/bayes-theorem/">Bayes' Theorem</a> to interpret the reverse conditional.</p>
    </div>
    <style>
      #esa-conditional-tree-explorer {box-sizing:border-box;width:100%;max-width:100%;min-width:0;overflow-wrap:anywhere}
      #esa-conditional-tree-explorer .esa-conditional-tree-fields {
        display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,225px),1fr));gap:14px;
        margin:16px 0
      }
      #esa-conditional-tree-explorer .esa-conditional-tree-fields>div {min-width:0}
      #esa-conditional-tree-explorer label {display:block;margin-bottom:10px}
      #esa-conditional-tree-explorer input[type="range"] {box-sizing:border-box;display:block;width:100%;max-width:100%;min-width:0;margin:0;padding:0}
      #esa-conditional-tree-explorer .esa-tree-root,
      #esa-conditional-tree-explorer .esa-tree-root ul {list-style:none;padding:0;margin:12px 0}
      #esa-conditional-tree-explorer .esa-tree-root>li {margin:14px 0;padding-left:12px;border-left:3px solid #64748b}
      #esa-conditional-tree-explorer .esa-tree-root>li>ul {padding-left:12px;margin:8px 0;border-left:2px solid #0d9488}
      #esa-conditional-tree-explorer .esa-tree-root>li>ul>li {margin:10px 0;padding-left:8px}
      #esa-conditional-tree-explorer .esa-tree-path {display:block;font-size:.94em}
      #esa-conditional-tree-explorer .esa-tree-results h3 {font-size:1.05em;margin:12px 0 6px}
      #esa-conditional-tree-explorer .esa-tree-results p {margin:10px 0}
      #esa-conditional-tree-explorer [hidden] {display:none!important}
    </style>
    <script defer src="/js/conditional-tree-explorer.js"></script>

    <h2>Tree Diagrams and Partitions</h2>

    <p>
      Recall that the Law of Total Probability partitions the sample space into pathways.
    </p>

    <p>
      Tree diagrams provide a visual representation of those pathways.
    </p>

    <p>
      Every branch represents a possible route through the experiment.
    </p>

    <h2>Advantages of Tree Diagrams</h2>

    <ul class="bullets">

      <li>Organize complex probability problems</li>

      <li>Display conditional probabilities clearly</li>

      <li>Reduce calculation mistakes</li>

      <li>Support Bayes' theorem calculations</li>

      <li>Provide visual intuition</li>

    </ul>

    <p>
      They are especially useful when several stages are involved.
    </p>

    <h2>A Common Mistake</h2>

    <p>
      Students sometimes add branch probabilities when they should multiply.
    </p>

    <p>
      Remember:
    </p>

    <div class="example-box">

      <p>
        Branch probabilities represent sequential events.
      </p>
    </div>

    <p>
      Sequential events require multiplication.
    </p>

    <p>
      Addition is used only when combining separate pathways leading to the same event.
    </p>

    <h2>When Should You Draw a Tree?</h2>

    <p>
      Tree diagrams are particularly useful when:
    </p>

    <ul class="bullets">

      <li>Several stages occur in sequence.</li>

      <li>Conditional probabilities are involved.</li>

      <li>Many possible pathways exist.</li>

      <li>Bayesian reasoning is required.</li>

    </ul>

    <p>
      In these situations,
      drawing a tree often simplifies the entire problem.
    </p>

    <h2>The Big Picture</h2>

    <p>
      Tree diagrams combine three major ideas:
    </p>

    <ul class="bullets">

      <li>Conditional probability</li>

      <li>The multiplication rule</li>

      <li>The Law of Total Probability</li>

    </ul>

    <p>
      They provide a visual framework for understanding how these concepts work together.
    </p>

    <h2>Preparing for Probability Fallacies</h2>

    <p>
      Even when calculations are correct,
      human intuition often misinterprets probabilities.
    </p>

    <p>
      People frequently ignore base rates,
      misunderstand conditional probabilities,
      and draw incorrect conclusions from evidence.
    </p>

    <p>
      These mistakes are called probability fallacies.
    </p>

    <h2>Looking Ahead</h2>

    <p>
      The next lesson examines one of the most common reasoning errors in probability:
      base-rate neglect.
    </p>

    <p>
      We will also explore several probability fallacies that affect decision-making in everyday life,
      science,
      medicine,
      and business.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Tree diagrams represent sequential probability processes</li>

        <li>Each branch corresponds to a possible outcome</li>

        <li>Complete paths represent full outcome sequences</li>

        <li>Probabilities are multiplied along branches</li>

        <li>Probabilities are added across relevant paths</li>

        <li>Tree diagrams simplify conditional probability calculations</li>

        <li>Tree diagrams are particularly useful for Bayes' theorem problems</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/probability/conditional/bayes-theorem/">
         ← Previous: Bayes' Theorem
      </a>

      <a class="btn"
         href="/probability/conditional/base-rate-neglect-and-fallacies/">
         Next: Base-Rate Neglect and Fallacies →
      </a>

    </div>

  </div>

</section>