---
layout: default
title: Common Study Designs
description: Learn about common study designs, including cross-sectional, cohort, case-control, longitudinal, and experimental designs, and understand when each is appropriate.
permalink: /applied-statistics/study-design/common-designs/
sidebar: false
learning_resource: true
translation_pair: common-study-designs
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_applied_statistics_study_design_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/study-design/common-designs/",
      label: "Common Study Designs",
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
      <span class="badge">Block 2</span>
      <span class="badge">Study Design</span>
      <span class="badge">Research Methods</span>
    </div>

    <h1>Common Study Designs</h1>

    <p><a href="/ar/applied-statistics/study-design/common-designs/" lang="ar" dir="rtl">اقرأ بالعربية: تصاميم الدراسات الشائعة</a></p>

    <p class="lead">
      Researchers use different study designs depending on the questions they want to answer and the practical constraints they face.
    </p>

    <p class="lead">
      Each design offers unique strengths and limitations.
    </p>

    <p class="lead">
      Understanding common study designs helps analysts evaluate evidence and choose appropriate research strategies.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/applied-statistics/study-design/experimental-vs-observational/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/applied-statistics/study-design/sampling-representativeness/">
         Next: Sampling & Representativeness →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>Why Study Designs Differ</h2>

    <p>
      Research questions vary widely.
    </p>

    <p>
      Some studies investigate current conditions, others examine change over time, and some evaluate interventions.
    </p>

    <p>
      Different objectives require different study structures.
    </p>

    <div class="concept-box">

      <strong>Main idea:</strong>

      <p>
        Study designs are frameworks for collecting data in ways that align with specific research goals.
      </p>

    </div>

    <h2>Two Broad Categories</h2>

    <p>
      Most study designs fall into two general groups:
    </p>

    <ul class="bullets">

      <li>Observational designs</li>

      <li>Experimental designs</li>

    </ul>

    <p>
      Within these categories, several common designs appear repeatedly across scientific research.
    </p>

    <h2>Cross-Sectional Studies</h2>

    <p>
      A cross-sectional study observes each unit once, at one point in time or within a short period.
    </p>

    <p>
      Researchers obtain a snapshot of a population and analyze characteristics as they currently exist.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">

      <li>Public opinion surveys</li>

      <li>Health surveys</li>

      <li>Market research studies</li>

    </ul>

    <p>
      Cross-sectional designs are among the most common observational approaches.
    </p>

    <h2>Advantages of Cross-Sectional Studies</h2>

    <ul class="bullets">

      <li>Relatively inexpensive</li>

      <li>Quick to conduct</li>

      <li>Useful for describing populations</li>

      <li>Suitable for large samples</li>

    </ul>

    <p>
      However, exposure and outcome are measured together, so the data often cannot show which came first.
    </p>

    <h2>Longitudinal Studies</h2>

    <p>
      Longitudinal studies collect data from the same individuals repeatedly over time.
    </p>

    <p>
      Researchers can observe how outcomes evolve and how variables change.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">

      <li>Child development studies</li>

      <li>Aging research</li>

      <li>Long-term health monitoring</li>

    </ul>

    <p>
      These studies provide insight into temporal patterns and trends.
    </p>

    <div class="concept-box">

      <strong>Key insight:</strong>

      <p>
        Cross-sectional studies provide snapshots, while longitudinal studies provide movies.
      </p>

    </div>

    <h2>Cohort Studies</h2>

    <p>
      A cohort study starts with people who do not yet have the outcome and records their exposures.
    </p>

    <p>
      It then compares how often the outcome occurs in people with different exposures. A cohort study is therefore one kind of longitudinal study.
    </p>

    <p>
      Example:
    </p>

    <div class="example-box">

      <p>
        Following smokers and non-smokers for several years to compare disease rates.
      </p>
    </div>

    <p>
      Cohort studies are common in epidemiology and public health.
    </p>

    <h2>Prospective and Retrospective Cohorts</h2>

    <p>
      Cohort studies may be:
    </p>

    <ul class="bullets">

      <li>Prospective — following participants into the future</li>

      <li>Retrospective — using existing records from the past</li>

    </ul>

    <p>
      Both approaches attempt to connect exposures with later outcomes.
    </p>

    <h2>Case-Control Studies</h2>

    <p>
      Case-control studies begin with an outcome and work backward.
    </p>

    <p>
      Researchers identify:
    </p>

    <ul class="bullets">

      <li>Cases (individuals with the outcome)</li>

      <li>Controls (individuals without the outcome)</li>

    </ul>

    <p>
      They then compare past exposures between groups.
    </p>

    <p>
      Example:
    </p>

    <div class="example-box">

      <p>
        Comparing smoking histories among people with and without lung cancer.
      </p>
    </div>

    <h2>Advantages of Case-Control Studies</h2>

    <ul class="bullets">

      <li>Efficient for rare outcomes</li>

      <li>Often less expensive than cohort studies</li>

      <li>Require fewer participants</li>

    </ul>

    <p>
      However, they can be vulnerable to recall and selection biases, and they do not show how common the outcome is.
    </p>

    <h2>What a Case-Control Study Can Estimate</h2>

    <p>
      The researcher decides how many cases and controls to include. The share of cases among exposed people is therefore a product of the design. The <a href="/modeling/extensions/odds/">odds ratio</a> does not depend on this choice.
    </p>

    <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="The same exposure pattern with 100 and with 400 controls">
      <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
        <thead><tr><th scope="col">Controls</th><th scope="col">Exposed cases</th><th scope="col">Exposed controls</th><th scope="col">Cases among exposed</th><th scope="col">Odds ratio</th></tr></thead>
        <tbody>
          <tr><th scope="row">100</th><td>40 of 100</td><td>20 of 100</td><td>67%</td><td>2.67</td></tr>
          <tr><th scope="row">400</th><td>40 of 100</td><td>80 of 400</td><td>33%</td><td>2.67</td></tr>
        </tbody>
      </table>
    </div>

    <p>
      For this reason case-control studies report odds ratios and not risks. When the outcome is rare in the population, the odds ratio is close to the risk ratio.
    </p>

    <h2>Randomized Controlled Trials</h2>

    <p>
      Randomized Controlled Trials (RCTs) are among the most influential experimental designs.
    </p>

    <p>
      Participants are randomly assigned to different conditions.
    </p>

    <p>
      Example:
    </p>

    <div class="example-box">

      <p>
        Randomly assigning patients to receive a new treatment or a standard treatment.
      </p>
    </div>

    <p>
      Randomization balances measured and unmeasured characteristics on average. Differences that remain in one trial are due to chance.
    </p>

    <h2>Why RCTs Are Powerful</h2>

    <p>
      Randomized trials provide strong evidence regarding causal relationships.
    </p>

    <p>
      The reason is the random assignment, not control alone. A study in which the researcher or the patient chooses the treatment can be confounded.
    </p>

    <p>
      RCTs are often called the gold standard for evaluating interventions. A trial with much dropout, poor adherence or biased outcome measurement can still mislead.
    </p>

    <h2>Quasi-Experimental Designs</h2>

    <p>
      Sometimes random assignment is impossible.
    </p>

    <p>
      Researchers may still evaluate interventions using quasi-experimental designs.
    </p>

    <p>
      These studies evaluate an intervention without random assignment. Examples are interrupted time series, difference-in-differences and regression discontinuity designs.
    </p>

    <p>
      Their causal conclusions rest on extra assumptions, which should be stated and checked as far as possible.
    </p>

    <h2>A Comparison of Common Designs</h2>

    <div class="table-wrap">

      <table>

        <thead>
          <tr>
            <th scope="col">Design</th>
            <th scope="col">Primary Purpose</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>Cross-Sectional</td>
            <td>Describe current conditions</td>
          </tr>

          <tr>
            <td>Longitudinal</td>
            <td>Study change over time</td>
          </tr>

          <tr>
            <td>Cohort</td>
            <td>Track exposures and outcomes</td>
          </tr>

          <tr>
            <td>Case-Control</td>
            <td>Study rare outcomes</td>
          </tr>

          <tr>
            <td>RCT</td>
            <td>Evaluate causal effects</td>
          </tr>

        </tbody>

      </table>

    </div>

    <h2>Choosing a Design</h2>

    <p>
      The choice of design depends on:
    </p>

    <ul class="bullets">

      <li>Research objectives</li>

      <li>Ethical constraints</li>

      <li>Available resources</li>

      <li>Time requirements</li>

      <li>Data availability</li>

    </ul>

    <p>
      No single design is optimal for every situation.
    </p>

    <h2>Design Influences Evidence Quality</h2>

    <p>
      Different study designs provide different levels of evidence.
    </p>

    <p>
      In general:
    </p>

    <ul class="bullets">

      <li>Randomized experiments support stronger causal conclusions</li>

      <li>Observational studies often provide stronger real-world context</li>

      <li>Longitudinal studies provide stronger temporal evidence than snapshots</li>

    </ul>

    <p>
      The best design depends on the research question.
    </p>

    <div class="concept-box">

      <strong>Important perspective:</strong>

      <p>
        Strong study design improves the credibility of conclusions long before statistical analysis begins.
      </p>

    </div>

    <h2>The Bigger Picture</h2>

    <p>
      Study designs determine how evidence is generated.
    </p>

    <p>
      Whether researchers collect a snapshot, follow participants over time, compare cases and controls, or conduct randomized experiments, the design shapes what can be learned from the data.
    </p>

    <p>
      Understanding common study designs helps analysts critically evaluate research findings and choose appropriate approaches for future investigations.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        Cross-sectional, longitudinal, cohort, case-control, and experimental designs each serve different research purposes. Selecting an appropriate design is one of the most important decisions in applied statistics.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      Even a well-designed study can produce misleading conclusions if the sample does not adequately represent the population of interest.
    </p>

    <p>
      Sampling methods play a critical role in determining whether results can be generalized.
    </p>

    <p>
      The next lesson explores sampling and representativeness and explains why who is included in a study matters so much.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Different study designs serve different research goals</li>

        <li>Cross-sectional studies provide snapshots at a single point in time</li>

        <li>Longitudinal studies track change over time</li>

        <li>Cohort studies start before the outcome and compare exposures</li>

        <li>Case-control studies begin with outcomes and examine prior exposures</li>

        <li>Randomized controlled trials provide strong causal evidence</li>

        <li>Quasi-experimental designs evaluate interventions without random assignment</li>

        <li>Study design influences the strength and interpretation of evidence</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/applied-statistics/study-design/experimental-vs-observational/">
         ← Previous: Experimental vs Observational Studies
      </a>

      <a class="btn"
         href="/applied-statistics/study-design/sampling-representativeness/">
         Next: Sampling & Representativeness →
      </a>

    </div>

  </div>

</section>