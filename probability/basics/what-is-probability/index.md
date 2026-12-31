---
layout: default
title: What Is Probability?
description: Learn what probability means, why it is important, and how it helps quantify uncertainty in the real world.
permalink: /probability/basics/what-is-probability/
sidebar: false
learning_resource: true
translation_pair: basics-what-is-probability
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_probability_basics_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/probability/basics/what-is-probability/",
    label: "What Is Probability?",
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
      <span class="badge">Lesson 1</span>
    </div>

    <h1>What Is Probability?</h1>

    <p><a href="/ar/probability/basics/what-is-probability/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">
      Probability is the language of uncertainty.
    </p>

    <p class="lead">
      It provides a systematic way to describe how likely events are to occur and helps us make decisions when outcomes are uncertain.
    </p>

    <div class="hero-actions">

      <a class="btn btn-outline"
         href="/probability/">
         ← Probability Home
      </a>

      <a class="btn"
         href="/probability/basics/outcomes-sample-spaces-events/">
         Next: Outcomes, Sample Spaces, and Events →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section class="section">

  <div class="content-narrow">

    <h2>Uncertainty Is Everywhere</h2>

    <p>
      Many situations involve uncertainty.
    </p>

    <p>
      We rarely know exactly what will happen in the future.
    </p>

    <p>
      Weather forecasts,
      stock prices,
      medical outcomes,
      sporting events,
      and everyday decisions all involve uncertainty.
    </p>

    <div class="example-box">

      <p>
        Will it rain tomorrow?
      </p>

      <p>
        Will a patient recover from treatment?
      </p>

      <p>
        Will a company achieve its sales target?
      </p>

    </div>

    <p>
      Probability helps us reason about these uncertain situations.
    </p>

    <h2>What Probability Measures</h2>

    <p>
      Probability measures the likelihood that an event will occur.
    </p>

    <p>
      Higher probabilities indicate more likely events,
      while lower probabilities indicate less likely events.
    </p>

    <div class="concept-box">

      <strong>Key idea:</strong>

      <p>
        Probability quantifies uncertainty.
      </p>

    </div>

    <h2>The Probability Scale</h2>

    <p>
      Probabilities are measured on a scale from 0 to 1.
    </p>

    <div class="table-wrap">

      <table>
<caption>Meaning of values on the probability scale</caption>

        <thead>

          <tr>
            <th scope="col">Probability</th>
            <th scope="col">Meaning</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>0</td>
            <td>Probability of an impossible event</td>
          </tr>

          <tr>
            <td>0.25</td>
            <td>Unlikely event</td>
          </tr>

          <tr>
            <td>0.50</td>
            <td>Equally likely to occur or not occur</td>
          </tr>

          <tr>
            <td>0.75</td>
            <td>Likely event</td>
          </tr>

          <tr>
            <td>1</td>
            <td>Probability of a certain event</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      Every probability lies between 0 and 1 inclusive.
    </p>

    <p>
      The reverse statements need care. An exact waiting time, measured without rounding, can take infinitely many values.
      In the usual models each single value has probability 0, although one of the values will occur.
      So probability 0 does not always mean impossible, and probability 1 does not always mean certain.
    </p>

    <h2>Probability as a Percentage</h2>

    <p>
      Probabilities are often expressed as percentages.
    </p>

    <div class="table-wrap">

      <table>
<caption>Probabilities written as percentages</caption>

        <thead>

          <tr>
            <th scope="col">Probability</th>
            <th scope="col">Percentage</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>0.10</td>
            <td>10%</td>
          </tr>

          <tr>
            <td>0.50</td>
            <td>50%</td>
          </tr>

          <tr>
            <td>0.90</td>
            <td>90%</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      A probability of 0.80 means there is an 80% chance that the event occurs.
    </p>

    <h2>Examples of Probability</h2>

    <div class="example-box">

      <p>
        Probability of rain tomorrow = 0.60
      </p>
    </div>

    <p>
      This means rain is considered more likely than not.
    </p>

    <div class="example-box">

      <p>
        Probability of drawing an ace from a standard deck = 0.077
      </p>
    </div>

    <p>
      This event is possible but relatively unlikely.
    </p>

    <h2>Probability Is Not Certainty</h2>

    <p>
      A common misconception is that a high probability guarantees an outcome.
    </p>

    <p>
      It does not.
    </p>

    <div class="example-box">

      <p>
        A weather forecast may report a 90% chance of rain.
      </p>
    </div>

    <p>
      Rain is very likely,
      but it is still possible that no rain occurs.
    </p>

    <p>
      Probability describes likelihood,
      not certainty.
    </p>

    <h2>Why Probability Matters</h2>

    <p>
      Probability provides a foundation for rational decision-making.
    </p>

    <p>
      It helps individuals and organizations evaluate risk,
      compare alternatives,
      and make informed choices.
    </p>

    <p>
      Modern fields such as:
    </p>

    <ul class="bullets">

      <li>Statistics</li>

      <li>Finance</li>

      <li>Medicine</li>

      <li>Engineering</li>

      <li>Artificial Intelligence</li>

      <li>Data Science</li>

    </ul>

    <p>
      all depend heavily on probability.
    </p>

    <h2>Probability and Statistics</h2>

    <p>
      Probability and statistics are closely related,
      but they are not identical.
    </p>

    <p>
      Probability starts with a model and predicts what outcomes are likely.
    </p>

    <p>
      Statistics starts with observed data and attempts to learn about the underlying process.
    </p>

    <p>
      Together,
      they form the foundation of modern quantitative reasoning.
    </p>

    <h2>Three Everyday Interpretations</h2>

    <p>
      People often interpret probability in different ways.
    </p>

    <ul class="bullets">

      <li>As a share of equally likely outcomes, such as 1 of the 6 faces of a fair die</li>

      <li>As a long-run frequency, such as the share of heads in many tosses</li>

      <li>As a degree of belief, such as a judgment about an election that happens only once</li>

    </ul>

    <p>
      All three follow the same mathematical rules. The lesson on
      <a href="/probability/basics/equally-likely-and-counting-intuition/">equally likely outcomes</a> uses the first one, and the
      <a href="/probability/lln-clt/law-of-large-numbers/">Law of Large Numbers</a> explains the second.
    </p>

    <h2>Probability Helps Manage Risk</h2>

    <p>
      Many important decisions involve risk.
    </p>

    <p>
      Probability provides a framework for evaluating uncertain outcomes before decisions are made.
    </p>

    <div class="example-box">

      <p>
        Insurance companies estimate accident probabilities.
      </p>

      <p>
        Investors evaluate market risks.
      </p>

      <p>
        Doctors assess treatment outcomes.
      </p>

    </div>

    <p>
      Probability plays a central role in each case.
    </p>

    <h2>What Probability Does Not Do</h2>

    <p>
      Probability does not predict individual outcomes with certainty.
    </p>

    <p>
      Instead,
      it describes patterns of uncertainty.
    </p>

    <div class="example-box">

      <p>
        A fair coin has a probability of 0.5 of landing heads.
      </p>
    </div>

    <p>
      This does not tell us what will happen on the next flip.
    </p>

    <p>
      It tells us what to expect over many repetitions.
    </p>

    <h2>From Uncertainty to Structure</h2>

    <p>
      Although uncertainty may seem random,
      probability allows us to study it systematically.
    </p>

    <p>
      By defining possible outcomes and assigning probabilities,
      we can analyze uncertain situations mathematically.
    </p>

    <p>
      This idea forms the basis of all probability theory.
    </p>

    <h2>Looking Ahead</h2>

    <p>
      To calculate probabilities,
      we first need a precise way to describe possible outcomes.
    </p>

    <p>
      The next lesson introduces three fundamental concepts:
      outcomes,
      sample spaces,
      and events.
    </p>

    <p>
      These concepts form the building blocks of probability.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Probability quantifies uncertainty</li>

        <li>Probabilities range from 0 to 1</li>

        <li>Probability measures how likely an event is to occur</li>

        <li>Probability does not guarantee outcomes</li>

        <li>Probability supports decision-making under uncertainty</li>

        <li>Many scientific and practical fields rely on probability</li>

        <li>Outcomes, sample spaces, and events are the next building blocks of probability</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/probability/">
         Probability Home
      </a>

      <a class="btn"
         href="/probability/basics/outcomes-sample-spaces-events/">
         Next: Outcomes, Sample Spaces, and Events →
      </a>

    </div>

  </div>

</section>