---
layout: default
title: Underpowered Studies
description: Learn what underpowered studies are, why they are problematic, and how insufficient power can lead to unreliable scientific conclusions.
permalink: /inference/power-sample-size/underpowered-studies/
sidebar: false
learning_resource: true
translation_pair: underpowered-studies
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {

  const KEY =
    "esa_continue_inference_power_sample_size_lesson_v0";

  try {
    localStorage.setItem(KEY, JSON.stringify({
    url: "/inference/power-sample-size/underpowered-studies/",
    label: "The Risk of Underpowered Studies",
    ts: Date.now()
    }));
  } catch (_) {
    // Progress is optional if browser storage is denied or unavailable.
  }

})();
</script>

<!-- HERO -->

<section class="hero hero-section">

  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Inference</span>
      <span class="badge">Block 5</span>
      <span class="badge">Power & Sample Size</span>
      <span class="badge">Study Quality</span>
    </div>

    <h1>Underpowered Studies</h1>
{% include lab-noscript.html %}
    <p><a href="/ar/inference/power-sample-size/underpowered-studies/" lang="ar" dir="rtl" hreflang="ar">النسخة العربية: الدراسات منخفضة القوة</a></p>

    <p class="lead">
      A study can be carefully carried out and correctly analyzed, and its design can still leave the research question unanswered.
    </p>

    <p class="lead">
      One of the most common reasons is insufficient statistical power.
    </p>

    <div class="hero-actions">

      <a class="btn"
         href="/inference/power-sample-size/precision-vs-detectability/">
         ← Previous Lesson
      </a>

      <a class="btn btn-outline"
         href="/inference/power-sample-size/software-and-power-analysis/">
         Next: Software and Power Analysis →
      </a>

    </div>

  </div>

</section>

<!-- LESSON -->

<section>

  <div class="content-narrow">

    <h2>What Does Underpowered Mean?</h2>

    <p>
      A study is underpowered when it has a low probability of detecting a meaningful effect that truly exists.
    </p>

    <p>
      In other words:
    </p>

    <div class="example-box">

      <p>
        The study is too weak to reliably answer its research question.
      </p>
    </div>

    <p>
      Even genuine effects may go unnoticed.
    </p>

    <h2>Review: Statistical Power</h2>

    <p>
      Recall that power is:
    </p>

    
    \[
    \text{Power}=P(\text{reject }H_0\mid H_0\text{ false; specified alternative})=1-\beta
    \]


    <p>
      where:
    </p>

    <ul class="bullets">

      <li>β is the probability of a Type II error</li>

      <li>Power is the probability of detecting a true effect</li>

    </ul>

    <p>
      Low power means a larger chance of missing real effects.
    </p>

    <h2>What Counts as Low Power?</h2>

    <p>
      There is no universal threshold, but many fields consider:
    </p>

    <div class="table-wrap">

      <table>
        <caption>Common reading of power values</caption>

        <thead>
          <tr>
            <th scope="col">Power</th>
            <th scope="col">Typical Interpretation</th>
          </tr>
        </thead>

        <tbody>

          <tr>
            <td>0.50</td>
            <td>Very low</td>
          </tr>

          <tr>
            <td>0.60</td>
            <td>Low</td>
          </tr>

          <tr>
            <td>0.80</td>
            <td>Common target</td>
          </tr>

          <tr>
            <td>0.90</td>
            <td>Strong design</td>
          </tr>

        </tbody>

      </table>

    </div>

    <p>
      A study with 50% power for a specified effect misses an effect of exactly that size about half the time. Power is always tied to an assumed effect: the same study has lower power for smaller effects and higher power for larger ones.
    </p>

    <h2>The Most Obvious Consequence</h2>

    <p>
      Underpowered studies produce more:
    </p>

    <div class="example-box">

      <p>
        Type II Errors
      </p>
    </div>

    <p>
      Real effects may exist, but the study fails to detect them.
    </p>

    <h2>A Clinical Trial Example</h2>

    <p>
      Suppose a new treatment genuinely improves patient outcomes.
    </p>

    <p>
      A small study enrolls only a few participants.
    </p>

    <p>
      The resulting p-value is not statistically significant.
    </p>

    <p>
      Researchers may conclude:
    </p>

    <div class="example-box">

      <p>
        "The treatment does not work."
      </p>
    </div>

    <p>
      Yet the real problem may simply be insufficient power.
    </p>

    <h2>Absence of Evidence vs Evidence of Absence</h2>

    <div class="concept-box">

      <strong>Critical distinction:</strong>

      <p>
        Failing to find evidence of an effect is not the same as proving that no effect exists.
      </p>

    </div>

    <p>
      This distinction becomes especially important when studies are underpowered.
    </p>

    <h2>Low Power Creates Uncertainty</h2>

    <p>
      In low-power studies:
    </p>

    <ul class="bullets">

      <li>Confidence intervals tend to be wide</li>

      <li>Estimates are less stable</li>

      <li>Results vary substantially across samples</li>

      <li>Conclusions become less reliable</li>

    </ul>

    <h2>Small Samples Are a Common Cause</h2>

    <p>
      One of the most common reasons for low power is:
    </p>

    <div class="example-box">

      <p>
        Insufficient sample size
      </p>
    </div>

    <p>
      Small samples contain less information and produce larger standard errors.
    </p>

    <h2>The Signal-to-Noise Problem</h2>

    <p>
      Statistical inference often involves separating:
    </p>

    <ul class="bullets">

      <li>Signal (real effect)</li>

      <li>Noise (random variation)</li>

    </ul>

    <p>
      Underpowered studies struggle because the signal is difficult to distinguish from the noise.
    </p>

    <h2>Effect Size Matters Too</h2>

    <p>
      Studies can become underpowered even with moderate sample sizes if the target effect is very small.
    </p>

    <p>
      Smaller effects require more data to detect reliably.
    </p>

    <div class="concept-box">

      <strong>General rule:</strong>

      <p>
        The smaller the effect being studied, the larger the required sample size.
      </p>

    </div>

    <h2>The Replication Problem</h2>

    <p>
      Low-powered studies contribute to replication difficulties.
    </p>

    <p>
      Because estimates vary greatly from sample to sample:
    </p>

    <ul class="bullets">

      <li>One study may find significance</li>

      <li>A later study may not</li>

      <li>Results appear inconsistent</li>

    </ul>

    <p>
      This has been a major concern in many scientific fields.
    </p>

    <h2>Unstable Effect Estimates</h2>

    <p>
      Underpowered studies do not merely miss effects.
    </p>

    <p>
      They also tend to produce highly variable estimates.
    </p>

    <p>
      Observed effect sizes may fluctuate substantially across repeated samples.
    </p>

    <h2>Publication Bias and Power</h2>

    <p>
      Scientific journals often favor statistically significant results.
    </p>

    <p>
      In low-power environments:
    </p>

    <ul class="bullets">

      <li>Many studies fail to find significance</li>

      <li>Only a subset gets published</li>

      <li>Published effects may appear larger than reality</li>

    </ul>

    <p>
      This can distort the scientific literature.
    </p>

    <h2>Type S and Type M Errors</h2>

    <p>
      Gelman and Carlin (2014) proposed two questions to ask about any significant result, in addition to power:
    </p>

    <ul class="bullets">

      <li><strong>Type S (sign) error:</strong> the probability that a significant estimate has the wrong sign</li>

      <li><strong>Type M (magnitude) error:</strong> the exaggeration ratio, the expected absolute size of a significant estimate divided by the true effect</li>

    </ul>

    <p>
      Suppose the estimate is approximately normal with mean D (the true effect, D &gt; 0) and standard error s, and let \(\lambda=D/s\) and \(z=z_{1-\alpha/2}\). For a two-sided z test:
    </p>

    \[
    \text{Power}=\Phi(\lambda-z)+\Phi(-z-\lambda),\qquad
    \text{Type S}=\frac{\Phi(-z-\lambda)}{\text{Power}}
    \]

    \[
    \text{Exaggeration ratio}=\frac{\lambda\,[\Phi(\lambda-z)-\Phi(-z-\lambda)]+\phi(z-\lambda)+\phi(z+\lambda)}{\lambda\cdot\text{Power}}
    \]

    <p>
      Here Φ and φ are the standard normal distribution and density functions. When power is high, the exaggeration ratio is close to 1 and sign errors are negligible. When power is low, significant estimates are systematically too large, and for very low power some of them even point in the wrong direction.
    </p>

    <section class="concept-box" id="esa-tsm-lab" aria-labelledby="esa-tsm-heading" style="min-width:0;overflow-wrap:anywhere">
      <h2 id="esa-tsm-heading">Interactive Type S and Type M Error Explorer</h2>
      <p>Enter an assumed true effect D and the standard error s of its estimate. The explorer computes power, the Type S rate and the exaggeration ratio from the formulas above, then checks them with a seeded simulation of 20,000 studies.</p>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,150px),1fr));gap:12px">
        <label for="esa-tsm-d">True effect D<input id="esa-tsm-d" type="number" min="0.001" max="1000" step="0.1" value="1" style="width:100%"></label>
        <label for="esa-tsm-se">Standard error s<input id="esa-tsm-se" type="number" min="0.001" max="1000" step="0.1" value="1" style="width:100%"></label>
        <label for="esa-tsm-alpha">Significance level α (two-sided)<select id="esa-tsm-alpha" style="width:100%"><option value="0.01">0.01</option><option value="0.05" selected>0.05</option><option value="0.1">0.10</option></select></label>
        <label for="esa-tsm-seed">Simulation seed<input id="esa-tsm-seed" type="number" min="1" max="999999" step="1" value="2026" style="width:100%"></label>
      </div>
      <p id="esa-tsm-error" role="alert" hidden></p>
      <div id="esa-tsm-results" aria-live="polite">
        <p><strong>Formula:</strong> power = <output id="esa-tsm-power">—</output>; Type S rate = <output id="esa-tsm-types">—</output>; exaggeration ratio = <output id="esa-tsm-exag">—</output>.</p>
        <p><strong>Simulation (<output id="esa-tsm-nsim">—</output> studies):</strong> power = <output id="esa-tsm-simpower">—</output>; Type S rate = <output id="esa-tsm-simtypes">—</output>; exaggeration ratio = <output id="esa-tsm-simexag">—</output>.</p>
        <p id="esa-tsm-note"></p>
      </div>
      <svg id="esa-tsm-chart" viewBox="0 0 480 170" role="img" aria-label="Estimates from simulated studies" style="width:100%;height:auto"></svg>
      <button class="btn btn-outline" type="button" id="esa-tsm-reset">Reset example</button>
      <p>The default example has D/s = 1, which gives power 0.170. Significant estimates are then on average about 2.5 times the true effect, and roughly 1 in 110 of them has the wrong sign. The simulation agrees with the formulas up to Monte Carlo error (with 20,000 studies the standard error of the simulated power is at most 0.0036). The model assumes a normal estimate with a known standard error; with small samples and an estimated standard error the t distribution applies, and the numbers change slightly.</p>
    </section>
    <script defer src="/js/type-sm-error-lab.js"></script>

    <p>
      Reference: Gelman, A., &amp; Carlin, J. (2014). Beyond power calculations: Assessing Type S (sign) and Type M (magnitude) errors. <em>Perspectives on Psychological Science</em>, 9(6), 641–651.
    </p>

    <p>
      The closed form for the exaggeration ratio is also derived in: Lu, J., Qiu, Y., &amp; Deng, A. (2019). A note on Type S/M errors in hypothesis testing. <em>British Journal of Mathematical and Statistical Psychology</em>, 72(1), 1–17.
    </p>

    <h2>A Visual Intuition</h2>

    <p>
      Consider two studies of the same treatment. In both, the true standardized mean difference is d = 0.5, the outcome standard deviation is σ = 1, the groups are equal, and the test is two-sided at α = 0.05. The standard error of the estimated difference is \(\sqrt{2/n}\) with n per group.
    </p>

    <div class="table-wrap">
      <table>
        <caption>Same true effect (d = 0.5), different sample sizes (normal approximation with known σ)</caption>
        <thead>
          <tr>
            <th scope="col">n per group</th>
            <th scope="col">Standard error</th>
            <th scope="col">Power</th>
            <th scope="col">Smallest significant estimate</th>
            <th scope="col">Average significant estimate</th>
          </tr>
        </thead>
        <tbody>
          <tr><td>20</td><td>0.316</td><td>0.353</td><td>0.620</td><td>0.833 (1.67 × d)</td></tr>
          <tr><td>100</td><td>0.141</td><td>0.942</td><td>0.277</td><td>0.517 (1.03 × d)</td></tr>
        </tbody>
      </table>
    </div>

    <p>
      The larger study has a much greater chance of discovering the true effect: about 94% instead of about 35%. The exact two-sample t test gives almost the same powers (0.338 and 0.940). The small study has a second, less obvious problem. To be significant, its estimate must be at least 1.96 × 0.316 = 0.620 in absolute value, which is larger than the true effect of 0.5. So whenever the small study succeeds, it overstates the effect.
    </p>

    <h2>Why Researchers Perform Power Analysis</h2>

    <p>
      Power analysis is intended to prevent underpowered studies before data collection begins.
    </p>

    <p>
      Researchers estimate:
    </p>

    <ul class="bullets">

      <li>Target effect size</li>

      <li>Desired power</li>

      <li>Significance level</li>

      <li>Required sample size</li>

    </ul>

    <p>
      This planning step helps ensure that the study can answer its intended question.
    </p>

    <h2>Resource Constraints</h2>

    <p>
      Unfortunately, ideal sample sizes are not always feasible.
    </p>

    <p>
      Researchers may face:
    </p>

    <ul class="bullets">

      <li>Limited funding</li>

      <li>Limited participant availability</li>

      <li>Time restrictions</li>

      <li>Ethical constraints</li>

    </ul>

    <p>
      These limitations often create difficult design decisions.
    </p>

    <h2>Interpreting Non-Significant Results Carefully</h2>

    <p>
      When a study reports a non-significant result, it is useful to ask:
    </p>

    <div class="example-box">

      <p>
        Does the confidence interval still contain effects that would matter?
      </p>
    </div>

    <p>
      If it does, the study has not settled the question. If the interval excludes every effect that would matter, it is evidence against a meaningful effect.
    </p>

    <p>
      Power belongs to planning and is calculated for an effect chosen before the study. Power calculated from the observed effect (“observed power”) only repeats the p-value: in a two-sided z-test at α = 0.05, p = 0.05 always gives an observed power of about 50%.
    </p>

    <h2>Modern Reporting Practices</h2>

    <p>
      Increasingly, researchers report:
    </p>

    <ul class="bullets">

      <li>Power analyses</li>

      <li>Confidence intervals</li>

      <li>Effect sizes</li>

      <li>Sample-size justifications</li>

    </ul>

    <p>
      These details help readers evaluate the strength of the evidence.
    </p>

    <h2>The Bigger Picture</h2>

    <p>
      Statistical significance alone does not guarantee a useful study.
    </p>

    <p>
      A study must also have sufficient power to detect effects that matter.
    </p>

    <p>
      Underpowered studies can miss important discoveries, produce unstable results, and contribute to misleading scientific conclusions.
    </p>

    <div class="concept-box">

      <strong>Core message:</strong>

      <p>
        Underpowered studies have a low probability of detecting real effects. They increase the risk of Type II errors, produce less reliable estimates, and can lead researchers to overlook meaningful findings.
      </p>

    </div>

    <h2>Looking Ahead</h2>

    <p>
      Power analysis has become a standard component of modern statistical practice.
    </p>

    <p>
      Researchers routinely use software tools to estimate power, calculate required sample sizes, and evaluate alternative study designs.
    </p>

    <p>
      The next lesson introduces common software tools and practical workflows used for power analysis.
    </p>

    <!-- TAKEAWAYS -->

    <div class="summary-box">

      <h2>Lesson Takeaways</h2>

      <ul class="bullets">

        <li>Underpowered studies have a low probability of detecting real effects</li>

        <li>Low power increases the risk of Type II errors</li>

        <li>Non-significant results do not necessarily imply no effect exists</li>

        <li>Small sample sizes are a common cause of underpowered studies</li>

        <li>Smaller effects require larger samples to detect</li>

        <li>Low-powered studies often produce unstable estimates</li>

        <li>Significant results from low-powered studies tend to exaggerate the effect (Type M error) and can even have the wrong sign (Type S error)</li>

        <li>Underpowered research contributes to replication problems</li>

        <li>Power analysis helps prevent these issues during study planning</li>

      </ul>

    </div>

    <!-- NAVIGATION -->

    <div class="lesson-nav">

      <a class="btn btn-outline"
         href="/inference/power-sample-size/precision-vs-detectability/">
         ← Previous: Precision vs Detectability
      </a>

      <a class="btn"
         href="/inference/power-sample-size/software-and-power-analysis/">
         Next: Software and Power Analysis →
      </a>

    </div>

  </div>

</section>