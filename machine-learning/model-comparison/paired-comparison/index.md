---
layout: default
title: "Comparing Two Models on the Same Cases"
description: "Two models tested on the same cases form pairs. See why only the disagreements count, how the McNemar test uses them, and what separate intervals hide."
permalink: /machine-learning/model-comparison/paired-comparison/
sidebar: false
learning_resource: true
translation_pair: ml-paired-comparison
math: true
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">
      <div class="badge-row">
        <span class="badge">Machine Learning, Block 6</span>
        <span class="badge">Lesson 2</span>
        <span class="badge">Paired data</span>
        <span class="badge">Interactive lab</span>
      </div>
      <h1>Comparing Two Models on the Same Cases</h1>
      <p><a href="/ar/machine-learning/model-comparison/paired-comparison/" lang="ar" dir="rtl">اقرأ بالعربية: مقارنة نموذجين على الحالات نفسها</a></p>
      {% include lab-noscript.html %}
      <p class="lead">Model A is right in 80% of 200 test cases and model B in 85%. Is B better? The two percentages alone cannot answer that.</p>
      <div class="hero-actions">
        <a class="btn btn-outline" href="/machine-learning/model-comparison/">Back to the block</a>
        <a class="btn btn-outline" href="/machine-learning/">Machine Learning home</a>
      </div>
      <p class="muted-mini">The lab simulates 4,000 test sets in your browser.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Only the disagreements count</h2>
  </div>

  <p>Both models were tested on the same 200 cases, so every case gives a pair of results:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Results of two models on 200 cases">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">Model A</th><th scope="col">B right</th><th scope="col">B wrong</th></tr></thead>
      <tbody>
        <tr><th scope="row">A right</th><td>155</td><td>5</td></tr>
        <tr><th scope="row">A wrong</th><td>15</td><td>25</td></tr>
      </tbody>
    </table>
  </div>

  <p>In 155 cases both are right, and in 25 both are wrong. These 180 cases say nothing about which model is better. The difference comes from the other 20: in 15 only B is right, in 5 only A. So the difference is (15 − 5)/200 = 5 percentage points.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>2) Two intervals for the same difference</h2>
  </div>

  <p>Write u for the share of cases in which exactly one model is right (here 0.10) and d for the difference (0.05). The standard error of a paired difference is</p>

  <div class="card">
  \[
  \operatorname{SE}(d)=\sqrt{\frac{u-d^2}{n}}
  \]
  </div>

  <p>Many reports use the formula for two independent groups instead, as if each model had its own 200 cases:</p>

  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Two ways to compute the interval">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <thead><tr><th scope="col">Method</th><th scope="col">Standard error</th><th scope="col">95% interval, in points</th></tr></thead>
      <tbody>
        <tr><th scope="row">Paired</th><td>0.0221</td><td>0.7 to 9.3</td></tr>
        <tr><th scope="row">As if separate</th><td>0.0379</td><td>−2.4 to 12.4</td></tr>
      </tbody>
    </table>
  </div>

  <p>The second interval contains 0 and hides the difference. Both models find the same cases easy and the same cases hard, so their results rise and fall together. The paired formula removes this shared part. For the same reason, two separate intervals, one per model, are not a valid way to judge the difference: they may overlap although the paired difference is clear.</p>

  <p>For a p-value, the <a href="/inference/classical-tests/mcnemar-test/">McNemar test</a> asks whether 5 against 15 is compatible with a fair coin. The exact test gives p = 0.041. It is the safer choice when there are few disagreements.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>3) The calculation in R and Python</h2>
  </div>

  <div class="clab"><div class="clab-tabs" data-label="Language">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>both &lt;- 155; only_a &lt;- 5; only_b &lt;- 15; none &lt;- 25   # 200 test cases
n &lt;- both + only_a + only_b + none
a &lt;- (both + only_a) / n
b &lt;- (both + only_b) / n
d &lt;- b - a

paired &lt;- sqrt(((only_a + only_b) / n - d^2) / n)
separate &lt;- sqrt(a * (1 - a) / n + b * (1 - b) / n)
cat(sprintf("accuracy %.3f %.3f difference %.3f\n", a, b, d))
for (name in c("paired", "as if separate")) {
  se &lt;- if (name == "paired") paired else separate
  cat(sprintf("%s: SE %.4f, 95%% CI %.3f to %.3f\n", name, se, d - 1.96 * se, d + 1.96 * se))
}
p &lt;- binom.test(only_a, only_a + only_b, 0.5)$p.value
cat(sprintf("exact McNemar p = %.3f\n", p))</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import numpy as np
from scipy import stats

both, only_a, only_b, none = 155, 5, 15, 25      # 200 test cases
n = both + only_a + only_b + none
a, b = (both + only_a) / n, (both + only_b) / n
d = b - a

paired = np.sqrt(((only_a + only_b) / n - d**2) / n)
separate = np.sqrt(a * (1 - a) / n + b * (1 - b) / n)
print(f"accuracy {a:.3f} {b:.3f} difference {d:.3f}")
for name, se in (("paired", paired), ("as if separate", separate)):
    print(f"{name}: SE {se:.4f}, 95% CI {d - 1.96 * se:.3f} to {d + 1.96 * se:.3f}")
p = stats.binomtest(only_a, only_a + only_b, 0.5).pvalue
print(f"exact McNemar p = {p:.3f}")</code></pre>
    </div>
  </div>
  <p class="clab-output-label">Output (Python; R prints the same values)</p>
<pre class="clab-output" tabindex="0"><code>accuracy 0.800 0.850 difference 0.050
paired: SE 0.0221, 95% CI 0.007 to 0.093
as if separate: SE 0.0379, 95% CI -0.024 to 0.124
exact McNemar p = 0.041</code></pre></div>

  <p>Download the scripts: <a href="/machine-learning/model-comparison/paired-comparison/compare.R" download>compare.R</a> and <a href="/machine-learning/model-comparison/paired-comparison/compare.py" download>compare.py</a>.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) Interactive lab</h2>
  </div>

  <p>Here you know the truth: model B is better by the number of points that you enter. The lab draws test sets and counts how often each formula finds a difference, that is, how often its 95% interval does not contain 0. “Disagreement” is the share of cases in which exactly one model is right.</p>

  <div class="card" id="esa-mdiff-lab" aria-labelledby="esa-mdiff-title" style="min-width:0;overflow-wrap:anywhere">
    <h3 id="esa-mdiff-title">Paired or separate?</h3>
    <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
      <label style="flex:1 1 130px">Test cases
        <input id="esa-mdiff-n" type="number" min="50" max="2000" step="1" value="200" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">Accuracy of A (%)
        <input id="esa-mdiff-acc" type="number" min="50" max="99" step="any" value="80" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">B minus A (points)
        <input id="esa-mdiff-diff" type="number" min="0" max="20" step="any" value="5" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">Disagreement (%)
        <input id="esa-mdiff-dis" type="number" min="1" max="50" step="any" value="11" style="display:block;width:100%;max-width:130px"></label>
      <label style="flex:1 1 130px">Seed
        <input id="esa-mdiff-seed" type="number" min="1" max="999999" step="1" value="153" style="display:block;width:100%;max-width:130px"></label>
      <button type="button" class="btn" id="esa-mdiff-new">New test sets</button>
      <button type="button" class="btn btn-outline" id="esa-mdiff-reset">Reset</button>
    </div>
    <p id="esa-mdiff-status" role="status" aria-live="polite"></p>
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>4,000 simulated test sets: how often a difference is found, and the mean half-width of the interval</caption>
      <thead><tr><th scope="col">Method</th><th scope="col">Found</th><th scope="col">± points</th></tr></thead>
      <tbody id="esa-mdiff-table"></tbody>
    </table>
    <figure style="margin:0;max-width:420px">
      <svg id="esa-mdiff-chart" viewBox="0 0 360 70" role="img" aria-label="Share of test sets in which a difference is found" style="width:100%;height:auto"></svg>
      <figcaption>Bars in the order of the table. The full length is 100%.</figcaption>
    </figure>
    <p><strong>Try this:</strong></p>
    <ul class="bullets">
      <li>Start with the default values. The paired comparison finds the difference in 60.8% of the test sets, the other formula in 15.0%. The half-widths are 4.5 and 7.4 points.</li>
      <li>Set the difference to 0. Now every finding is a false alarm: 5.3% for the pairs, close to the promised 5%, and 0.0% for the other formula. It is not careful here, it is blind.</li>
      <li>Reset and set the disagreement to 30. Two models that make their errors independently would disagree about as often (29%). The pairing no longer helps: 25.4% and 25.9%.</li>
      <li>Reset and set the test cases to 350. The paired comparison now finds the difference in 82.2% of the test sets.</li>
    </ul>
  </div>
  <script src="/js/model-difference-lab.js" defer></script>

  <p>How many test cases do you need? For a power of 80% at the 5% level, a difference of 5 points with 11% disagreement needs about 343 cases in a paired comparison. Two separate test sets would need about 903 cases each.</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) Numerical outcomes and cross-validation</h2>
  </div>

  <p>For numerical predictions the idea is the same. Compute the loss of both models for every case, for example the squared error, take the difference case by case, and use the mean and the standard error of these differences.</p>

  <p>With cross-validation, use the same folds for both models. But do not trust a simple t test of the fold differences. The training sets of different folds overlap, so the folds are not independent. Dietterich (1998) found that such a test on 10-fold cross-validation gives somewhat too many false alarms, and that the same test on repeated random splits gives far too many. Nadeau and Bengio (2003) study corrections of the variance.</p>

  <p>The methods for one test set compare two <em>fitted</em> models. They do not show what would happen if both were trained again on other data. And they assume independent cases. If a patient appears several times, compare the models patient by patient.</p>

  <div class="card"><strong>Report:</strong> the number of test cases, the four counts or the share of disagreements, the difference with a paired interval, and whether the test set was used before.</div>

</section>

<section class="section">
  <div class="section-head">
    <h2>References</h2>
  </div>

  <ul class="bullets">
    <li><span dir="ltr">Dietterich TG (1998). Approximate statistical tests for comparing supervised classification learning algorithms. <em>Neural Computation</em> 10(7), 1895–1923.</span></li>
    <li><span dir="ltr">Nadeau C, Bengio Y (2003). Inference for the generalization error. <em>Machine Learning</em> 52(3), 239–281.</span></li>
  </ul>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Outcome of this lesson</h2>
      <ul class="bullets">
        <li>Build the table of agreements and disagreements</li>
        <li>Compute a paired interval for a difference in accuracy</li>
        <li>Explain why separate intervals mislead</li>
        <li>Judge comparisons made with cross-validation</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section-slim">
  <div class="callout">
    <div class="callout-copy">
      <h2>Next</h2>
      <div class="pill-row" style="margin-top:1rem;">
        <a class="btn" href="/machine-learning/model-comparison/fair-comparison/">Lesson 3: Fair Comparisons and the One-Standard-Error Rule</a>
      </div>
    </div>
    <div class="callout-side">
      <div class="mini">
        <div class="mini-title">Previous</div>
        <div class="mini-body"><a href="/machine-learning/model-comparison/baselines/">Lesson 1: Baselines: Better Than What?</a></div>
      </div>
    </div>
  </div>
</section>

<script src="/js/code-lab.js" defer></script>
