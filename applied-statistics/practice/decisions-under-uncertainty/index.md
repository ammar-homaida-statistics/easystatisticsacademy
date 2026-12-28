---
layout: default
title: "Decisions Under Uncertainty"
description: "Decide when the effect is uncertain: expected net benefit, probability thresholds from unequal costs, and the value of more data, with an interactive lab."
permalink: /applied-statistics/practice/decisions-under-uncertainty/
sidebar: false
learning_resource: true
translation_pair: decisions-under-uncertainty
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {
  const KEY = "esa_continue_applied_practice_lesson_v0";
  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/practice/decisions-under-uncertainty/",
      label: "Decisions Under Uncertainty",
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
      <span class="badge">Block 7</span>
      <span class="badge">Practice</span>
      <span class="badge">Risk</span>
    </div>

    <h1>Decisions Under Uncertainty</h1>

    {% include lab-noscript.html %}
    <p><a href="/ar/applied-statistics/practice/decisions-under-uncertainty/" lang="ar" dir="rtl">اقرأ بالعربية: القرارات في ظل عدم اليقين</a></p>

    <p class="lead">Uncertainty does not go away before a decision has to be made. Waiting is also a decision, and it has a cost.</p>
    <p class="lead">This lesson gives two simple tools: expected net benefit and a probability threshold.</p>

    <div class="hero-actions">
      <a class="btn" href="/applied-statistics/practice/practical-vs-statistical-significance/">← Previous Lesson</a>
      <a class="btn btn-outline" href="/applied-statistics/practice/understanding-limitations/">Next: Understanding Limitations →</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>Expected Net Benefit</h2>
<p>The teaching method costs 30 per student, and one point is worth 10. If the true effect is d points, the net benefit per student is 10 × d − 30.</p>
<p>We do not know d. We have an estimate of 5.1 with standard error 2.06. When benefit and cost grow in a straight line, only the expected effect is needed:</p>
<div class="example-box">
<p>Expected net benefit = 10 × 5.1 − 30 = 21 per student</p>
</div>
<p>It is positive, so adopting is the better choice on average. The alternative, keeping the standard method, has net benefit 0.</p>
<h2>How Often Would This Be Wrong?</h2>
<p>To describe the uncertainty, we treat the true effect as normal with mean 5.1 and standard deviation 2.06. This is a Bayesian statement. It uses no information from outside the study.</p>
<ul class="bullets">
<li>The chance that the true effect is below the break-even value of 3 points is 15%</li>
<li>If we adopt, the expected loss from this uncertainty is 1.65 per student</li>
</ul>
<p>The second number is what perfect information would be worth. For 2,000 students it is about 3,300. A further study that costs more than this cannot pay for itself in this decision, if only these students are affected.</p>
<div class="concept-box" id="esa-dec-lab" aria-labelledby="esa-dec-title" style="min-width:0;overflow-wrap:anywhere">
<h3 id="esa-dec-title">Interactive Lab: Two Ways to Decide</h3>
<p>Compare a decision based on expected net benefit with the rule “adopt if p &lt; 0.05”. The start values are the example above.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:1rem">
<label>Estimated effect (points)
<input id="esa-dec-est" type="number" min="-1000" max="1000" step="any" value="5.1" style="display:block;width:100%"></label>
<label>Standard error
<input id="esa-dec-se" type="number" min="0.01" max="1000" step="any" value="2.06" style="display:block;width:100%"></label>
<label>Cost per student
<input id="esa-dec-cost" type="number" min="0" max="1000000" step="any" value="30" style="display:block;width:100%"></label>
<label>Value of one point
<input id="esa-dec-value" type="number" min="0.01" max="1000000" step="any" value="10" style="display:block;width:100%"></label>
<label>What was known before the study
<select id="esa-dec-prior" style="display:block;width:100%"><option value="none">Nothing used: only this study</option><option value="skeptical">Skeptical: effects are usually near 0 (SD 4)</option></select></label>
</div>
<p style="display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem">
<button type="button" class="btn btn-outline" id="esa-dec-notsig">Not significant, worth it</button>
<button type="button" class="btn btn-outline" id="esa-dec-sig">Significant, not worth it</button>
<button type="button" class="btn btn-outline" id="esa-dec-reset">Reset</button>
</p>
<p id="esa-dec-status" role="status" aria-live="polite"></p>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Results for the decision">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>Results for the decision</caption>
<thead><tr><th scope="col">Quantity</th><th scope="col">Value</th></tr></thead>
<tbody id="esa-dec-table"></tbody>
</table>
</div>
<figure style="margin:0;max-width:520px">
<svg id="esa-dec-chart" viewBox="0 0 360 186" role="img" aria-label="Uncertainty about the true effect, with the break-even effect" style="width:100%;height:auto"></svg>
<figcaption>Curve: uncertainty about the true effect. Solid line: break-even effect. Shaded: effects too small to pay for the method. Dashed line: no effect.</figcaption>
</figure>
<p>The curve is a normal distribution. Without outside information it is centered on the estimate. The skeptical option pulls it toward 0.</p>
</div>
<script src="/js/decision-value-lab.js" defer></script>
<h2>What the Lab Shows</h2>
<ul class="bullets">
<li><strong>Not significant, worth it:</strong> the estimate 4 with standard error 2.5 has p = 0.110, but the expected net benefit is 10. Not adopting would give up an expected gain.</li>
<li><strong>Significant, not worth it:</strong> the estimate 1 with standard error 0.3 has p &lt; 0.001, and the expected net benefit is −20.</li>
<li><strong>Skeptical start:</strong> with the first values, the expected effect falls from 5.1 to 4.03, and the net benefit from 21 to 10.31.</li>
</ul>
<p>Health economists have discussed this for a long time. Claxton (1999) argues that the choice between two treatments should follow the expected net benefit, and that uncertainty decides whether to collect more data.</p>
<h2>When the Simple Rule Is Not Enough</h2>
<ul class="bullets">
<li><strong>The decision cannot be reversed.</strong> Then waiting for more data has a value of its own.</li>
<li><strong>A large loss would be a catastrophe.</strong> The average hides it. Look at the bad cases as well.</li>
<li><strong>The estimate is biased.</strong> The curve shows only random error. See the next lesson.</li>
<li><strong>The result was selected.</strong> If this is the best of many tested ideas, the estimate is probably too high.</li>
</ul>
<h2>A Probability Threshold From Two Costs</h2>
<p>Many decisions concern one case: is this payment a fraud, does this machine need repair? Let p be the probability of the problem. Acting without need costs A. Missing a real problem costs M.</p>
<p>Acting is better when the expected cost of not acting, p × M, is larger than the expected cost of acting without need, (1 − p) × A.</p>
<div class="concept-box">
<strong>Threshold:</strong>
<p>Act if p is above A ÷ (A + M).</p>
</div>
<div class="table-wrap" tabindex="0" role="region" aria-label="Probability thresholds for different costs of a missed problem">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">A missed problem costs</th><th scope="col">Act above</th></tr></thead>
<tbody>
<tr><td>the same as a needless action</td><td>50%</td></tr>
<tr><td>4 times as much</td><td>20%</td></tr>
<tr><td>9 times as much</td><td>10%</td></tr>
<tr><td>19 times as much</td><td>5%</td></tr>
</tbody>
</table>
</div>
<p>The threshold 50% is right only if both errors cost the same. Pauker and Kassirer (1980) used this kind of reasoning for medical tests and treatment.</p>
<h2>Good Decision, Bad Outcome</h2>
<p>A good decision can end badly by chance, and a poor one can end well. Judge a decision by what was known when it was made. Judge a procedure by its results over many decisions.</p>
<p>References:</p>
<ul class="bullets">
<li>Claxton, K. (1999). The irrelevance of inference: a decision-making approach to the stochastic evaluation of health care technologies. <em>Journal of Health Economics</em>, 18(3), 341–364.</li>
<li>Pauker, S. G., &amp; Kassirer, J. P. (1980). The threshold approach to clinical decision making. <em>New England Journal of Medicine</em>, 302(20), 1109–1117.</li>
</ul>

<div class="summary-box">
<h2>Lesson Takeaways</h2>
<ul class="bullets">
<li>Compare options by their expected net benefit</li>
<li>The rule p &lt; 0.05 ignores costs and values</li>
<li>The expected loss from uncertainty limits what more data can be worth</li>
<li>Unequal costs move the probability threshold away from 50%</li>
<li>Judge a decision by the information that was available</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/applied-statistics/practice/practical-vs-statistical-significance/">← Previous: Practical vs Statistical Significance</a>
<a class="btn" href="/applied-statistics/practice/understanding-limitations/">Next: Understanding Limitations →</a>
</div>

</div>

</section>
