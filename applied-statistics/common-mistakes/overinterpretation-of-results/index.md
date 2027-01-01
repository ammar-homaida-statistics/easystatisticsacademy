---
layout: default
title: "Overinterpretation of Results"
description: "Six ways to claim more than the data support, from groups to individuals, extremes that return to average, extrapolation, causes and exploratory findings."
permalink: /applied-statistics/common-mistakes/overinterpretation-of-results/
sidebar: false
learning_resource: true
translation_pair: mistakes-overinterpretation
---

<!-- SAVE LESSON PROGRESS -->
<script>
(function () {
  const KEY = "esa_continue_applied_common-mistakes_lesson_v0";
  try {
    localStorage.setItem(KEY, JSON.stringify({
      url: "/applied-statistics/common-mistakes/overinterpretation-of-results/",
      label: "Overinterpretation of Results",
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
      <span class="badge">Block 5</span>
      <span class="badge">Mistakes</span>
      <span class="badge">Interpretation</span>
    </div>

    <h1>Overinterpre<wbr>tation of Results</h1>
    <p><a href="/ar/applied-statistics/common-mistakes/overinterpretation-of-results/" lang="ar" dir="rtl">اقرأ بالعربية: المبالغة في تفسير النتائج</a></p>

    <p class="lead">A correct analysis can still end with a wrong sentence.</p>
    <p class="lead">This lesson collects six conclusions that go further than the data, each with a safer version.</p>

    <div class="hero-actions">
      <a class="btn" href="/applied-statistics/common-mistakes/misinterpreting-non-significant-results/">← Previous Lesson</a>
      <a class="btn btn-outline" href="/applied-statistics/reporting/">Next Block: Reporting Results →</a>
    </div>

  </div>

</section>

<section>

<div class="content-narrow">

<h2>1. From the Average to Everyone</h2>
<p>A treatment improves the average by d = 0.4 standard deviations. This does not mean that every patient improves. The same average arises if all patients gain a little, or if some gain a lot while others get worse.</p>
<p>Percentages from the two groups do not settle this question. If the scores are normal with equal spread, 66% of treated patients lie above the average of the control group. This would also be true if every single patient gained exactly 0.4 standard deviations. So 66% is not the share of patients who benefit. Each patient was observed with or without the treatment, never both, and therefore the data show the average effect, not the effect on each person.</p>
<div class="example-box">
<p><strong>Better:</strong> “Patients in the treatment group scored higher on average.”</p>
</div>
<h2>2. From Groups to Individuals</h2>
<p>Three schools report the average study time and the average score of their students:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">School</th><th scope="col">Mean hours</th><th scope="col">Mean score</th></tr></thead>
<tbody>
<tr><td>A</td><td>2</td><td>60</td></tr>
<tr><td>B</td><td>4</td><td>70</td></tr>
<tr><td>C</td><td>6</td><td>80</td></tr>
</tbody>
</table>
</div>
<p>Between schools, two more hours go with 10 more points. Now look at the individual students:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>Hours and score of three students per school</caption>
<thead><tr><th scope="col">School</th><th scope="col">Students</th></tr></thead>
<tbody>
<tr><td>A</td><td>1 h: 62, 2 h: 60, 3 h: 58</td></tr>
<tr><td>B</td><td>3 h: 72, 4 h: 70, 5 h: 68</td></tr>
<tr><td>C</td><td>5 h: 82, 6 h: 80, 7 h: 78</td></tr>
</tbody>
</table>
</div>
<p>Within every school, one more hour goes with 2 points <em>less</em>. Perhaps weaker students study longer. The group averages could not show this. Drawing conclusions about individuals from group data is called the <strong>ecological fallacy</strong>. Robinson (1950) showed with United States census data that an association can even have opposite signs at the two levels.</p>
<h2>3. From an Extreme Value to an Effect</h2>
<p>Blood pressure in a population has mean 130 and standard deviation 15. Two measurements of the same person have correlation 0.6. Patients are chosen for a program because their first value was 160. What do we expect at the second measurement, <em>without any treatment</em>?</p>
<p>The answer is 130 + 0.6 × 30 = 148 on average (assuming a linear relationship). The drop of 12 points is <strong>regression to the mean</strong>: extreme values are partly due to chance, and chance does not repeat itself.</p>
<div class="example-box">
<p><strong>Better:</strong> compare with a control group that was selected in the same way.</p>
</div>
<h2>4. Beyond the Range of the Data</h2>
<p>A model fitted to children aged 2 to 10 describes their growth well. Used for age 30, it predicts absurd heights. A good fit inside the range says nothing about the shape outside it.</p>
<div class="example-box">
<p><strong>Better:</strong> “The relationship was approximately linear between ages 2 and 10.”</p>
</div>
<h2>5. From Association to Cause</h2>
<p>People who take vitamins are healthier. They may also smoke less, earn more and exercise more. Adjusting for measured variables helps, but unmeasured ones remain. The design decides how strong the causal claim can be:</p>
<div class="table-wrap">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Design</th><th scope="col">Suitable wording</th></tr></thead>
<tbody>
<tr><td>Observational study</td><td>“is associated with”</td></tr>
<tr><td>Observational study with a stated causal model</td><td>“is consistent with an effect, assuming …”</td></tr>
<tr><td>Well-run randomized experiment</td><td>“increased”, “reduced”</td></tr>
</tbody>
</table>
</div>
<h2>6. From Exploring to Confirming</h2>
<p>A pattern that was discovered in the data cannot be confirmed by a test on the same data. The test assumes that the hypothesis was chosen without looking. Use new data, or set part of the data aside before exploring.</p>
<div class="example-box">
<p><strong>Better:</strong> “This unplanned finding needs confirmation in a new study.”</p>
</div>
<h2>Five Questions Before You Write the Conclusion</h2>
<ul class="bullets">
<li>Who was studied, and does my sentence speak about others?</li>
<li>Is my sentence about averages or about individuals?</li>
<li>Does the design support a causal word?</li>
<li>Was this hypothesis chosen before or after seeing the data?</li>
<li>Is the uncertainty visible in the sentence itself?</li>
</ul>
<p>Reference:</p>
<ul class="bullets">
<li>Robinson, W. S. (1950). Ecological correlations and the behavior of individuals. <em>American Sociological Review</em>, 15(3), 351–357.</li>
</ul>
<p>See also <a href="/applied-statistics/study-design/design-and-conclusions/">Design and Conclusions</a>.</p>

<div class="summary-box">
<h2>Lesson Takeaways</h2>
<ul class="bullets">
<li>An average effect is not an effect on everyone</li>
<li>Group data cannot settle questions about individuals</li>
<li>Extreme values move back toward the mean on average, without any treatment</li>
<li>Do not predict outside the range of the data</li>
<li>Say whether a finding was planned or exploratory</li>
</ul>
</div>

<div class="lesson-nav">
<a class="btn btn-outline" href="/applied-statistics/common-mistakes/misinterpreting-non-significant-results/">← Previous: Misinterpreting Non-Significant Results</a>
<a class="btn" href="/applied-statistics/reporting/">Next Block: Reporting Results →</a>
</div>

</div>

</section>
