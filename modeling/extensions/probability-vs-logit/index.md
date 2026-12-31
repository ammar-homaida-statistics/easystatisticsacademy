---
layout: default
title: Probability vs Logit
description: Learn the difference between probabilities and logits, why logistic regression uses logits internally, and how the logit transformation makes binary outcome modeling possible.
permalink: /modeling/extensions/probability-vs-logit/
sidebar: false
learning_resource: true
translation_pair: ext-probability-vs-logit
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_modeling_extensions_lesson_v0";

  try {
  localStorage.setItem(KEY, JSON.stringify({
    url: "/modeling/extensions/probability-vs-logit/",
    label: "Probability vs Logit",
    ts: Date.now()
  }));
  } catch (_) {
    // Browser storage may be denied; retain normal page navigation.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Modeling</span>
      <span class="badge">Block 7</span>
      <span class="badge">Extensions</span>
      <span class="badge">Logistic Regression</span>
    </div>

    <h1>Probability vs Logit</h1>
    <p><a href="/ar/modeling/extensions/probability-vs-logit/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: الاحتمال مقابل اللوجيت</a></p>

    <p class="lead">
      Logistic regression predicts probabilities, but the model itself is built using something called the logit.
    </p>

    <p class="lead">
      Understanding the distinction between probabilities and logits is essential for interpreting logistic regression coefficients.
    </p>

    <p class="lead">
      The logit transformation is what allows regression methods to work with binary outcomes.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/modeling/extensions/logistic-regression/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/modeling/extensions/odds/">
         Next: Odds →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>Start With Probability</h2>

    <p>
      A probability represents the chance that an event occurs.
    </p>

    <p>
      Probabilities always lie between:
    </p>

    <ul class="bullets">

      <li>0 (impossible)</li>

      <li>1 (certain)</li>

    </ul>

    <p>
      For example:
    </p>

    <div class="example-box">

      <p>0.10 = 10% chance</p>
      <p>0.50 = 50% chance</p>
      <p>0.90 = 90% chance</p>
    </div>

    <p>
      Probabilities are intuitive and easy to interpret.
    </p>

    <div class="concept-box">

      <strong>Main idea:</strong>

      <p>
        Probabilities describe chances directly, but their restricted range creates challenges for regression modeling.
      </p>

    </div>

    <h2>The Problem With Modeling Probabilities Directly</h2>

    <p>
      Ordinary regression assumes the outcome can vary freely across the number line.
    </p>

    <p>
      Probabilities cannot do this because they are constrained between 0 and 1.
    </p>

    <p>
      A straight-line model could produce impossible predictions such as:
    </p>

    <div class="example-box">

      <p>-0.20</p>
      <p>1.35</p>
    </div>

    <p>
      Both values are invalid probabilities.
    </p>

    <h2>A Solution: Transformation</h2>

    <p>
      Logistic regression solves this problem by transforming probabilities into another quantity that can range from negative infinity to positive infinity.
    </p>

    <p>
      This transformed quantity is called the <strong>logit</strong>.
    </p>

    <p>
      The model sets the logit of the probability equal to a linear combination of the predictors.
    </p>

    <h2>What Is a Logit?</h2>

    <p>
      A logit is the logarithm of the odds of an event occurring.
    </p>

    <p>
      Conceptually:
    </p>

    <div class="example-box">

      <p>
        Probability → Odds → Logit
      </p>
    </div>

    <p>
      These steps describe the model, not a recipe for the data. We observe outcomes of 0 or 1, not probabilities, and the logit of 0 or 1 is infinite. So the software does not transform the outcomes and fit a line by least squares. It estimates the coefficients by maximum likelihood, as the previous lesson, <a href="/modeling/extensions/logistic-regression/">Logistic Regression</a>, shows.
    </p>

    <h2>Why Use Logits?</h2>

    <p>
      Unlike probabilities, logits are not restricted to the interval from 0 to 1.
    </p>

    <p>
      Logits can take any real value:
    </p>

    <ul class="bullets">

      <li>Very large negative numbers</li>

      <li>Zero</li>

      <li>Very large positive numbers</li>

    </ul>

    <p>
      This makes them compatible with linear modeling techniques.
    </p>

    <div class="concept-box">

      <strong>Key insight:</strong>

      <p>
        Logistic regression is linear in the logit, not linear in the probability.
      </p>

    </div>

    <h2>The Probability Scale</h2>

    <p>
      The probability scale is bounded.
    </p>

    <div class="table-wrap">

      <table>
<caption>Meaning of values on the probability scale</caption>

        <thead>
          <tr>
            <th scope="col">Probability</th>
            <th scope="col">Interpretation</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>0.00</td>
            <td>Impossible</td>
          </tr>

          <tr>
            <td>0.25</td>
            <td>Unlikely</td>
          </tr>

          <tr>
            <td>0.50</td>
            <td>Even chance</td>
          </tr>

          <tr>
            <td>0.75</td>
            <td>Likely</td>
          </tr>

          <tr>
            <td>1.00</td>
            <td>Certain</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      No probability can be smaller than 0 or larger than 1.
    </p>

    <h2>The Logit Scale</h2>

    <p>
      The logit scale removes these restrictions.
    </p>

    <div class="table-wrap">

      <table>
<caption>Probabilities and their approximate logits</caption>

        <thead>
          <tr>
            <th scope="col">Probability</th>
            <th scope="col">Approximate Logit</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>0.01</td>
            <td>-4.60</td>
          </tr>

          <tr>
            <td>0.10</td>
            <td>-2.20</td>
          </tr>

          <tr>
            <td>0.50</td>
            <td>0.00</td>
          </tr>

          <tr>
            <td>0.90</td>
            <td>2.20</td>
          </tr>

          <tr>
            <td>0.99</td>
            <td>4.60</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      Notice that probabilities near 0 and 1 correspond to increasingly extreme logit values. Probabilities of exactly 0 and 1 have no finite logit.
    </p>

    <h2>The Logistic Curve Connects Them</h2>

    <p>
      Logistic regression uses a logistic function to translate logits back into probabilities.
    </p>

    <p>
      This creates the familiar S-shaped logistic curve.
    </p>

    <figure style="margin:1rem 0;max-width:420px">
        <svg viewBox="0 0 360 230" role="img" id="esa-logistic-figure" aria-label="Logistic curve: probability rises from near 0 to near 1 as the logit goes from −6 to 6, and equals 0.5 at logit 0" style="width:100%;height:auto">
        <line x1="42" y1="190" x2="350" y2="190" stroke="currentColor" stroke-opacity=".4"/>
        <line x1="42" y1="12" x2="42" y2="190" stroke="currentColor" stroke-opacity=".4"/>
        <line x1="42" y1="101.0" x2="350" y2="101.0" stroke="currentColor" stroke-dasharray="5 4" stroke-opacity=".5"/>
        <text x="38" y="194.0" text-anchor="end" font-size="12" fill="currentColor">0</text>
        <text x="38" y="105.0" text-anchor="end" font-size="12" fill="currentColor">0.5</text>
        <text x="38" y="16.0" text-anchor="end" font-size="12" fill="currentColor">1</text>
        <text x="42.0" y="205" text-anchor="middle" font-size="12" fill="currentColor">−6</text>
        <text x="119.0" y="205" text-anchor="middle" font-size="12" fill="currentColor">−3</text>
        <text x="196.0" y="205" text-anchor="middle" font-size="12" fill="currentColor">0</text>
        <text x="273.0" y="205" text-anchor="middle" font-size="12" fill="currentColor">3</text>
        <text x="350.0" y="205" text-anchor="middle" font-size="12" fill="currentColor">6</text>
        <text x="196" y="225" text-anchor="middle" font-size="12" fill="currentColor">logit</text>
        <text x="11" y="101" text-anchor="middle" font-size="12" fill="currentColor" transform="rotate(-90 11 101)">probability</text>
        <polyline points="42.0,189.6 47.1,189.5 52.3,189.3 57.4,189.2 62.5,189.0 67.7,188.8 72.8,188.5 77.9,188.2 83.1,187.8 88.2,187.4 93.3,186.8 98.5,186.1 103.6,185.3 108.7,184.3 113.9,183.0 119.0,181.6 124.1,179.8 129.3,177.7 134.4,175.2 139.5,172.2 144.7,168.8 149.8,164.8 154.9,160.1 160.1,154.8 165.2,148.8 170.3,142.1 175.5,134.8 180.6,126.9 185.7,118.6 190.9,109.9 196.0,101.0 201.1,92.1 206.3,83.4 211.4,75.1 216.5,67.2 221.7,59.9 226.8,53.2 231.9,47.2 237.1,41.9 242.2,37.2 247.3,33.2 252.5,29.8 257.6,26.8 262.7,24.3 267.9,22.2 273.0,20.4 278.1,19.0 283.3,17.7 288.4,16.7 293.5,15.9 298.7,15.2 303.8,14.6 308.9,14.2 314.1,13.8 319.2,13.5 324.3,13.2 329.5,13.0 334.6,12.8 339.7,12.7 344.9,12.5 350.0,12.4" fill="none" stroke="#2563eb" stroke-width="2.5"/>
        <circle cx="196.0" cy="101.0" r="4" fill="currentColor"/><circle cx="221.7" cy="59.9" r="4" fill="currentColor"/><circle cx="273.0" cy="20.4" r="4" fill="currentColor"/><circle cx="298.7" cy="15.2" r="4" fill="currentColor"/></svg>
      <figcaption>The logistic curve p = 1/(1 + e<sup>−logit</sup>). The dots mark logits 0, 1, 3 and 4.</figcaption>
    </figure>

    <p>
      Small changes in logit values can produce different changes in probability depending on where you are on the curve.
    </p>

    <p>
      Moving from logit 0 to 1 raises the probability from 0.500 to 0.731, a gain of 0.231. Moving from logit 3 to 4 raises it only from 0.953 to 0.982, a gain of 0.029. The step on the logit scale is the same; the change in probability is not.
    </p>

    <h2>Why This Matters for Coefficients</h2>

    <p>
      In linear regression, coefficients describe changes in the outcome itself.
    </p>

    <p>
      In logistic regression, coefficients describe changes in the logit.
    </p>

    <p>
      This makes interpretation slightly less direct.
    </p>

    <p>
      Analysts often convert results into odds ratios or probabilities for easier interpretation.
    </p>

    <h2>What Happens at Probability 0.5?</h2>

    <p>
      A probability of 0.5 represents an even chance.
    </p>

    <p>
      On the logit scale:
    </p>

    <div class="example-box">

      <p>
        Probability = 0.5 → Logit = 0
      </p>
    </div>

    <p>
      Zero is therefore a special point on the logit scale.
    </p>

    <h2>Why Probabilities Near 0 and 1 Behave Differently</h2>

    <p>
      Near the middle of the probability scale, small logit changes can produce noticeable probability changes.
    </p>

    <p>
      Near 0 or 1, the same logit change may produce much smaller probability changes.
    </p>

    <p>
      This nonlinear relationship is a key feature of logistic regression.
    </p>

    <div class="concept-box">

      <strong>Important perspective:</strong>

      <p>
        Equal changes in logits do not necessarily correspond to equal changes in probability.
      </p>

    </div>

    <h2>Logits Make Regression Possible</h2>

    <p>
      The logit transformation allows logistic regression to:
    </p>

    <ul class="bullets">

      <li>Use linear predictors</li>

      <li>Maintain valid probabilities</li>

      <li>Avoid impossible predictions</li>

      <li>Model binary outcomes effectively</li>

    </ul>

    <p>
      Without this transformation, standard regression techniques would not work well for binary outcomes.
    </p>

    <h2>The Bigger Picture</h2>

    <p>
      Logistic regression appears to predict probabilities directly, but internally it operates on the logit scale.
    </p>

    <p>
      This transformation converts a bounded quantity into one that can be modeled using linear methods.
    </p>

    <p>
      Understanding this distinction provides the foundation for interpreting odds and odds ratios.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        Probabilities describe chances between 0 and 1, while logits transform those probabilities onto an unrestricted scale. Logistic regression models logits because a linear combination of predictors can take any value on that scale while the probabilities stay valid.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      The logit is built from another important concept: odds.
    </p>

    <p>
      Odds provide the bridge between probabilities and logits and are central to interpreting logistic regression results.
    </p>

    <p>
      The next lesson introduces odds and explains how they differ from probabilities.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Probabilities are restricted to values between 0 and 1</li>

        <li>Directly modeling probabilities creates challenges for regression</li>

        <li>Logits transform probabilities onto an unrestricted scale</li>

        <li>The 0/1 outcomes are not converted into logits; the coefficients are estimated by maximum likelihood</li>

        <li>Logistic regression is linear in the logit, not in the probability</li>

        <li>The logistic curve converts logits back into probabilities</li>

        <li>Probability 0.5 corresponds to a logit of 0</li>

        <li>Equal changes in logits do not imply equal probability changes</li>

        <li>The logit transformation makes binary outcome modeling possible</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/modeling/extensions/logistic-regression/">
         ← Previous: Logistic Regression
      </a>

      <a class="btn"
         href="/modeling/extensions/odds/">
         Next: Odds →
      </a>

    </div>

  </div>

</section>