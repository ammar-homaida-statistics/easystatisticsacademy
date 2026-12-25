---
layout: default
title: Experiments
seo_title: "Experiments in Statistics"
description: Learn how experiments support causal conclusions through control, treatments and random assignment, with a lab on chance imbalance between groups.
permalink: /foundations/experiments/
sidebar: false
learning_resource: true
translation_pair: fnd-experiments
---

<!-- HERO -->
<section class="hero hero-section">
  <div class="hero-card">

    <div class="badge-row">
      <span class="badge">Causation</span>
      <span class="badge">Control</span>
      <span class="badge">Randomization</span>
    </div>

    <h1>Experiments</h1>
    {% include lab-noscript.html %}

    <p><a href="/ar/foundations/experiments/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">
      Experiments support causal conclusions by controlling conditions and using random assignment.
    </p>

    <div class="hero-actions">
      <a class="btn" href="#content">Start lesson</a>
      <a class="btn btn-outline" href="/foundations/">Back to Foundations</a>
    </div>

  </div>
</section>

<!-- CONTENT -->
<section class="section" id="content">

  <!-- WHAT IS -->
  <div class="section-block">
    <h2>What Is an Experiment?</h2>

    <p>
      An experiment is a study where researchers actively control and manipulate variables.
    </p>

    <ul class="bullets">
      <li>Introduce a treatment</li>
      <li>Control conditions</li>
      <li>Observe outcomes</li>
    </ul>

    <p>
      Unlike observational studies, experiments involve intervention.
    </p>
  </div>

  <!-- KEY COMPONENTS -->
  <div class="section-block">
    <h2>Key Components</h2>

    <p><strong>1. Treatment</strong></p>
    <ul class="bullets">
      <li>The condition applied (e.g., drug, method, intervention)</li>
    </ul>

    <p><strong>2. Control Group</strong></p>
    <ul class="bullets">
      <li>Group that does not receive the treatment</li>
    </ul>

    <p><strong>3. Experimental Group</strong></p>
    <ul class="bullets">
      <li>Group that receives the treatment</li>
    </ul>

    <p><strong>4. Outcome Variable</strong></p>
    <ul class="bullets">
      <li>The result being measured</li>
    </ul>
  </div>

  <!-- RANDOM ASSIGNMENT -->
  <div class="section-block">
    <h2>Random Assignment (Critical)</h2>

    <p>
      Participants are randomly assigned to groups.
    </p>

    <ul class="bullets">
      <li>Prevents systematic differences in who gets the treatment</li>
      <li>Balances measured and hidden variables on average</li>
      <li>Leaves only chance differences between the groups before treatment</li>
    </ul>

    <p>
  This is what allows causal conclusions under proper experimental design.
</p>
  </div>

  <div class="section-block">
  <h2>Random Assignment vs Random Sampling</h2>

  <p>
    These are two different ideas:
  </p>

  <ul class="bullets">
    <li><strong>Random sampling:</strong> how participants are selected</li>
    <li><strong>Random assignment:</strong> how participants are placed into groups</li>
  </ul>

  <p>
    Random assignment enables causal conclusions.
    Random sampling enables generalization to a population.
  </p>
</div>

  <div class="section-block">
  <h2>Example</h2>

  <p>
    A new drug is tested using an experiment:
  </p>

  <ul class="bullets">
    <li>Participants are randomly assigned to two groups</li>
    <li>Group A → receives the drug</li>
    <li>Group B → receives a placebo</li>
  </ul>

  <p>
    Because assignment is random, the groups differ only by chance before the treatment.
  </p>

  <p>
    If the outcomes differ by more than chance would explain, we can attribute the difference to the treatment rather than other factors.
  </p>
</div>

<div class="section-block">
  <h2>Example: A/B Test</h2>

  <p>
    A company wants to test two versions of a website:
  </p>

  <ul class="bullets">
    <li>Group A → sees the original version</li>
    <li>Group B → sees a new design</li>
  </ul>

  <p>
    Users are randomly assigned to each version.
  </p>

  <p>
    The company compares outcomes such as:
  </p>

  <ul class="bullets">
    <li>Click rate</li>
    <li>Purchase rate</li>
  </ul>

  <p>
    Because assignment is random, a difference that is larger than chance would explain can be attributed to the design change.
  </p>
</div>

<img src="{{ '/foundations/images/experiment-random-assignment.png' | relative_url }}" width="800" height="500" 
     alt="Random assignment diagram" 
     style="margin-top:15px; max-width:100%; height:auto;">

     <p>
Participants are randomly assigned to groups, so the groups are comparable on average.
</p>

  <!-- LAB -->
  <div class="concept-box" id="esa-assign-lab" aria-labelledby="esa-assign-title" style="min-width:0;overflow-wrap:anywhere">
    <h2 id="esa-assign-title">Interactive Lab: Random Assignment or Own Choice?</h2>
    <p>A training program is tested. Half of the people already exercise regularly, and this habit alone adds 10 points to their score. The researcher does not know who has the habit.</p>
    <ul class="bullets">
      <li><strong>Random:</strong> chance puts half of the people into the program</li>
      <li><strong>Own choice:</strong> people with the habit join with probability 80%, the others with probability 20%</li>
    </ul>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:1rem">
    <label>Number of people (even)
    <input id="esa-assign-n" type="number" min="20" max="1000" step="2" value="40" style="display:block;width:100%"></label>
    <label>True effect of the program
    <input id="esa-assign-effect" type="number" min="-10" max="10" step="any" value="2" style="display:block;width:100%"></label>
    <label>Random seed
    <input id="esa-assign-seed" type="number" min="1" max="2147483646" step="1" value="134" style="display:block;width:100%"></label>
    </div>
    <p style="display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem">
    <button type="button" class="btn btn-outline" id="esa-assign-large">1000 people</button>
    <button type="button" class="btn btn-outline" id="esa-assign-new">New studies</button>
    <button type="button" class="btn btn-outline" id="esa-assign-reset">Reset</button>
    </p>
    <p id="esa-assign-status" role="status" aria-live="polite"></p>
    <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Results for the two designs">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
    <caption>Results for the two designs</caption>
    <thead><tr><th scope="col">Result</th><th scope="col">Random</th><th scope="col">Own choice</th></tr></thead>
    <tbody id="esa-assign-table"></tbody>
    </table>
    </div>
    <figure style="margin:0;max-width:460px">
    <svg id="esa-assign-chart" viewBox="0 0 360 224" role="img" aria-label="Estimates from 2000 studies per design" style="width:100%;height:auto"></svg>
    <figcaption>Estimated effects from 2000 studies per design. The dashed line marks the true effect.</figcaption>
    </figure>
    <p>With own choice, the program group contains 80% people with the habit and the other group 20%. This gap of 60 percentage points adds 0.6 × 10 = 6 points to the estimate, on average, and more people do not remove it. With random assignment the average error is zero, but a single small study can still be unbalanced by chance.</p>
  </div>
  <script src="/js/random-assignment-lab.js" defer></script>

  <!-- WHY CAUSATION -->
  <div class="section-block">
    <h2>Why Experiments Show Causation</h2>

    <ul class="bullets">
      <li>Control keeps the other conditions the same</li>
      <li>Randomization removes systematic confounding; chance imbalance remains and shrinks as the groups grow</li>
      <li>Comparison estimates the effect</li>
    </ul>

    <p>
  This is why well-designed experiments are considered the gold standard for causal inference.
</p>
  </div>

  <!-- LIMITATIONS -->
  <div class="section-block">
    <h2>Limitations</h2>

    <ul class="bullets">
      <li>May be expensive</li>
      <li>May be unethical (e.g., harmful exposure)</li>
      <li>Sometimes not feasible</li>
      <li>Results may not generalize beyond the study setting</li>
    </ul>
  </div>

  <div class="section-block">
  <h2>Internal vs External Validity</h2>

  <p>
    Well-run experiments are strong in <strong>internal validity</strong>
    (causal conclusions within the study).
  </p>

  <p>
    But they may be weaker in <strong>external validity</strong>
    (generalizing results to other populations or settings).
  </p>
</div>

  <!-- OBSERVATIONAL VS EXPERIMENT -->
  <div class="section-block">
  <h2>Observational vs Experimental</h2>

  <ul class="bullets">
    <li>Observational → identifies associations</li>
    <li>Experimental → allows causal inference under proper design</li>
  </ul>

  <p>
    The choice depends on feasibility, ethics, and research goals.
  </p>
</div>

  <!-- COMMON MISTAKE -->
  <div class="section-block">
    <h2>Common Mistake</h2>

    <p>
      Reading an association as causation without checking the study design.
    </p>

    <p>
      Many real-world claims are based only on observational data.
    </p>
  </div>

  <!-- BIG IDEA -->
  <div class="section-block">
    <h2>The Big Idea</h2>

    <p>
      Causal claims are strongest when the researcher decides, at random, who gets the treatment.
    </p>

    <p>
      Without that control, causal claims need stronger assumptions.
    </p>
  </div>

  <div class="section-block">
  <h2>Key Insight</h2>

  <p>
    Causation requires careful design, not just data.
  </p>

  <p>
    Without randomization, conclusions about cause and effect are more uncertain.
  </p>
</div>

  <!-- NEXT -->
  <div class="section-block">
    <h2>What Comes Next?</h2>

    <p>
      Experiments change what happens to people, so they need ethical rules. And even experiments are not perfect.
    </p>

    <p>
      Next, we study:
    </p>

    <ul class="bullets">
      <li>Ethical considerations in data collection</li>
      <li>Bias</li>
      <li>Systematic errors</li>
      <li>Why results can still be wrong</li>
    </ul>
  </div>

</section>

<!-- NAVIGATION -->
<section class="section section-slim">
  <div class="callout">

    <div class="callout-copy">
      <h2>Next steps</h2>

      <div class="hero-actions">

        <a class="btn btn-outline" href="/foundations/observational-studies/">
          ← Previous: Observational Studies
        </a>

        <a class="btn btn-outline" href="/foundations/">
          Foundations Home
        </a>

        <a class="btn" href="/foundations/ethical-considerations-in-data-collection/">
          Next: Ethics in Data Collection →
        </a>

      </div>

    </div>

  </div>
</section>
