---
layout: default
title: Assumption Violations
seo_title: Assumption Violations in Applied Statistical Analysis
description: Learn what assumption violations are, why they occur, and how they can affect statistical analyses and conclusions.
permalink: /applied-statistics/assumptions/violations/
sidebar: false
learning_resource: true
translation_pair: applied-assumption-violations
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_applied_statistics_assumptions_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/assumptions/violations/",
      label: "Assumption Violations",
      ts: Date.now()
    }));
  } catch (_) {
    // Saving progress is optional; the lesson works without storage.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Applied Statistics</span>
      <span class="badge">Block 3</span>
      <span class="badge">Assumptions</span>
      <span class="badge">Diagnostics</span>
    </div>

    <h1>Assumption Violations</h1>
    <p><a href="/ar/applied-statistics/assumptions/violations/" lang="ar" dir="rtl">اقرأ بالعربية: مخالفة الافتراضات</a></p>

    <p class="lead">
      Statistical assumptions are rarely satisfied perfectly in real-world data.
    </p>

    <p class="lead">
      As a result, analysts frequently encounter assumption violations during statistical analysis.
    </p>

    <p class="lead">
      Understanding these violations is important because their consequences can range from negligible to severe.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/applied-statistics/assumptions/common-assumptions/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/applied-statistics/assumptions/checking/">
         Next: Checking Assumptions →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>What Is an Assumption Violation?</h2>

    <p>
      An assumption violation occurs when the conditions required by a statistical method are not reasonably satisfied.
    </p>

    <p>
      Violations can affect how well a method performs and how much confidence analysts should place in its results.
    </p>

    <p>
      The impact depends on both the assumption involved and the severity of the violation.
    </p>

    <div class="concept-box">

      <strong>Main idea:</strong>

      <p>
        An assumption violation means that the data differ from the conditions expected by a statistical method.
      </p>

    </div>

    <h2>Violations Are Common</h2>

    <p>
      Real-world data are often messy.
    </p>

    <p>
      Analysts frequently encounter:
    </p>

    <ul class="bullets">

      <li>Skewed distributions</li>

      <li>Outliers</li>

      <li>Missing data</li>

      <li>Unequal variability</li>

      <li>Dependent observations</li>

    </ul>

    <p>
      Because perfect datasets are rare, assumption violations are a normal part of statistical work.
    </p>

    <h2>Not All Violations Are Serious</h2>

    <p>
      A common misconception is that any assumption violation automatically invalidates an analysis.
    </p>

    <p>
      In reality, many statistical methods are fairly robust.
    </p>

    <p>
      Small departures from assumptions often have little practical effect.
    </p>

    <div class="concept-box">

      <strong>Key insight:</strong>

      <p>
        The existence of a violation is less important than the extent to which it affects results.
      </p>

    </div>

    <h2>Minor Versus Major Violations</h2>

    <div class="table-wrap">

      <table>

        <thead>
          <tr>
            <th scope="col">Violation Severity</th>
            <th scope="col">Potential Impact</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>Minor</td>
            <td>Little or no practical effect</td>
          </tr>

          <tr>
            <td>Moderate</td>
            <td>Standard errors, intervals and p-values may be noticeably wrong</td>
          </tr>

          <tr>
            <td>Severe</td>
            <td>May substantially distort conclusions</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      Analysts focus primarily on violations that meaningfully affect interpretation.
    </p>

    <h2>Violations of Independence</h2>

    <p>
      Independence violations occur when observations are related to one another.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">

      <li>Repeated measurements on the same person</li>

      <li>Students within the same classroom</li>

      <li>Family-based observations</li>

      <li>Time series data</li>

    </ul>

    <p>
      With positively related observations, the usual standard errors are typically too small and the intervals too narrow. The sample contains less information than its size suggests.
    </p>

    <h2>Violations of Normality</h2>

    <p>
      Normality violations occur when distributions differ substantially from a normal shape.
    </p>

    <p>
      Common examples include:
    </p>

    <ul class="bullets">

      <li>Strong skewness</li>

      <li>Heavy tails</li>

      <li>Extreme outliers</li>

    </ul>

    <p>
      Inference about means tolerates moderate departures from normality, and larger samples make it more reliable. The exceptions are extreme outliers, distributions without a finite variance, and intervals for a single new observation.
    </p>

    <h2>Violations of Equal Variance</h2>

    <p>
      Equal variance violations occur when variability differs substantially across groups or predictor levels.
    </p>

    <p>
      This condition is often called heteroscedasticity.
    </p>

    <p>
      The estimates stay unbiased, but standard errors, confidence intervals and tests can be wrong in either direction.
    </p>

    <h2>Violations of Linearity</h2>

    <p>
      Linearity violations occur when relationships are fundamentally curved or nonlinear.
    </p>

    <p>
      In regression analysis, a linear model may struggle to represent such relationships accurately.
    </p>

    <div class="example-box">

      <p>
        If an outcome rises rapidly at first and then levels off, a straight-line model may not be appropriate.
      </p>
    </div>

    <p>
      Nonlinearity can lead to biased predictions and misleading interpretations.
    </p>

    <h2>Violations of Sampling Assumptions</h2>

    <p>
      Sampling assumptions may be violated when samples are not representative of the population.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">

      <li>Volunteer samples</li>

      <li>Convenience samples</li>

      <li>Coverage problems</li>

      <li>Nonresponse bias</li>

    </ul>

    <p>
      These problems are not only a question of generalization. If selection is related to the outcome, the estimate is biased for the population, and the confidence interval is centered on the wrong value. The calculations run without any warning.
    </p>

    <h2>Outliers as Sources of Violations</h2>

    <p>
      Outliers can contribute to several assumption violations simultaneously.
    </p>

    <p>
      They may:
    </p>

    <ul class="bullets">

      <li>Affect normality</li>

      <li>Distort variance estimates</li>

      <li>Influence regression models</li>

      <li>Create misleading summaries</li>

    </ul>

    <p>
      Analysts therefore pay close attention to unusual observations.
    </p>

    <div class="concept-box">

      <strong>Important concept:</strong>

      <p>
        A single unusual observation can sometimes have a surprisingly large impact on statistical results.
      </p>

    </div>

    <h2>Consequences of Violations</h2>

    <p>
      Depending on the method and the violation, consequences may include:
    </p>

    <ul class="bullets">

      <li>Biased estimates</li>

      <li>Incorrect standard errors</li>

      <li>Misleading p-values</li>

      <li>Poor predictions</li>

      <li>Reduced interpretability</li>

    </ul>

    <p>
      Understanding these consequences helps analysts evaluate whether corrective action is necessary.
    </p>

    <h2>What a Larger Sample Repairs</h2>

    <p>
      It is often said that violations matter only in small samples. This is true for the shape of the distribution. It is not true for the other conditions.
    </p>

    <p>
      The table shows how often a 95% confidence interval contains the true value, for four violations and three sample sizes:
    </p>

    <div class="table-wrap" tabindex="0" role="region" aria-label="Coverage of a 95 percent confidence interval for four violations and three sample sizes">

      <table style="display:table;min-width:0;white-space:normal">

        <caption>Actual coverage of a 95% interval</caption>

        <thead>
          <tr>
            <th scope="col">Violation</th>
            <th scope="col">n = 25</th>
            <th scope="col">n = 100</th>
            <th scope="col">n = 400</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <th scope="row">Skewed data</th>
            <td>92%</td>
            <td>94%</td>
            <td>95%</td>
          </tr>

          <tr>
            <th scope="row">Unequal variances</th>
            <td>81%</td>
            <td>82%</td>
            <td>82%</td>
          </tr>

          <tr>
            <th scope="row">Clusters</th>
            <td>70%</td>
            <td>71%</td>
            <td>71%</td>
          </tr>

          <tr>
            <th scope="row">Selective sample</th>
            <td>84%</td>
            <td>49%</td>
            <td>2%</td>
          </tr>

        </tbody>

      </table>

    </div>

    <ul class="bullets">

      <li><strong>Skewed data:</strong> the t-interval for the mean of exponential data. The central limit theorem repairs the problem.</li>

      <li><strong>Unequal variances:</strong> the pooled t-interval for two groups with sizes 4 to 1, where the smaller group has twice the standard deviation. The error stays. The Welch interval corrects it.</li>

      <li><strong>Clusters:</strong> the t-interval for a mean when the data come from classes of 25 students and the correlation within a class is only 0.1. More classes do not help, as long as the analysis ignores them.</li>

      <li><strong>Selective sample:</strong> the sample mean is too high by 0.2 standard deviations. A larger sample gives a narrower interval around the wrong value, so the coverage falls to zero.</li>

    </ul>

    <p class="muted-mini">
      The values come from 100,000 simulated samples for each cell, and from an exact calculation for the last row.
    </p>

    <div class="concept-box">

      <strong>Important warning:</strong>

      <p>
        A large sample makes an answer precise. It does not make a biased answer correct.
      </p>

    </div>

    <h2>When Violations Matter Most</h2>

    <p>
      Violations tend to be most concerning when:
    </p>

    <ul class="bullets">

      <li>Samples are small and the data are skewed or contain outliers</li>

      <li>Observations are related, or the sample is selective, whatever the sample size</li>

      <li>Departures are severe</li>

      <li>Methods are sensitive to the violated assumption</li>

      <li>Important decisions depend on the results</li>

    </ul>

    <p>
      Context always matters.
    </p>

    <h2>Responding to Violations</h2>

    <p>
      Analysts have several options when assumptions appear questionable.
    </p>

    <p>
      Possible responses include:
    </p>

    <ul class="bullets">

      <li>Using alternative methods</li>

      <li>Transforming variables</li>

      <li>Applying robust procedures</li>

      <li>Collecting additional data, if the problem is one that more data can repair</li>

      <li>Interpreting results more cautiously</li>

    </ul>

    <p>
      The appropriate response depends on the situation.
    </p>

    <h2>Violations Are Part of Analysis</h2>

    <p>
      Experienced analysts expect assumption violations.
    </p>

    <p>
      The goal is not to find perfect data.
    </p>

    <p>
      Instead, the goal is to understand how data differ from assumptions and whether those differences matter.
    </p>

    <div class="concept-box">

      <strong>Important perspective:</strong>

      <p>
        Statistical analysis involves evaluating assumptions, not merely assuming they hold.
      </p>

    </div>

    <h2>The Bigger Picture</h2>

    <p>
      Assumption violations occur whenever real-world data depart from the conditions expected by a statistical method.
    </p>

    <p>
      Some violations have little practical impact, while others can substantially affect conclusions.
    </p>

    <p>
      Understanding these violations helps analysts interpret results responsibly and choose appropriate responses when problems arise.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        Assumption violations are common in applied statistics. Their importance depends on the assumption, the severity of the violation, and the goals of the analysis. Effective analysts evaluate violations and consider their practical consequences.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      Before deciding whether a violation is serious, analysts must first determine whether it exists.
    </p>

    <p>
      This requires diagnostic tools and evaluation techniques designed to assess assumptions directly.
    </p>

    <p>
      The next lesson explores how analysts check assumptions and identify potential problems in real datasets.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Assumption violations occur when data differ from a method's expected conditions</li>

        <li>Violations are common in real-world datasets</li>

        <li>Not all violations meaningfully affect results</li>

        <li>Independence, normality, variance, and linearity can all be violated</li>

        <li>Outliers may contribute to multiple assumption problems</li>

        <li>Larger samples help with non-normal data, but not with dependence, wrong variances or selective samples</li>

        <li>Analysts evaluate the practical impact of violations</li>

        <li>Violations often require diagnostics, alternative methods, or cautious interpretation</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/applied-statistics/assumptions/common-assumptions/">
         ← Previous: Common Assumptions
      </a>

      <a class="btn"
         href="/applied-statistics/assumptions/checking/">
         Next: Checking Assumptions →
      </a>

    </div>

  </div>

</section>