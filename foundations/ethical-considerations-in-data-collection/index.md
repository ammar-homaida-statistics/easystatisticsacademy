---
layout: default
title: Ethical Considerations in Data Collection
description: Understanding consent, privacy, data misuse, and why ethics is a fundamental part of statistical reasoning.
permalink: /foundations/ethical-considerations-in-data-collection/
section: foundations
lesson_order: 24
learning_resource: true
translation_pair: fnd-ethics-data-collection
---

<meta name="esa-section" content="foundations">
<meta name="esa-lesson-title" content="Ethical Considerations in Data Collection">
<meta name="esa-lesson-url" content="/foundations/ethical-considerations-in-data-collection/">

<a class="btn btn-primary" href="/foundations/experiments/">
  Previous: Experiments
</a>

<section class="hero hero-lesson">
  <div class="hero-card">
    <h1>Ethical Consider<wbr>ations in Data Collection</h1>

    <p><a href="/ar/foundations/ethical-considerations-in-data-collection/" lang="ar" dir="rtl" hreflang="ar">اقرأ هذا الدرس بالعربية</a></p>

    <p class="lead">
      Statistics is not only about correct calculations.
      It is also about responsible data collection and use.
      Ethical decisions shape what data mean and how they affect people.
    </p>

    <p class="muted-mini">
      Section: <strong>Statistics Foundations</strong> • Lesson 24
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>What you will learn</h2>

    <ul class="bullets">
      <li>Why ethics is part of statistical reasoning.</li>
      <li>What informed consent means in practice.</li>
      <li>How privacy differs from anonymity.</li>
      <li>How data misuse creates real-world harm.</li>
    </ul>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Why this topic matters</h2>

    <p>
      Data are not abstract objects.
      They are collected from people, systems, and real environments.
    </p>

    <p>
      Decisions about how data are collected
      can affect individuals, groups, and entire populations.
    </p>

    <p>
      Ethical failures can produce harm
      even when statistical methods are technically correct.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Informed consent</h2>

    <p>
      Informed consent means that participants understand:
    </p>

    <ul class="bullets">
      <li>What data are being collected</li>
      <li>Why they are being collected</li>
      <li>How the data will be used</li>
      <li>What risks they face, and that they may refuse or withdraw without penalty</li>
    </ul>

    <p>
      Consent must be voluntary and based on clear information,
      not hidden terms or vague explanations.
    </p>

    <p>
      When participants lack real choice or understanding,
      consent becomes questionable.
    </p>

    <h3>Real case: the Untreated Syphilis Study at Tuskegee</h3>
    <p>
      From 1932 to 1972 the US Public Health Service observed 600 Black men, 399 with syphilis and 201 without.
      Their informed consent was not collected, and they were told that they were being treated for “bad blood”.
      Penicillin was the treatment of choice by 1943, but the men were not offered it.
    </p>
    <p>
      A review panel called the study “ethically unjustified”. It led to major changes in research rules.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Privacy and anonymity</h2>

    <p>
      <strong>Privacy</strong> concerns how personal information is protected.
    </p>

    <p>
      <strong>Anonymity</strong> means that individuals cannot be identified
      from the data.
    </p>

    <p>
      These are not the same.
      Removing names makes data de-identified. It does not guarantee anonymity.
    </p>

    <p>
      Combining datasets or using additional information
      can sometimes reveal identities indirectly.
    </p>

    <h3>Worked example: no name needed</h3>
    <p>
      A company of 60 people publishes an “anonymous” salary table with department, sex and age group.
      Of the 60, 8 work in finance, 3 of these are women, and 1 of the women is over 60.
      Anyone who knows these three facts about her can read her salary.
    </p>
    <p>
      Each attribute alone describes many people. Together they describe one: 60 → 8 → 3 → 1.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Data misuse</h2>

    <p>
      Data misuse occurs when data are used in ways
      that participants did not expect or agree to.
    </p>

    <p>
      Examples include:
    </p>

    <ul class="bullets">
      <li>Using data for purposes unrelated to the original study</li>
      <li>Sharing data without permission</li>
      <li>Producing misleading or exaggerated conclusions</li>
      <li>Building systems that disadvantage certain groups</li>
    </ul>

    <p>
      Ethical responsibility continues after data are collected.
    </p>

    <h3>Real case: the wrong target variable</h3>
    <p>
      A widely used US algorithm selected patients for extra medical help. It predicted health care costs, not illness.
      Less money was spent on Black patients with the same needs, so at the same risk score they were sicker than White patients.
      Correcting this would raise the share of Black patients among those who get extra help from 17.7% to 46.5% (Obermeyer and others, 2019).
    </p>
    <p>
      The predictions of cost were not the problem. The choice of what to measure was.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>The illusion of “safe data”</h2>

    <p>
      It is often assumed that removing names or identifiers
      makes data safe.
    </p>

    <p>
      In reality, data can often be re-identified
      when combined with other sources.
    </p>

    <h3>Real case: movie ratings</h3>
    <p>
      For a prediction contest, Netflix released movie ratings of about 500,000 subscribers without names.
      Two researchers compared them with public ratings on another website and identified the records of known users.
      The records could suggest sensitive facts, such as political views (Narayanan and Shmatikov, 2008).
    </p>

    <p>
      Ethical data handling requires thinking beyond
      simple technical fixes.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Why ethics is a statistical issue</h2>

    <p>
      Statistical decisions affect what data are collected,
      how variables are defined, and how results are reported.
    </p>

    <p>
      Ethics is not separate from statistics.
      It shapes study design, interpretation, and conclusions.
    </p>

    <p>
      Responsible statistical practice requires both
      technical accuracy and ethical judgment.
    </p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>Questions to answer before collecting data</h2>

    <ul class="bullets">
      <li><strong>Need:</strong> is every variable necessary for the question?</li>
      <li><strong>Consent:</strong> do people understand the study, and can they refuse?</li>
      <li><strong>Risk:</strong> who could be harmed if the data were leaked or combined with other data?</li>
      <li><strong>Small groups:</strong> does any table show groups so small that a person can be recognized?</li>
      <li><strong>Proxies:</strong> does the variable measure what we care about, equally well in every group?</li>
      <li><strong>Limits:</strong> who may use the data, for what purpose, and when will they be deleted?</li>
    </ul>

    <p>Laws and review rules differ between countries and institutions. Check the ones that apply to you before you start.</p>
  </div>
</section>



<section class="section">
  <div class="content-narrow">
    <h2>References</h2>

    <ul class="bullets">
      <li>Centers for Disease Control and Prevention. <em>The Untreated Syphilis Study at Tuskegee Timeline</em>. cdc.gov/tuskegee</li>
      <li>Narayanan, A., &amp; Shmatikov, V. (2008). Robust de-anonymization of large sparse datasets. <em>2008 IEEE Symposium on Security and Privacy</em>, 111–125.</li>
      <li>Obermeyer, Z., Powers, B., Vogeli, C., &amp; Mullainathan, S. (2019). Dissecting racial bias in an algorithm used to manage the health of populations. <em>Science</em>, 366(6464), 447–453.</li>
    </ul>
  </div>
</section>



<section class="section section-soft">
  <div class="content-narrow">
    <h2>Key idea to remember</h2>

    <p>
      Ethical data collection is essential.
      Correct analysis does not justify unethical data practices.
    </p>
  </div>
</section>



<section class="section section-next">
  <div class="content-narrow">
    <h2>Simple summary</h2>

    <p>
      Ethics determines how data are collected and used.
      Consent, privacy, and responsible interpretation
      are essential for trustworthy statistics.
    </p>
  </div>
</section>



<section class="section section-next">
  <div class="content-narrow">
    <h2>What comes next</h2>

    <p>
      The next lesson introduces <strong>bias</strong>,
      explaining what bias is, common types of bias,
      and why bias is systematic rather than random.
    </p>

    <a class="btn btn-primary" href="/foundations/bias/">
      Next: Bias
    </a>
  </div>
</section>

<script>
  try {
    localStorage.setItem("esa:lastLesson", window.location.pathname);
  } catch (e) {}
</script>
