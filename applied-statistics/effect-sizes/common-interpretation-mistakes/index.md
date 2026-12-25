---
layout: default
title: "Common Interpretation Mistakes"
description: "Eight frequent mistakes with p-values, confidence intervals and effect sizes, each with a worked number and a better sentence for your report."
permalink: /applied-statistics/effect-sizes/common-interpretation-mistakes/
sidebar: false
learning_resource: true
translation_pair: applied-interpretation-mistakes
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {
  const KEY = "esa_continue_applied_effect-sizes_lesson_v0";
  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/effect-sizes/common-interpretation-mistakes/",
      label: "Common Interpretation Mistakes",
      ts: Date.now()
    }));
  } catch (_) {
    // Progress is optional; denied or full storage must not interrupt lessons.
  }
})();
</script>

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Applied Statistics</span>
      <span class="badge">Block 4</span>
      <span class="badge">Effect Sizes</span>
      <span class="badge">Mistakes</span>
    </div>

    <h1>Common Interpre<wbr>tation Mistakes</h1>
    <p><a href="/ar/applied-statistics/effect-sizes/common-interpretation-mistakes/" lang="ar" dir="rtl">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">Most interpretation mistakes are easy to avoid once you have seen them with numbers.</p>
    <p class="lead">This lesson collects eight of them, each with a sentence you can use instead.</p>

    <div class="hero-actions">
      <a class="btn" href="/applied-statistics/effect-sizes/confidence-intervals-in-interpretation/">← Previous Lesson</a>
      <a class="btn btn-outline" href="/applied-statistics/common-mistakes/">Next Block: Common Mistakes &amp; Pitfalls →</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>1. “The p-value is the probability that there is no effect”</h2>
<p>The p-value is calculated <em>under the assumption</em> that there is no effect. It is the probability of data at least as extreme as those observed, given that assumption and the model. It cannot be the probability of the assumption itself.</p>
<div class="example-box">
<p><strong>Better:</strong> “If there were no difference, a result at least this extreme would occur in about 5% of studies (p = 0.048).”</p>
</div>
<h2>2. “Not significant, so there is no effect”</h2>
<p>Altman and Bland (1995) put it in a title: absence of evidence is not evidence of absence. A trial with 10 people per group and a 95% interval from −10.8 to 26.8 is compatible with a large benefit and with harm.</p>
<div class="example-box">
<p><strong>Better:</strong> “The study was too small to show whether the treatment helps (difference 8 points, 95% CI −10.8 to 26.8).”</p>
</div>
<h2>3. “A was significant and B was not, so A works better”</h2>
<p>Study A estimates an effect of 25 with standard error 10, study B an effect of 10 with standard error 10. A is significant (p = 0.012) and B is not (p = 0.32). The difference between them is 15 with standard error 14.1, which gives p = 0.29.</p>
<div class="example-box">
<p><strong>Better:</strong> test the difference itself. Here the data do not show that A and B differ.</p>
</div>
<p>Gelman and Stern (2006) use this example.</p>
<h2>4. “A smaller p-value means a larger effect”</h2>
<p>A difference of 1 point with 5,000 people per group gives p &lt; 0.001. A difference of 8 points with 10 people per group gives p = 0.38. The p-value combines the effect, the spread and the sample size.</p>
<div class="example-box">
<p><strong>Better:</strong> report the effect with its interval, and the p-value next to it.</p>
</div>
<h2>5. “There is a 95% probability that the true effect lies in this interval”</h2>
<p>In the usual (frequentist) theory the true effect is fixed and the interval varies from sample to sample. The 95% is the long-run success rate of the method. A probability statement about the effect needs a Bayesian analysis with a prior distribution.</p>
<div class="example-box">
<p><strong>Better:</strong> “The data are compatible with effects from 0.03 to 7.97 points (95% CI).”</p>
</div>
<h2>6. Trusting the size of a significant result from a small study</h2>
<p>Suppose the true effect is d = 0.20 and each group has 25 people. The test then has a power of only about 11%. In the studies that reach significance, the observed d is on average about 0.71 in absolute value, more than three times the truth. About 4% of them even have the wrong sign.</p>
<p>Selecting significant results from small studies therefore produces effects that shrink when the study is repeated.</p>
<div class="example-box">
<p><strong>Better:</strong> “The estimate is imprecise and probably too large. A larger study is needed.”</p>
</div>
<h2>7. “d = 0.2 is small, so it does not matter”</h2>
<p>The labels small, medium and large say nothing about costs and benefits. A small effect that is cheap and reaches many people can matter more than a large effect that is expensive.</p>
<div class="example-box">
<p><strong>Better:</strong> compare the effect with the smallest effect of interest, chosen in advance.</p>
</div>
<h2>8. “The groups differ, so the program caused the difference”</h2>
<p>An effect size describes a difference. Only the design can justify a causal claim. Without random assignment, the groups may have differed before the program started. A small p-value does not remove confounding.</p>
<div class="example-box">
<p><strong>Better:</strong> “Scores were 4 points higher in the program group. Participants chose the program themselves, so other explanations are possible.”</p>
</div>
<h2>A Checklist for Your Report</h2>
<ul class="bullets">
<li>Effect in original units, with the direction stated</li>
<li>Confidence interval</li>
<li>Exact p-value, if a test was planned</li>
<li>Comparison with the smallest effect of interest</li>
<li>Sample size, and how many comparisons were made</li>
<li>Causal words only if the design supports them</li>
</ul>
<p>References:</p>
<ul class="bullets">
<li>Altman, D. G., &amp; Bland, J. M. (1995). Absence of evidence is not evidence of absence. <em>BMJ</em>, 311(7003), 485.</li>
<li>Gelman, A., &amp; Stern, H. (2006). The difference between “significant” and “not significant” is not itself statistically significant. <em>The American Statistician</em>, 60(4), 328–331.</li>
</ul>
<p>See also <a href="/inference/interpretation-reporting/p-values-what-they-mean/">P-Values: What They Mean</a> and <a href="/inference/interpretation-reporting/multiple-testing-and-false-positives/">Multiple Testing and False Positives</a>.</p>

<div class="summary-box">
<h2>Lesson Takeaways</h2>
<ul class="bullets">
<li>A p-value is not the probability that there is no effect</li>
<li>A non-significant result is not evidence of no effect</li>
<li>Compare two results by testing their difference</li>
<li>Significant effects from small studies are usually exaggerated</li>
<li>An effect size does not show its cause</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/applied-statistics/effect-sizes/confidence-intervals-in-interpretation/">← Previous: Confidence Intervals in Interpretation</a>
<a class="btn" href="/applied-statistics/common-mistakes/">Next Block: Common Mistakes &amp; Pitfalls →</a>
</div>

</div>

</section>
