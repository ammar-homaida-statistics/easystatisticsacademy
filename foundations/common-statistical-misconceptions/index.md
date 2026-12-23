---
layout: default
title: Common Statistical Misconceptions
description: A review of common statistical misconceptions, including misunderstandings about large samples, causation, software, and universal methods.
permalink: /foundations/common-statistical-misconceptions/
section: foundations
lesson_order: 32
learning_resource: true
translation_pair: fnd-common-misconceptions
---

<meta name="esa-section" content="foundations">
<meta name="esa-lesson-title" content="Common Statistical Misconceptions">
<meta name="esa-lesson-url" content="/foundations/common-statistical-misconceptions/">

<a class="btn btn-primary" href="/foundations/why-probability-is-needed/">
  Previous: Why Probability Is Needed
</a>

<section class="hero hero-lesson">
  <div class="hero-card">
    <h1>Common Statistical Mis<wbr>conceptions</h1>

    <p><a href="/ar/foundations/common-statistical-misconceptions/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">
      Many errors in statistical reasoning are not technical,
      but conceptual.
      This lesson identifies common misconceptions
      and replaces them with correct principles.
    </p>

    <p class="muted-mini">
      Section: <strong>Statistics Foundations</strong> • Lesson 32
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>What you will learn</h2>

    <ul class="bullets">
      <li>Why large samples do not guarantee correctness.</li>
      <li>Why correlation does not imply causation.</li>
      <li>Why software does not ensure valid conclusions.</li>
      <li>Why statistical methods must match the data.</li>
    </ul>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Why this topic matters</h2>

    <p>
      Statistical results are often accepted
      without questioning how they were produced.
    </p>

    <p>
      Misconceptions lead to overconfidence,
      misuse of methods, and incorrect conclusions.
    </p>

    <p>
      Correcting these misunderstandings
      is essential for reliable reasoning.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>“Large samples guarantee truth”</h2>

    <p>
      Larger samples reduce random variability,
      but they do not remove bias.
    </p>

    <p>
      If the data are systematically flawed,
      a larger sample only makes us more certain of a wrong value.
    </p>

    <p style="font-weight:600;">
      Large samples improve precision, not validity.
    </p>

    <h3>Real example: 2.4 million ballots and the wrong winner</h3>

    <p>Before the 1936 US presidential election, the magazine <em>Literary Digest</em> mailed about 10 million ballots. About 2.4 million came back: 1,293,669 for Landon and 972,897 for Roosevelt. Of these two, Landon had 57%. Roosevelt won the election with about 61% of the vote.</p>

    <p>A random sample of that size would have a margin of error of about 0.07 percentage points. The real error was far larger, because the people on the mailing list and the people who chose to reply both differed from the electorate (Squire, 1988; Lohr and Brick, 2017).</p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>“Correlation implies causation”</h2>

    <p>
      Correlation describes association,
      not cause-and-effect relationships.
    </p>

    <p>
      Observed relationships may be driven
      by confounding variables or coincidence.
    </p>

    <p style="font-weight:600;">
      Association alone is not sufficient evidence of causation.
    </p>

    <h3>Real example: hormone therapy and heart disease</h3>

    <p>Observational studies had suggested that women who used hormone therapy after menopause had 40% to 50% less coronary heart disease. In 2002 a randomized trial of estrogen plus progestin with 16,608 women found the opposite direction: a hazard ratio of 1.29, with a 95% confidence interval from 1.02 to 1.63.</p>

    <p>In the observational studies, women chose the therapy themselves, so users and non-users could differ in health, income and habits. Random assignment removes such differences on average. The example is about study design. It is not treatment advice.</p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>“Software gives correct answers”</h2>

    <p>
      Statistical software executes computations
      based on inputs and assumptions.
    </p>

    <p>
      Incorrect data, wrong models, or invalid assumptions
      still produce numerical results.
    </p>

    <p style="font-weight:600;">
      Software computes results.  
      It does not verify their validity.
    </p>

    <h3>Real example: a spreadsheet that averaged the wrong rows</h3>

    <p>A widely cited 2010 economics paper reported average growth of −0.1% for countries with public debt above 90% of national income. When other researchers repeated the calculation, they found 2.2%. A spreadsheet formula had left out some countries, some available data had been excluded, and the averages had been weighted in an unusual way (Herndon, Ash and Pollin, 2014).</p>

    <p>The spreadsheet gave no warning. Every formula ran exactly as it was written.</p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>“One method fits all data”</h2>

    <p>
      Statistical methods are designed
      for specific types of data and questions.
    </p>

    <p>
      Applying a method without considering context
      can lead to misleading conclusions.
    </p>

    <p style="font-weight:600;">
      Method choice must match the data and the goal.
    </p>

    <h3>Classic example: four data sets, one summary</h3>

    <p>Anscombe (1973) built four data sets of 11 points. In all four, the mean of x is 9.0, the mean of y is 7.50, the correlation is 0.82 and the fitted line is y = 3.0 + 0.5x. The plots are completely different.</p>

    <div class="table-wrap" tabindex="0" role="region" aria-label="What a plot shows for each of the four Anscombe data sets">
      <table style="display:table;min-width:0;white-space:normal">
        <caption>Same numbers, different data</caption>
        <thead><tr><th scope="col">Data set</th><th scope="col">What the plot shows</th><th scope="col">Is a straight line suitable?</th></tr></thead>
        <tbody>
          <tr><td>1</td><td>Points scattered around a line</td><td>Yes</td></tr>
          <tr><td>2</td><td>A smooth curve</td><td>No</td></tr>
          <tr><td>3</td><td>A line with one outlier</td><td>Only after checking the outlier</td></tr>
          <tr><td>4</td><td>One point alone determines the slope</td><td>No</td></tr>
        </tbody>
      </table>
    </div>

    <p>A correlation coefficient cannot tell these cases apart. A plot can.</p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>A unifying principle</h2>

    <p>
      These misconceptions share a common pattern:
      they replace reasoning with shortcuts.
    </p>

    <p>
      Statistical thinking requires understanding
      data, assumptions, and limitations.
    </p>

    <p style="font-weight:600;">
      There are no universal shortcuts in statistics.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>References</h2>

    <ul class="bullets">
      <li>Anscombe, F. J. (1973). Graphs in statistical analysis. <em>The American Statistician</em>, 27(1), 17–21.</li>
      <li>Herndon, T., Ash, M., &amp; Pollin, R. (2014). Does high public debt consistently stifle economic growth? A critique of Reinhart and Rogoff. <em>Cambridge Journal of Economics</em>, 38(2), 257–279.</li>
      <li>Lohr, S. L., &amp; Brick, J. M. (2017). Roosevelt predicted to win: Revisiting the 1936 Literary Digest poll. <em>Statistics, Politics and Policy</em>, 8(1), 65–84.</li>
      <li>Squire, P. (1988). Why the 1936 Literary Digest poll failed. <em>Public Opinion Quarterly</em>, 52(1), 125–133.</li>
      <li>Writing Group for the Women’s Health Initiative Investigators (2002). Risks and benefits of estrogen plus progestin in healthy postmenopausal women. <em>JAMA</em>, 288(3), 321–333.</li>
    </ul>
  </div>
</section>



<section class="section section-soft">
  <div class="content-narrow">
    <h2>Key idea to remember</h2>

    <p>
      Misconceptions create false confidence.
      Good statistical reasoning requires questioning results,
      not just computing them.
    </p>
  </div>
</section>



<section class="section section-next">
  <div class="content-narrow">
    <h2>Simple summary</h2>

    <p>
      Large samples, correlations, software, and standard methods
      can all be misused.
      Correct interpretation depends on understanding their limits.
    </p>
  </div>
</section>



<section class="section section-next">
  <div class="content-narrow">
    <h2>What comes next</h2>

    <p>
      The next lesson explains <strong>why statistical literacy matters</strong>,
      and how these concepts affect decisions in science,
      policy, business, and modern AI systems.
    </p>

    <a class="btn btn-primary" href="/foundations/why-statistical-literacy-matters/">
      Next: Why Statistical Literacy Matters
    </a>
  </div>
</section>

<script>
  try {
    localStorage.setItem("esa:lastLesson", window.location.pathname);
  } catch (e) {}
</script>
