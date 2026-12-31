---
layout: default
title: Beta Distribution
description: Learn how the beta distribution models probabilities and proportions, and why it is fundamental in Bayesian statistics.
permalink: /probability/distributions/beta-distribution/
sidebar: false
learning_resource: true
translation_pair: beta-distribution
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_probability_distributions_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/probability/distributions/beta-distribution/",
    label: "Beta Distribution",
    ts: Date.now()
    }));
  } catch (_) {
    // Storage may be disabled; the page still works without saved progress.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Probability</span>
      <span class="badge">Block 5</span>
      <span class="badge">Distributions</span>
      <span class="badge">Continuous</span>
    </div>

    <h1>Beta Distribution</h1>

    {% include lab-noscript.html %}
    <p><a href="/ar/probability/distributions/beta-distribution/" lang="ar" dir="rtl">العربية — توزيع بيتا</a></p>

    <p class="lead">
      Many real-world quantities represent probabilities or proportions.
    </p>

    <p class="lead">
      The beta distribution is specifically designed to model values that must lie between 0 and 1.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/probability/distributions/gamma-distribution/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/probability/distributions/normal-distribution/">
         Next: Normal Distribution →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>What Is a Beta Distribution?</h2>

    <p>
      The beta distribution is a continuous probability distribution defined on the interval from 0 to 1.
    </p>

    <div class="concept-box">

      <strong>Definition:</strong>

      <p>
        A beta distribution models uncertain probabilities, proportions, and percentages that must remain between 0 and 1.
      </p>

    </div>

    <h2>Why We Need the Beta Distribution</h2>

    <p>
      Many quantities naturally have lower and upper limits.
    </p>

    <div class="example-box">

      <p>
        Probability of success
      </p>

      <p>
        Conversion rate
      </p>

      <p>
        Market share
      </p>

      <p>
        Fraction of defective products
      </p>

      <p>
        Percentage of voters supporting a candidate
      </p>

    </div>

    <p>
      Written as proportions, these values can never be less than 0 or greater than 1.
    </p>

    <p>
      The beta distribution was designed for exactly this situation.
    </p>

    <h2>The Parameters</h2>

    <p>
      The beta distribution uses two shape parameters:
    </p>

    <ul class="bullets">

      <li>α (alpha)</li>

      <li>β (beta)</li>

    </ul>

    <p>
      These parameters determine the shape of the distribution.
    </p>

    <h2>Notation</h2>

    <p>
      A beta random variable is written as:
    </p>

    <div class="example-box">

      <p>
        X ~ Beta(α, β)
      </p>

    </div>

    <p>
      Different values of α and β create dramatically different shapes.
    </p>

    <h2>The Probability Density Function</h2>

    <p>
      The beta density function is:
    </p>

    
    \[
    f_X(x)=\frac{x^{\alpha-1}(1-x)^{\beta-1}}{B(\alpha,\beta)}
    \]


    <p>
      for:
    </p>

    
    \[
    0<x<1,\qquad\alpha>0,\ \beta>0
    \]


    <p>
      where:
    </p>

    
    \[
    B(\alpha,\beta)=\frac{\Gamma(\alpha)\Gamma(\beta)}{\Gamma(\alpha+\beta)}
    \]


    <p>
      is the beta function.
    </p>

    <h2>The Beta Function</h2>

    <p>
      For given α and β, the beta function is the constant that makes the total area under the density equal one.
    </p>

    <p>
      It is closely related to the gamma function studied previously.
    </p>

    <h2>Shape Flexibility</h2>

    <p>
      One of the most useful properties of the beta distribution is its flexibility.
    </p>

    <p>
      Different parameter values create very different shapes.
    </p>

    <h2>Case 1: Uniform Distribution</h2>

    <p>
      When:
    </p>

    
    \[
    \alpha=\beta=1
    \]


    <p>
      the beta distribution becomes:
    </p>

    <div class="example-box">

      <p>
        Uniform(0,1)
      </p>

    </div>

    <p>
      The density is constant: intervals of equal length inside (0, 1) have equal probability.
    </p>

    <h2>Case 2: Symmetric Shape with One Peak</h2>

    <p>
      When:
    </p>

    <div class="example-box">

      <p>
        α = β > 1
      </p>

    </div>

    <p>
      the distribution becomes symmetric around 0.5.
    </p>

    <p>
      Larger parameter values create a stronger concentration near the center.
    </p>

    <h2>Case 3: Right-Skewed Shape</h2>

    <p>
      When:
    </p>

    <div class="example-box">

      <p>
        α &lt; β
      </p>

    </div>

    <p>
      more probability lies below 0.5.
    </p>

    <p>
      The mean is below 0.5. If both parameters are above 1, there is one peak and a longer tail on the right.
    </p>

    <h2>Case 4: Left-Skewed Shape</h2>

    <p>
      When:
    </p>

    <div class="example-box">

      <p>
        α &gt; β
      </p>

    </div>

    <p>
      more probability lies above 0.5.
    </p>

    <p>
      The mean is above 0.5. If both parameters are above 1, there is one peak and a longer tail on the left.
    </p>

    <h2>Case 5: U-Shape</h2>

    <p>
      When both parameters are below 1, for example Beta(0.5, 0.5), the density rises without limit near 0 and near 1. Values close to the ends are more common than values near the middle.
    </p>

    <h2>Case 6: A Density That Only Falls or Only Rises</h2>

    <p>
      When α ≤ 1 ≤ β and the two are not both 1, for example Beta(0.5, 3), the density falls from 0 to 1. When α ≥ 1 ≥ β, it rises. There is no interior peak.
    </p>

    <div class="concept-box" id="esa-beta-lab" aria-labelledby="esa-beta-title" style="min-width:0;overflow-wrap:anywhere">
    <h3 id="esa-beta-title">Interactive Lab: Shapes of the Beta Distribution</h3>
    <p>Change α and β and watch the shape. The shaded area is P(X ≤ c).</p>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(150px,100%),1fr));gap:1rem">
    <label>α (0.1 to 200)
    <input id="esa-beta-a" type="number" min="0.1" max="200" step="any" value="2" style="display:block;width:100%"></label>
    <label>β (0.1 to 200)
    <input id="esa-beta-b" type="number" min="0.1" max="200" step="any" value="5" style="display:block;width:100%"></label>
    <label>c (0 to 1)
    <input id="esa-beta-c" type="number" min="0" max="1" step="any" value="0.5" style="display:block;width:100%"></label>
    </div>
    <p style="display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem">
    <button type="button" class="btn btn-outline" id="esa-beta-flat">Beta(1, 1)</button>
    <button type="button" class="btn btn-outline" id="esa-beta-right">Beta(2, 5)</button>
    <button type="button" class="btn btn-outline" id="esa-beta-left">Beta(5, 2)</button>
    <button type="button" class="btn btn-outline" id="esa-beta-peak">Beta(20, 20)</button>
    <button type="button" class="btn btn-outline" id="esa-beta-u">Beta(0.5, 0.5)</button>
    <button type="button" class="btn btn-outline" id="esa-beta-j">Beta(0.5, 3)</button>
    <button type="button" class="btn btn-outline" id="esa-beta-reset">Reset</button>
    </p>
    <p id="esa-beta-status" role="status" aria-live="polite"></p>
    <figure style="margin:0;max-width:460px">
    <svg id="esa-beta-chart" viewBox="0 0 360 200" role="img" aria-label="Density of the beta distribution" style="width:100%;height:auto"></svg>
    <figcaption>Density of X on the interval from 0 to 1. The dashed line marks c. Where the density is unbounded, the curve is cut off at the top of the chart.</figcaption>
    </figure>
    <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Summary of the distribution">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
    <caption>Summary of the distribution</caption>
    <thead><tr><th scope="col">Quantity</th><th scope="col">Value</th></tr></thead>
    <tbody id="esa-beta-table"></tbody>
    </table>
    </div>
    </div>
    <script src="/js/beta-shape-lab.js" defer></script>

    <h2>The Mean</h2>

    <p>
      The expected value of a beta distribution is:
    </p>

    
    \[
    E[X]=\frac{\alpha}{\alpha+\beta}
    \]


    <div class="concept-box">

      <strong>Interpretation:</strong>

      <p>
        The mean reflects the balance between α and β.
      </p>

    </div>

    <h2>Example of the Mean</h2>

    <p>
      Suppose:
    </p>

    <div class="example-box">

      <p>
        α = 8
      </p>

      <p>
        β = 2
      </p>

    </div>

    <p>
      Then:
    </p>

    
    \[
    E[X]=\frac8{8+2}=0.8
    \]


    <p>
      The distribution is centered near 0.8.
    </p>

    <h2>The Variance</h2>

    <p>
      The variance is:
    </p>

    
    \[
    \operatorname{Var}(X)=\frac{\alpha\beta}{(\alpha+\beta)^2(\alpha+\beta+1)}
    \]


    <p>
      Variability depends on both parameters.
    </p>

    <h2>How Confidence Changes Shape</h2>

    <p>
      Consider two distributions with the same mean:
    </p>

    <div class="example-box">

      <p>
        Beta(2,2)
      </p>

      <p>
        Beta(200,200)
      </p>

    </div>

    <p>
      Both have mean 0.5.
    </p>

    <p>
      However,
      Beta(200,200) is much more concentrated around 0.5.
    </p>

    <p>
      Larger parameters imply greater certainty.
    </p>

    <h2>The Bayesian Interpretation</h2>

    <p>
      The beta distribution is especially important in Bayesian statistics.
    </p>

    <p>
      It is often used to represent uncertainty about an unknown probability.
    </p>

    <div class="example-box">

      <p>
        What is the true conversion rate?
      </p>

      <p>
        What is the true disease prevalence?
      </p>

      <p>
        What is the true click-through probability?
      </p>

    </div>

    <p>
      The beta distribution provides a probability model for these unknown probabilities.
    </p>

    <h2>Why Bayesian Analysts Love the Beta Distribution</h2>

    <p>
      When observing successes and failures,
      beta distributions update very naturally.
    </p>

    <p>
      Suppose p has the distribution Beta(α, β) before the data. After s successes and f failures in independent trials with the same p, its distribution is Beta(α + s, β + f).
    </p>

    <p>
      Example: start with Beta(2, 2) and observe 8 successes and 2 failures. The result is Beta(10, 4), with mean 10/14 = 0.714. The observed proportion is 0.8. The starting distribution pulls the estimate toward 0.5.
    </p>

    <p>
      This mathematical convenience makes them a standard Bayesian tool.
    </p>

    <h2>Applications of the Beta Distribution</h2>

    <ul class="bullets">

      <li>A/B testing</li>

      <li>Marketing conversion analysis</li>

      <li>Reliability estimation</li>

      <li>Medical probability modeling</li>

      <li>Survey response proportions</li>

      <li>Bayesian inference</li>

    </ul>

    <p>
      Any uncertain probability may potentially be modeled with a beta distribution.
    </p>

    <h2>Relationship to Other Distributions</h2>

    <div class="table-wrap">

      <table>
<caption>Distributions related to the beta distribution</caption>

        <thead>

          <tr>
            <th scope="col">Distribution</th>
            <th scope="col">Relationship</th>
          </tr>

        </thead>

        <tbody>

          <tr>
            <td>Uniform</td>
            <td>Beta(1,1)</td>
          </tr>

          <tr>
            <td>Gamma</td>
            <td>For independent X ~ Gamma(α, λ) and Y ~ Gamma(β, λ), X/(X + Y) ~ Beta(α, β)</td>
          </tr>

          <tr>
            <td>Bernoulli/Binomial</td>
            <td>Common Bayesian partner</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>Why the Beta Distribution Matters</h2>

    <p>
      The beta distribution is the standard probability model for uncertain probabilities.
    </p>

    <p>
      Its flexibility allows it to represent a wide range of beliefs and data situations.
    </p>

    <p>
      It plays a foundational role in modern Bayesian statistics and decision-making under uncertainty.
    </p>

    <h2>The Limitation</h2>

    <p>
      Beta distributions are restricted to values between 0 and 1.
    </p>

    <p>
      Values of exactly 0 or 1 have probability zero in this model. Data that contain them, such as a day without any sale in a list of conversion rates, need a different or an extended model.
    </p>

    <p>
      Many measurements are not limited to the interval from 0 to 1.
    </p>

    <div class="example-box">

      <p>
        Heights
      </p>

      <p>
        Test scores
      </p>

      <p>
        Measurement errors
      </p>

      <p>
        IQ scores
      </p>

    </div>

    <p>
      Such quantities are often modeled, at least approximately, using the most famous probability distribution of all:
      the normal distribution.
    </p>

    <h2>Looking Ahead</h2>

    <p>
      The normal distribution is the central distribution of probability and statistics.
    </p>

    <p>
      Its appearance throughout science, data analysis, and machine learning makes it one of the most important concepts in all of statistics.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>The beta distribution models probabilities and proportions between 0 and 1</li>

        <li>It is controlled by two shape parameters, α and β</li>

        <li>The beta distribution can take many different shapes</li>

        <li>The mean equals α/(α + β)</li>

        <li>The variance depends on both α and β</li>

        <li>Beta(1,1) is the uniform distribution</li>

        <li>The beta distribution is fundamental in Bayesian statistics</li>

        <li>It is widely used to model uncertainty about probabilities</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/probability/distributions/gamma-distribution/">
         ← Previous: Gamma Distribution
      </a>

      <a class="btn"
         href="/probability/distributions/normal-distribution/">
         Next: Normal Distribution →
      </a>

    </div>

  </div>

</section>