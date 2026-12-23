---
layout: default
title: Random Error vs Systematic Error
description: Understanding the difference between random error and systematic error, noise versus bias, and why increasing sample size affects them differently.
permalink: /foundations/random-error-vs-systematic-error/
section: foundations
lesson_order: 26
learning_resource: true
translation_pair: fnd-random-vs-systematic-error
---

<meta name="esa-section" content="foundations">
<meta name="esa-lesson-title" content="Random Error vs Systematic Error">
<meta name="esa-lesson-url" content="/foundations/random-error-vs-systematic-error/">

<a class="btn btn-primary" href="/foundations/bias/">
  Previous: Bias
</a>

<section class="hero hero-lesson">
  <div class="hero-card">
    <h1>Random Error vs Systematic Error</h1>
{% include lab-noscript.html %}
    <p><a href="/ar/foundations/random-error-vs-systematic-error/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">
      Not all error behaves the same way.
      Some error creates variability.
      Other error creates consistent distortion.
      Understanding this difference is essential for interpreting data correctly.
    </p>

    <p class="muted-mini">
      Section: <strong>Statistics Foundations</strong> • Lesson 26
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>What you will learn</h2>

    <ul class="bullets">
      <li>The difference between random error and systematic error.</li>
      <li>How noise differs from bias.</li>
      <li>Why increasing sample size reduces random error.</li>
      <li>Why systematic error persists regardless of sample size.</li>
    </ul>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Why this topic matters</h2>

    <p>
      Many data problems are described simply as “error,”
      but different types of error behave in fundamentally different ways.
    </p>

    <p>
      Confusing these types leads to incorrect conclusions,
      especially when interpreting large datasets.
    </p>

    <p>
      Understanding this distinction is essential
      for evaluating reliability and accuracy.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Random error</h2>

    <p>
      Random error refers to unpredictable variation
      that changes from observation to observation.
    </p>

    <p>
      It arises from natural variability,
      measurement imprecision, and chance.
    </p>

    <p>
      Random error produces <strong>noise</strong>—
      variation without a consistent direction.
    </p>

    <p>
      When many independent observations are averaged, random errors largely cancel out.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Systematic error</h2>

    <p>
      Systematic error consistently shifts results
      in a particular direction.
    </p>

    <p>
      It arises from bias in sampling,
      measurement, or study design.
    </p>

    <p>
      Systematic error produces <strong>bias</strong>—
      directional distortion away from the truth.
    </p>

    <p>
      Unlike random error, it does not cancel out.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Noise vs bias</h2>

    <ul class="bullets">
      <li><strong>Noise (random error):</strong> variability without direction</li>
      <li><strong>Bias (systematic error):</strong> consistent shift in one direction</li>
    </ul>

    <p>
      Both affect results,
      but they affect them in fundamentally different ways.
    </p>

    <p style="font-weight:600;">
      Noise makes results unstable.<br>
      Bias makes results wrong.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Accuracy vs precision</h2>

    <p>
      Random error and systematic error relate closely
      to three important ideas:
    </p>

    <ul class="bullets">
      <li><strong>Precision:</strong> how consistent results are</li>
      <li><strong>Trueness:</strong> how close the long-run average of the results is to the truth</li>
      <li><strong>Accuracy:</strong> how close the results are to the truth overall</li>
    </ul>

    <p>
      Random error reduces precision.
      Systematic error reduces trueness.
      Accuracy needs both, so each kind of error reduces it.
    </p>

    <figure style="margin:1rem 0;max-width:420px">
      <svg viewBox="0 0 280 300" role="img" aria-labelledby="esa-target-title" style="width:100%;height:auto;display:block">
        <title id="esa-target-title">Four targets: small or large bias combined with small or large noise</title>
        <g><circle cx="70" cy="66" r="56" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="70" cy="66" r="37" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="70" cy="66" r="18" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="70" cy="66" r="3" fill="#15803d"/><circle cx="66" cy="60" r="3.6" fill="#2563eb"/><circle cx="75" cy="63" r="3.6" fill="#2563eb"/><circle cx="70" cy="72" r="3.6" fill="#2563eb"/><circle cx="63" cy="69" r="3.6" fill="#2563eb"/><circle cx="77" cy="71" r="3.6" fill="#2563eb"/><circle cx="72" cy="57" r="3.6" fill="#2563eb"/></g>
        <g><circle cx="210" cy="66" r="56" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="210" cy="66" r="37" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="210" cy="66" r="18" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="210" cy="66" r="3" fill="#15803d"/><circle cx="176" cy="46" r="3.6" fill="#2563eb"/><circle cx="240" cy="38" r="3.6" fill="#2563eb"/><circle cx="188" cy="98" r="3.6" fill="#2563eb"/><circle cx="248" cy="84" r="3.6" fill="#2563eb"/><circle cx="214" cy="24" r="3.6" fill="#2563eb"/><circle cx="194" cy="106" r="3.6" fill="#2563eb"/></g>
        <g><circle cx="70" cy="214" r="56" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="70" cy="214" r="37" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="70" cy="214" r="18" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="70" cy="214" r="3" fill="#15803d"/><circle cx="96" cy="182" r="3.6" fill="#2563eb"/><circle cx="105" cy="185" r="3.6" fill="#2563eb"/><circle cx="100" cy="194" r="3.6" fill="#2563eb"/><circle cx="93" cy="191" r="3.6" fill="#2563eb"/><circle cx="107" cy="193" r="3.6" fill="#2563eb"/><circle cx="102" cy="179" r="3.6" fill="#2563eb"/></g>
        <g><circle cx="210" cy="214" r="56" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="210" cy="214" r="37" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="210" cy="214" r="18" fill="none" stroke="currentColor" stroke-opacity=".45"/><circle cx="210" cy="214" r="3" fill="#15803d"/><circle cx="210" cy="166" r="3.6" fill="#2563eb"/><circle cx="254" cy="180" r="3.6" fill="#2563eb"/><circle cx="222" cy="216" r="3.6" fill="#2563eb"/><circle cx="260" cy="216" r="3.6" fill="#2563eb"/><circle cx="232" cy="194" r="3.6" fill="#2563eb"/><circle cx="244" cy="160" r="3.6" fill="#2563eb"/></g>
        <g font-size="12" fill="currentColor" text-anchor="middle"><text x="70" y="142">A</text><text x="210" y="142">B</text><text x="70" y="290">C</text><text x="210" y="290">D</text></g>
      </svg>
      <figcaption>The green center is the truth. A: precise and true. B: true on average, but not precise. C: precise, but biased. D: neither.</figcaption>
    </figure>

    <p>
      A result can be very precise but still inaccurate
      if it is biased.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Why sample size helps only one</h2>

    <p>
      Increasing sample size reduces random error
      by averaging out fluctuations.
    </p>

    <p>
      This makes results more stable and precise.
    </p>

    <p>
      However, systematic error remains unchanged.
    </p>

    <p style="font-weight:600;">
      More data can make a biased result
      more confidently wrong.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>See it: more data against bias and noise</h2>

    <p>
      The true weight of an object is 70 kg. Each study averages n readings of the same scale. Every reading contains the same bias and its own random noise.
      The explorer repeats the study 40 times.
    </p>

    <div class="concept-box" id="esa-error-lab" aria-labelledby="esa-error-title" style="min-width:0;overflow-wrap:anywhere">
      <h3 id="esa-error-title">Interactive Explorer: Bias, Noise and Sample Size</h3>
      <div style="display:flex;flex-wrap:wrap;gap:1rem;align-items:end">
        <label style="flex:1 1 110px">Bias (kg)
          <input id="esa-error-bias" type="number" min="-5" max="5" step="0.5" value="1" style="display:block;width:100%;max-width:120px"></label>
        <label style="flex:1 1 110px">Noise SD (kg)
          <input id="esa-error-sigma" type="number" min="0" max="5" step="0.5" value="2" style="display:block;width:100%;max-width:120px"></label>
        <label style="flex:1 1 110px">Readings n
          <input id="esa-error-n" type="number" min="1" max="1000" step="1" value="4" style="display:block;width:100%;max-width:120px"></label>
        <label style="flex:1 1 110px">Seed
          <input id="esa-error-seed" type="number" min="1" max="999999" step="1" value="126" style="display:block;width:100%;max-width:120px"></label>
        <button type="button" class="btn" id="esa-error-more">4 × more readings</button>
        <button type="button" class="btn btn-outline" id="esa-error-new">New studies</button>
        <button type="button" class="btn btn-outline" id="esa-error-reset">Reset</button>
      </div>
      <p id="esa-error-status" role="status" aria-live="polite"></p>
      <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Systematic, random and total error in theory and in 40 studies">
        <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
          <caption>Error of the average, in kg</caption>
          <thead><tr><th scope="col">Error</th><th scope="col">Theory</th><th scope="col">40 studies</th></tr></thead>
          <tbody id="esa-error-table"></tbody>
        </table>
      </div>
      <figure style="margin:0;max-width:420px">
        <svg id="esa-error-chart" viewBox="0 0 360 150" role="img" aria-label="Averages of 40 repeated studies around the true value 70" style="width:100%;height:auto"></svg>
        <figcaption>Each dot is the average of one study. Solid green line: the true value. Dashed orange line: the average of all 40 studies.</figcaption>
      </figure>
      <p><strong>Try this:</strong></p>
      <ul class="bullets">
        <li>Press the first button three times. The dots move together, but around 71, not around 70.</li>
        <li>Set the bias to 0 and repeat. Now the dots gather around the truth.</li>
        <li>Set the bias to 1, the noise to 2 and n to 1000. The random error is only 0.06, and the total error is still 1.00.</li>
      </ul>
    </div>
    <script src="/js/error-types-lab.js" defer></script>

    <p>
      For an average of n independent readings, the pieces combine like this:
    </p>

    <p>
      total error (RMSE) = √(bias² + σ² / n)
    </p>

    <p>
      With bias 1, σ = 2 and n = 4 this is √(1 + 1) = 1.41. With n = 400 it is √(1 + 0.01) = 1.00. The bias sets a floor that no sample size can break.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Conceptual example</h2>

    <p>
      Imagine measuring weight with a scale:
    </p>

    <ul class="bullets">
      <li>A slightly imprecise scale produces random variation.</li>
      <li>A miscalibrated scale produces systematic error.</li>
    </ul>

    <p>
      Averaging repeated measurements reduces random variation,
      but does not fix miscalibration.
      To find a systematic error, compare the scale with a known reference weight.
    </p>
  </div>
</section>



<section class="section section-soft">
  <div class="content-narrow">
    <h2>Key idea to remember</h2>

    <p>
      More data reduce noise.
      They do not remove bias.
    </p>
  </div>
</section>



<section class="section section-next">
  <div class="content-narrow">
    <h2>Simple summary</h2>

    <p>
      Random error creates variability and decreases with larger samples.
      Systematic error creates bias and remains regardless of sample size.
      Both must be understood to interpret data correctly.
    </p>
  </div>
</section>



<section class="section section-next">
  <div class="content-narrow">
    <h2>What comes next</h2>

    <p>
      The next lesson introduces <strong>missing data</strong>,
      explaining why data are missing, why ignoring missingness is dangerous,
      and why simple fixes often fail.
    </p>

    <a class="btn btn-primary" href="/foundations/missing-data/">
      Next: Missing Data
    </a>
  </div>
</section>

<script>
  try {
    localStorage.setItem("esa:lastLesson", window.location.pathname);
  } catch (e) {}
</script>
