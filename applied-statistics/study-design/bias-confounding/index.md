---
layout: default
title: Bias and Confounding
seo_title: "Bias and Confounding in Study Design"
description: Learn how bias and confounding can distort statistical conclusions and why identifying these threats is essential for sound study design.
permalink: /applied-statistics/study-design/bias-confounding/
sidebar: false
learning_resource: true
translation_pair: bias-and-confounding
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_applied_statistics_study_design_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/study-design/bias-confounding/",
      label: "Bias and Confounding",
      ts: Date.now()
    }));
  } catch (_) {
    // The lesson and its independent calculator remain usable without storage.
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
      <span class="badge">Validity</span>
    </div>

    <h1>Bias and Confounding</h1>
{% include lab-noscript.html %}

    <p><a href="/ar/applied-statistics/study-design/bias-confounding/" lang="ar" dir="rtl">اقرأ بالعربية: التحيز والإرباك</a></p>

    <p class="lead">
      Even large datasets and sophisticated statistical methods can produce misleading conclusions if a study contains systematic errors.
    </p>

    <p class="lead">
      Two of the most important threats to valid inference are bias and confounding.
    </p>

    <p class="lead">
      Understanding these concepts helps researchers evaluate evidence more critically and design stronger studies.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/applied-statistics/study-design/sampling-representativeness/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/applied-statistics/study-design/design-and-conclusions/">
         Next: Design and Conclusions →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>What Is Bias?</h2>

    <p>
      Bias refers to systematic error that causes results to deviate from the truth.
    </p>

    <p>
      Unlike random variation, bias pushes findings in a particular direction.
    </p>

    <p>
      Because bias is systematic, increasing the sample size does not automatically eliminate it.
    </p>

    <div class="concept-box">

      <strong>Main idea:</strong>

      <p>
        Bias occurs when the process of collecting, measuring, or analyzing data systematically distorts results.
      </p>

    </div>

    <h2>Bias Versus Random Error</h2>

    <p>
      Random error creates natural variability in results.
    </p>

    <p>
      Bias creates consistent inaccuracies.
    </p>

    <div class="table-wrap">

      <table>

        <thead>
          <tr>
            <th scope="col">Type of Error</th>
            <th scope="col">Effect</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>Random Error</td>
            <td>Produces variability</td>
          </tr>

          <tr>
            <td>Bias</td>
            <td>Produces systematic distortion</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      Both are important, but bias is often more difficult to detect and correct.
    </p>

    <h2>Selection Bias</h2>

    <p>
      Selection bias occurs when the way people enter a study, or stay in it, distorts the result.
    </p>

    <p>
      A difference between included and excluded people is a warning sign. It biases a result when it is related to what the study measures.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">

      <li>Volunteer-based surveys</li>

      <li>Nonresponse in questionnaires</li>

      <li>Excluding certain groups unintentionally</li>

    </ul>

    <p>
      Selection bias can threaten the validity of conclusions.
    </p>

    <h2>Measurement Bias</h2>

    <p>
      Measurement bias occurs when the recorded values are wrong in a systematic way, for example always too low, or too high in one group only.
    </p>

    <p>
      Measurements that scatter around the true value without a preferred direction have a random error, not a bias. Random error is not harmless, though. If half of the variance of a measured exposure is random error, a regression slope of 1 shrinks to 0.5 on average.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">

      <li>Faulty equipment</li>

      <li>Leading survey questions</li>

      <li>Systematic recording errors</li>

      <li>Observer effects</li>

    </ul>

    <p>
      Poor measurement can distort relationships within the data.
    </p>

    <h2>Recall Bias</h2>

    <p>
      Recall bias occurs when errors in remembering are systematic, above all when they differ between the groups that are compared.
    </p>

    <p>
      This issue often appears in retrospective studies.
    </p>

    <p>
      People with a disease may search their memory harder than healthy people. Forgetting that is equally common in both groups is also a measurement error, but it acts differently.
    </p>

    <p>
      <strong>Example.</strong> Suppose 40% of cases and 20% of controls were really exposed. The odds ratio is 2.67.
    </p>

    <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Reported exposure and odds ratio under three patterns of recall">
      <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
        <thead><tr><th scope="col">Recall</th><th scope="col">Cases</th><th scope="col">Controls</th><th scope="col">Odds ratio</th></tr></thead>
        <tbody>
          <tr><th scope="row">Everyone recalls all</th><td>40%</td><td>20%</td><td>2.67</td></tr>
          <tr><th scope="row">Controls forget a quarter</th><td>40%</td><td>15%</td><td>3.78</td></tr>
          <tr><th scope="row">Both forget a quarter</th><td>30%</td><td>15%</td><td>2.43</td></tr>
        </tbody>
      </table>
    </div>

    <p>
      Unequal forgetting exaggerates the association here. Equal forgetting weakens it.
    </p>

    <h2>What Is Confounding?</h2>

    <p>
      Confounding occurs when the exposure and the outcome share a common cause that the analysis does not take into account.
    </p>

    <p>
      This can create associations that are misleading or difficult to interpret.
    </p>

    <p>
      A variable that is only associated with both is not always a confounder. A <strong>mediator</strong> lies on the path from exposure to outcome, and a <strong>collider</strong> is a common effect of two variables. Adjusting for them can create bias. The lesson on <a href="/modeling/multiple-regression/confounding/">confounding in regression</a> has a lab for the three roles.
    </p>

    <div class="concept-box">

      <strong>Key insight:</strong>

      <p>
        Confounding can create an association, exaggerate it, hide it or reverse its direction.
      </p>

    </div>

    <h2>A Classic Example</h2>

    <p>
      Suppose researchers observe a positive relationship between ice cream sales and drowning incidents.
    </p>

    <p>
      It would be incorrect to conclude that ice cream causes drowning.
    </p>

    <p>
      Instead:
    </p>

    <ul class="bullets">

      <li>Warm weather increases ice cream sales</li>

      <li>Warm weather increases swimming activity</li>

      <li>Swimming activity increases drowning risk</li>

    </ul>

    <p>
      Temperature acts as a confounding variable.
    </p>

    <div class="example-box">

      <p>
        Ice Cream Sales ← Temperature → Drowning Incidents
      </p>
    </div>


    <!-- Two-stratum Simpson reversal learning tool -->
    <section class="concept-box" id="esa-simpson-lab" aria-labelledby="esa-simpson-heading" style="min-width:0;overflow-wrap:anywhere">
      <h2 id="esa-simpson-heading">Interactive Confounding and Simpson's Paradox Explorer</h2>
      <p>Compare success rates for two fictional groups, A and B, in two strata.
      A can have a higher success rate <strong>inside both strata</strong> while B appears
      better when all records are combined. This reversal is called
      <strong>Simpson's paradox</strong>, and can arise because the groups have different
      proportions in the easier and harder strata. It shows how aggregation may
      obscure a stratifying variable; a reversal alone does not establish causation.</p>
      <p>The starting numbers are an <strong>illustrative constructed dataset</strong>,
      not recommendations about real treatments or a causal experiment.
      Successes and totals are whole counts, and each stratum total must be positive.</p>
      <div role="region" tabindex="0" aria-label="Editable group successes and totals" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
        <table style="min-width:560px;width:100%">
          <thead><tr><th scope="col">Stratum</th><th scope="col">Group</th><th scope="col">Successes</th><th scope="col">Total observations</th><th scope="col">Rate</th></tr></thead>
          <tbody>
            <tr><th scope="row">Stratum 1 (easier)</th><td>A</td><td><input id="esa-sp-a1-s" type="number" min="0" max="10000" step="1" value="81" aria-label="Group A easier stratum successes" style="max-width:100%;width:90px"></td><td><input id="esa-sp-a1-n" type="number" min="1" max="10000" step="1" value="87" aria-label="Group A easier stratum total" style="max-width:100%;width:90px"></td><td id="esa-sp-a1-rate">—</td></tr>
            <tr><th scope="row">Stratum 1 (easier)</th><td>B</td><td><input id="esa-sp-b1-s" type="number" min="0" max="10000" step="1" value="234" aria-label="Group B easier stratum successes" style="max-width:100%;width:90px"></td><td><input id="esa-sp-b1-n" type="number" min="1" max="10000" step="1" value="270" aria-label="Group B easier stratum total" style="max-width:100%;width:90px"></td><td id="esa-sp-b1-rate">—</td></tr>
            <tr><th scope="row">Stratum 2 (harder)</th><td>A</td><td><input id="esa-sp-a2-s" type="number" min="0" max="10000" step="1" value="192" aria-label="Group A harder stratum successes" style="max-width:100%;width:90px"></td><td><input id="esa-sp-a2-n" type="number" min="1" max="10000" step="1" value="263" aria-label="Group A harder stratum total" style="max-width:100%;width:90px"></td><td id="esa-sp-a2-rate">—</td></tr>
            <tr><th scope="row">Stratum 2 (harder)</th><td>B</td><td><input id="esa-sp-b2-s" type="number" min="0" max="10000" step="1" value="55" aria-label="Group B harder stratum successes" style="max-width:100%;width:90px"></td><td><input id="esa-sp-b2-n" type="number" min="1" max="10000" step="1" value="80" aria-label="Group B harder stratum total" style="max-width:100%;width:90px"></td><td id="esa-sp-b2-rate">—</td></tr>
          </tbody>
        </table>
      </div>
      <div style="display:flex;flex-wrap:wrap;gap:.5rem;margin:1rem 0">
        <button class="btn" type="button" id="esa-sp-run">Recalculate comparisons</button>
        <button class="btn btn-outline" type="button" id="esa-sp-balanced">Use approximately balanced group allocation</button>
        <button class="btn btn-outline" type="button" id="esa-sp-reset">Restore reversal example</button>
      </div>
      <p id="esa-sp-status" role="status" aria-live="polite"></p>
      <div role="region" tabindex="0" aria-label="Pooled and standardized rates" style="max-width:100%;overflow-x:auto;overscroll-behavior-x:contain">
        <table style="min-width:500px;width:100%">
          <thead><tr><th scope="col">Comparison</th><th scope="col">Group A</th><th scope="col">Group B</th><th scope="col">Higher rate</th></tr></thead>
          <tbody>
            <tr><th scope="row">Stratum 1</th><td id="esa-sp-a1-out">—</td><td id="esa-sp-b1-out">—</td><td id="esa-sp-winner1">—</td></tr>
            <tr><th scope="row">Stratum 2</th><td id="esa-sp-a2-out">—</td><td id="esa-sp-b2-out">—</td><td id="esa-sp-winner2">—</td></tr>
            <tr><th scope="row">Pooled (all observations)</th><td id="esa-sp-a-pooled">—</td><td id="esa-sp-b-pooled">—</td><td id="esa-sp-winner-pooled">—</td></tr>
            <tr><th scope="row">Equal-stratum standardized (50% each)</th><td id="esa-sp-a-standard">—</td><td id="esa-sp-b-standard">—</td><td id="esa-sp-winner-standard">—</td></tr>
          </tbody>
        </table>
      </div>
      <p id="esa-sp-explanation"></p>
      <p><strong>How the numbers work:</strong> Each rate is successes divided by its
      own stratum total. The pooled rate uses total successes across both strata divided
      by total observations in the group; it is <em>not</em> an unweighted mean of the two
      stratum rates. The equal-stratum standardized rate averages the two stratum rates
      with a common 50%/50% reference mixture. Standardization permits a descriptive
      comparison at the same stratum mix, but neither it nor stratification alone proves
      a causal effect. The appropriate population, design, unmeasured confounding and
      selection mechanisms still matter.</p>
    </section>
    <script src="/js/simpsons-paradox-lab.js" defer></script>

    <h2>Confounding and Causation</h2>

    <p>
      Confounding is one reason why association does not automatically imply causation.
    </p>

    <p>
      An observed relationship may be genuine, but the mechanism behind it may be misunderstood.
    </p>

    <p>
      Careful study design helps reduce this risk.
    </p>

    <h2>How Experiments Reduce Confounding</h2>

    <p>
      Random assignment breaks the link between the treatment and every variable that existed before it, measured or not.
    </p>

    <p>
      The groups are comparable on average, over many possible assignments.
    </p>

    <p>
      In one experiment the groups still differ by chance. Standard errors and tests take this chance difference into account. Dropout and poor adherence after the assignment can still cause bias.
    </p>

    <div class="concept-box">

      <strong>Important concept:</strong>

      <p>
        Randomization is one of the most effective tools for addressing confounding.
      </p>

    </div>

    <h2>How Observational Studies Address Confounding</h2>

    <p>
      Observational studies cannot rely on random assignment.
    </p>

    <p>
      Researchers instead attempt to account for confounding through:
    </p>

    <ul class="bullets">

      <li>Matching</li>

      <li>Stratification</li>

      <li>Statistical adjustment</li>

      <li>Regression modeling</li>

    </ul>

    <p>
      These approaches help but may not eliminate all confounding.
    </p>

    <p>
      Matching alone is not enough in a case-control study. The matched variable must also be used in the analysis, for example with matched sets or strata. In a calculated example the odds ratio is 3 within each stratum of a confounder. If the controls are matched to the cases on this confounder and the analysis ignores the matching, the odds ratio is 2.18.
    </p>

    <h2>Recognizing Potential Confounders</h2>

    <p>
      When evaluating a study, ask:
    </p>

    <ul class="bullets">

      <li>Could another variable influence both variables of interest?</li>

      <li>Were important background factors measured?</li>

      <li>Were groups comparable before analysis?</li>

    </ul>

    <p>
      These questions help identify possible confounding.
    </p>

    <h2>How Bias and Confounding Are Related</h2>

    <p>
      Bias is the general term: a result is systematically wrong. Confounding is one of its sources. Selection and measurement are two others.
    </p>

    <div class="table-wrap">

      <table>

        <thead>
          <tr>
            <th scope="col">Concept</th>
            <th scope="col">Description</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>Selection or measurement bias</td>
            <td>Systematic error in who is studied or how it is recorded</td>
          </tr>

          <tr>
            <td>Confounding</td>
            <td>Distortion caused by a common cause of exposure and outcome</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      The difference matters in practice. A measured confounder can be adjusted for in the analysis. Selection and measurement errors usually need a better design or extra information.
    </p>

    <h2>Why Large Samples Are Not Enough</h2>

    <p>
      A common misconception is that large samples automatically produce accurate conclusions.
    </p>

    <p>
      Large samples reduce random error.
    </p>

    <p>
      However, systematic bias and confounding can remain regardless of sample size.
    </p>

    <div class="example-box">

      <p>
        A large biased study may be precisely wrong.
      </p>
    </div>

    <h2>Critical Evaluation of Research</h2>

    <p>
      Strong statistical thinking requires looking beyond numerical results.
    </p>

    <p>
      Analysts should evaluate:
    </p>

    <ul class="bullets">

      <li>How participants were selected</li>

      <li>How variables were measured</li>

      <li>Whether confounders were considered</li>

      <li>Whether causal claims are justified</li>

    </ul>

    <p>
      These considerations are central to evidence evaluation.
    </p>

    <div class="concept-box">

      <strong>Important perspective:</strong>

      <p>
        The credibility of a result depends not only on statistical calculations but also on the quality of the study design that produced the data.
      </p>

    </div>

    <h2>The Bigger Picture</h2>

    <p>
      Bias and confounding are among the most important threats to valid statistical conclusions.
    </p>

    <p>
      Researchers work to minimize these threats through careful design, thoughtful measurement, and appropriate analytical methods.
    </p>

    <p>
      Understanding bias and confounding helps analysts interpret evidence more accurately and avoid misleading conclusions.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        Bias is systematic error. It can come from selection, from measurement or from confounding by a common cause. A larger sample removes none of them, so they must be considered when a study is designed.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      The quality of a study design strongly influences the conclusions that researchers can reasonably draw.
    </p>

    <p>
      Some designs support strong causal claims, while others support only descriptions or associations.
    </p>

    <p>
      The next lesson examines how study design affects conclusions and explains how researchers should align claims with the evidence available.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Bias is systematic error that distorts results</li>

        <li>Bias differs from random sampling variation</li>

        <li>Selection bias and measurement bias are common threats</li>

        <li>Confounding comes from a common cause of exposure and outcome</li>

        <li>Confounding can create misleading associations</li>

        <li>Randomization helps reduce confounding</li>

        <li>Large samples do not eliminate bias or confounding</li>

        <li>Evaluating research requires attention to study design as well as statistical results</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/applied-statistics/study-design/sampling-representativeness/">
         ← Previous: Sampling and Representativeness
      </a>

      <a class="btn"
         href="/applied-statistics/study-design/design-and-conclusions/">
         Next: Design and Conclusions →
      </a>

    </div>

  </div>

</section>