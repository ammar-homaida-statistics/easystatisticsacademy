---
layout: default
title: Reporting Assumptions and Limitations
description: Learn how to communicate assumptions, limitations, uncertainty, and robustness transparently so statistical conclusions can be interpreted appropriately.
permalink: /inference/assumptions-robustness/reporting-assumptions-and-limitations/
sidebar: false
learning_resource: true
translation_pair: reporting-assumptions-and-limitations
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_inference_assumptions_robustness_lesson_v0";

  try { localStorage.setItem(KEY, JSON.stringify({
    url: "/inference/assumptions-robustness/reporting-assumptions-and-limitations/",
    label: "Reporting Assumptions and Limitations",
    ts: Date.now()
  })); } catch (_) { /* Storage is optional. */ }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Inference</span>
      <span class="badge">Block 7</span>
      <span class="badge">Assumptions & Robustness</span>
      <span class="badge">Reporting</span>
    </div>

    <h1>Reporting Assumptions and Limitations</h1>
    <p><a href="/ar/inference/assumptions-robustness/reporting-assumptions-and-limitations/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: الإبلاغ عن الافتراضات والقيود</a></p>

    <p class="lead">
      Every statistical analysis relies on assumptions and faces limitations.
    </p>

    <p class="lead">
      Responsible reporting requires communicating these assumptions clearly so readers can evaluate the strength, credibility, and scope of the conclusions.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/inference/assumptions-robustness/sensitivity-analysis-and-specification/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/learning-paths/">
         Continue Learning →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>Why Reporting Matters</h2>

    <p>
      Statistical analysis is not complete when calculations finish.
    </p>

    <p>
      Conclusions must be communicated accurately and transparently.
    </p>

    <p>
      Readers need enough information to understand how results were obtained and how much confidence they deserve.
    </p>

    <div class="concept-box">

      <strong>Main idea:</strong>

      <p>
        Good reporting explains not only what was found, but also the assumptions, uncertainties, and limitations that affect interpretation.
      </p>

    </div>

    <h2>Every Analysis Has Assumptions</h2>

    <p>
      Statistical methods depend on assumptions about:
    </p>

    <ul class="bullets">

      <li>Sampling</li>

      <li>Independence</li>

      <li>Measurement quality</li>

      <li>Distributional properties</li>

      <li>Model structure</li>

    </ul>

    <p>
      Readers should know which assumptions are important and how plausible they appear.
    </p>

    <h2>Every Analysis Has Limitations</h2>

    <p>
      No dataset is perfect.
    </p>

    <p>
      Common limitations include:
    </p>

    <ul class="bullets">

      <li>Small sample sizes</li>

      <li>Missing data</li>

      <li>Measurement error</li>

      <li>Selection bias</li>

      <li>Limited generalizability</li>

    </ul>

    <p>
      Acknowledging limitations strengthens credibility rather than weakening it.
    </p>

    <h2>The Goal Is Transparency</h2>

    <p>
      Transparent reporting allows readers to evaluate evidence independently.
    </p>

    <p>
      Hiding assumptions or limitations can create a misleading impression of certainty.
    </p>

    <div class="concept-box">

      <strong>Transparency principle:</strong>

      <p>
        Statistical conclusions should be accompanied by enough context for others to judge their reliability.
      </p>

    </div>

    <h2>Report Assumptions Explicitly</h2>

    <p>
      Analysts should clearly identify assumptions that materially affect conclusions.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">

      <li>Random sampling assumptions</li>

      <li>Independence assumptions</li>

      <li>Normality assumptions</li>

      <li>Model assumptions</li>

      <li>Missing-data assumptions</li>

    </ul>

    <p>
      Readers should not have to guess what assumptions were made.
    </p>

    <h2>Report Diagnostic Checks</h2>

    <p>
      When assumptions are important, analysts should describe how they were evaluated.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">

      <li>Residual plots</li>

      <li>Normality assessments</li>

      <li>Variance diagnostics</li>

      <li>Sensitivity analyses</li>

    </ul>

    <p>
      This demonstrates that assumptions were considered rather than ignored.
    </p>

    <h2>Communicate Uncertainty</h2>

    <p>
      Statistical results should rarely be presented as certain facts.
    </p>

    <p>
      Instead, uncertainty should be communicated using:
    </p>

    <ul class="bullets">

      <li>Confidence intervals</li>

      <li>Standard errors</li>

      <li>Prediction intervals</li>

      <li>Appropriate language</li>

    </ul>

    <p>
      Uncertainty is a central part of statistical reasoning.
    </p>

    <h2>Avoid Overstating Conclusions</h2>

    <p>
      Statistical evidence rarely proves a claim with absolute certainty.
    </p>

    <p>
      Strong conclusions should only be drawn when supported by strong evidence.
    </p>

    <div class="example-box">

      <p>
        Prefer: "The results suggest..."
      </p>

      <p>
        Avoid: "The results prove..."
      </p>

    </div>

    <h2>Discuss Generalizability</h2>

    <p>
      Readers should understand:
    </p>

    <ul class="bullets">

      <li>Who was studied</li>

      <li>What population is represented</li>

      <li>Where conclusions may apply</li>

      <li>Where conclusions may not apply</li>

    </ul>

    <p>
      Generalization beyond the observed sample requires justification.
    </p>

    <h2>Report Missing Data Issues</h2>

    <p>
      Missing values can influence results substantially.
    </p>

    <p>
      Reports should explain:
    </p>

    <ul class="bullets">

      <li>How much data were missing</li>

      <li>How missingness was handled</li>

      <li>Whether sensitivity analyses were performed</li>

    </ul>

    <p>
      These decisions affect interpretation.
    </p>

    <h2>Report Outliers and Influential Observations</h2>

    <p>
      If unusual observations affect results:
    </p>

    <ul class="bullets">

      <li>Describe how they were identified</li>

      <li>Explain how they were handled</li>

      <li>Report sensitivity analyses when appropriate</li>

    </ul>

    <p>
      Transparency helps readers evaluate robustness.
    </p>

    <h2>Report Robustness Checks</h2>

    <p>
      When alternative specifications or methods were examined:
    </p>

    <ul class="bullets">

      <li>Describe the alternatives</li>

      <li>Summarize the results</li>

      <li>Discuss any important differences</li>

    </ul>

    <p>
      Robust findings are more persuasive when readers can see the evidence.
    </p>

    <h2>Separate Results From Interpretation</h2>

    <p>
      Good reports distinguish:
    </p>

    <ul class="bullets">

      <li>What the data show</li>

      <li>How the results are interpreted</li>

      <li>What conclusions are justified</li>

    </ul>

    <p>
      Mixing these elements can create confusion.
    </p>

    <h2>Acknowledge Alternative Explanations</h2>

    <p>
      Responsible reporting considers whether:
    </p>

    <ul class="bullets">

      <li>Confounding variables exist</li>

      <li>Bias may be present</li>

      <li>Different models might explain the findings</li>

    </ul>

    <p>
      Considering alternatives improves scientific credibility.
    </p>

    <h2>Limitations Are Not Failures</h2>

    <p>
      Every study has constraints.
    </p>

    <p>
      Discussing limitations demonstrates careful scientific thinking rather than weakness.
    </p>

    <div class="concept-box">

      <strong>Important perspective:</strong>

      <p>
        Honest discussion of limitations increases trust because it shows that uncertainty and weaknesses have been considered carefully.
      </p>

    </div>

    <h2>A Reporting Checklist</h2>

    <p>
      Before finalizing an analysis, ask:
    </p>

    <ol>

      <li>Have key assumptions been stated?</li>

      <li>Have assumptions been evaluated?</li>

      <li>Have limitations been acknowledged?</li>

      <li>Has uncertainty been communicated?</li>

      <li>Have robustness checks been reported?</li>

      <li>Do conclusions match the evidence?</li>

    </ol>

    <h2>Why This Matters for Decision-Making</h2>

    <p>
      Statistical analyses often inform important decisions.
    </p>

    <p>
      Decision-makers need:
    </p>

    <ul class="bullets">

      <li>Reliable evidence</li>

      <li>Known uncertainties</li>

      <li>Clear assumptions</li>

      <li>Realistic limitations</li>

    </ul>

    <p>
      Transparent reporting supports better decisions.
    </p>

    <h2>The Scientific Perspective</h2>

    <p>
      Science advances through cumulative evidence.
    </p>

    <p>
      Transparent reporting helps future researchers:
    </p>

    <ul class="bullets">

      <li>Evaluate findings</li>

      <li>Replicate analyses</li>

      <li>Build upon prior work</li>

      <li>Identify areas for improvement</li>

    </ul>

    <p>
      Clear reporting contributes to the reliability of scientific knowledge.
    </p>

    <h2>The Bigger Picture</h2>

    <p>
      Statistical analysis is not only about computation.
    </p>

    <p>
      It is also about communicating evidence responsibly.
    </p>

    <p>
      Reporting assumptions, uncertainty, limitations, and robustness checks allows others to evaluate conclusions fairly and appropriately.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        Responsible statistical reporting requires transparency about assumptions, limitations, uncertainty, and robustness. Conclusions should be presented honestly, with claims that match the strength of the evidence.
      </p>

    </div>

    <h2>Completing the Assumptions &amp; Robustness Block</h2>

    <p>
      You have now completed the Assumptions &amp; Robustness block.
    </p>

    <p>
      This block explored model assumptions, study-design assumptions, normality, independence, heteroscedasticity, outliers, robust methods, bootstrapping, sensitivity analysis, and transparent reporting.
    </p>

    <p>
      Together, these topics provide a framework for evaluating how trustworthy statistical conclusions remain when real-world data depart from ideal theoretical conditions.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>All statistical analyses rely on assumptions and have limitations</li>

        <li>Transparent reporting improves credibility and trust</li>

        <li>Important assumptions should be stated explicitly</li>

        <li>Diagnostic checks should be reported when relevant</li>

        <li>Uncertainty should be communicated clearly</li>

        <li>Robustness checks strengthen confidence in findings</li>

        <li>Limitations should be acknowledged rather than hidden</li>

        <li>Conclusions should match the strength of the evidence</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/inference/assumptions-robustness/sensitivity-analysis-and-specification/">
         ← Previous: Sensitivity Analysis and Specification
      </a>

      <a class="btn"
         href="/learning-paths/">
         Continue Learning →
      </a>

    </div>

  </div>

</section>