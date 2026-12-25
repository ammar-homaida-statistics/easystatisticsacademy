---
layout: default
title: "4. Slutsky Theorem and Continuous Mapping"
description: "Understand how asymptotic results combine and transform using Slutsky’s theorem and the continuous mapping theorem."
permalink: /mathematical-statistics/asymptotic-theory/slutsky-theorem-and-continuous-mapping/
sidebar: false
learning_resource: true
translation_pair: slutsky-theorem-and-continuous-mapping
---

<!-- Continue-reading tracking -->
<script>
(function(){
  "use strict";
  try {
  localStorage.setItem(
    "esa_continue_ms_asymptotics_last_lesson_v0",
    JSON.stringify({
      url:"/mathematical-statistics/asymptotic-theory/slutsky-theorem-and-continuous-mapping/",
      label:"Lesson 4 — Slutsky Theorem",
      ts:Date.now()
    })
  );

  localStorage.setItem(
    "esa_continue_ms_last_block_v0",
    JSON.stringify({
      url:"/mathematical-statistics/asymptotic-theory/",
      label:"Block 6 — Asymptotic Theory",
      ts:Date.now()
    })
  );

  } catch (_) {
    // Storage failure must not hide or interrupt lesson content.
  }
})();
</script>

<section class="hero hero-section">
  <div class="hero-card">
    <div class="hero-copy">

      <div class="badge-row">
        <span class="badge">Block 6</span>
        <span class="badge">Lesson 4</span>
        <span class="badge">Slutsky</span>
        <span class="badge">Continuous Mapping</span>
      </div>

      <h1>4. Slutsky Theorem and Continuous Mapping</h1>
      <p><a href="/ar/mathematical-statistics/asymptotic-theory/slutsky-theorem-and-continuous-mapping/" lang="ar" dir="rtl">اقرأ بالعربية: نظرية سلوتسكي ونظرية الدالة المستمرة</a></p>

      <p class="lead">
        Slutsky’s theorem and the continuous mapping theorem allow
        combining and transforming asymptotic results.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/asymptotic-theory/">Back to Block 6</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        These tools are essential for deriving asymptotic distributions.
      </p>

    </div>
  </div>
</section>

<section class="section">
<div class="section-head">
<h2>Learning objective</h2>
<p>
Understand how limits behave when random variables are combined or transformed.
</p>
</div>
</section>

<section class="section">
<div class="section-head">
<h2>1) Slutsky’s theorem</h2>
</div>

<div class="card">

Suppose

\[
X_n \xrightarrow{d} X
\]

and

\[
Y_n \xrightarrow{p} c
\]

where \(c\) is a constant.

</div>

<div class="card">

Then

\[
X_n + Y_n \xrightarrow{d} X + c
\]

</div>

<div class="card">

and

\[
X_n Y_n \xrightarrow{d} cX
\]

</div>

<div class="card">

and if \(c\neq 0\)

\[
\frac{X_n}{Y_n} \xrightarrow{d} \frac{X}{c}
\]

</div>

<p>
The limit of \(Y_n\) must be a constant. If \(Y_n\) converges in distribution to a random variable, knowing the two separate limits is not enough.
For example, take \(X_n = Z\) with Z standard normal. With \(Y_n = -Z\) the sum is always 0. With \(Y_n\) an independent standard normal variable the sum is N(0, 2).
In both cases \(X_n\) and \(Y_n\) have the same separate limits.
</p>

<p class="muted-mini">
Random quantities converging to constants behave like constants asymptotically.
</p>

</section>

<section class="section">
<div class="section-head">
<h2>2) Why Slutsky’s theorem matters</h2>
</div>

<div class="grid grid-2">

<div class="card">
<h3>Standard errors</h3>
<p style="margin:0;">
Unknown variance estimates can replace true variance.
</p>
</div>

<div class="card">
<h3>Studentized statistics</h3>
<p style="margin:0;">
t-statistics rely on Slutsky’s theorem.
</p>
</div>

<div class="card">
<h3>Plug-in estimates</h3>
<p style="margin:0;">
Unknown parameters can be replaced by consistent estimates.
</p>
</div>

<div class="card">
<h3>Asymptotic inference</h3>
<p style="margin:0;">
Confidence intervals rely on this substitution principle.
</p>
</div>

</div>

</section>

<section class="section">
<div class="section-head">
<h2>3) Continuous mapping theorem</h2>
</div>

<div class="card">

If

\[
X_n \xrightarrow{d} X
\]

and \(g(\cdot)\) is continuous (it is enough that X falls on a discontinuity of g with probability 0), then

\[
g(X_n) \xrightarrow{d} g(X).
\]

</div>

<p>
Continuous transformations preserve convergence in distribution.
</p>

<p class="muted-mini">
This theorem allows transforming asymptotic distributions.
</p>

</section>

<section class="section">
  <div class="section-head">
    <h2>4) Example: the squared error</h2>
  </div>

  <div class="card">
    Suppose
    \[
    \sqrt{n}(\hat{\theta}-\theta)
    \xrightarrow{d}
    N(0,\sigma^2).
    \]
  </div>

  <div class="card">
    The function g(x) = x² is continuous, so
    \[
    n(\hat{\theta}-\theta)^2
    \xrightarrow{d}
    \sigma^2 Z^2,
    \]
    where Z is standard normal. The variable Z² has a chi-square distribution with 1 degree of freedom.
  </div>

  <p>
    The factor n is essential. Without it, the squared error goes to zero:
    \[
    (\hat{\theta}-\theta)^2
    \xrightarrow{p} 0.
    \]
  </p>

  <div class="table-wrap" tabindex="0" role="region" aria-label="Average squared error of the sample mean with and without the factor n">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>Sample mean, σ² = 1</caption>
      <thead><tr><th scope="col">n</th><th scope="col">E(X̄ − μ)²</th><th scope="col">n · E(X̄ − μ)²</th></tr></thead>
      <tbody>
        <tr><td>10</td><td>0.1</td><td>1</td></tr>
        <tr><td>100</td><td>0.01</td><td>1</td></tr>
        <tr><td>1,000</td><td>0.001</td><td>1</td></tr>
      </tbody>
    </table>
  </div>

  <p class="muted-mini">
    Asymptotic distributions describe errors after they are rescaled. The raw error of a consistent estimator disappears.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) Combined usage: the t-statistic</h2>
  </div>

  <div class="card">
    By the central limit theorem,
    \[
    \frac{\sqrt{n}(\bar{X}-\mu)}{\sigma}
    \xrightarrow{d} N(0,1).
    \]
  </div>

  <div class="card">
    The sample standard deviation S is consistent: S² converges in probability to σ² by the law of large numbers,
    and the square root is continuous. So σ/S converges in probability to 1, and by Slutsky’s theorem
    \[
    \frac{\sqrt{n}(\bar{X}-\mu)}{S}
    =
    \frac{\sqrt{n}(\bar{X}-\mu)}{\sigma}
    \cdot
    \frac{\sigma}{S}
    \xrightarrow{d} N(0,1).
    \]
  </div>

  <p>
    This needs only independent and identically distributed observations with a finite, positive variance. The data do not have to be normal, but the result is for large samples.
  </p>

  <p class="muted-mini">
    The delta method in the next lesson relies on the same tools.
  </p>
</section>

<section class="section section-slim">

<div class="callout">
<div class="callout-copy">

<h2>Outcome of this lesson</h2>

<ul class="bullets">
<li>Understand Slutsky’s theorem</li>
<li>Understand the continuous mapping theorem</li>
<li>Learn how asymptotic results combine</li>
<li>Prepare for the delta method</li>
</ul>

</div>
</div>

</section>

<section class="section section-slim">

<div class="callout">

<div class="callout-copy">

<h2>Next lesson</h2>

<p style="margin:0;">
We now introduce the delta method,
which uses Taylor expansion to approximate distributions of transformations.
</p>

<div class="pill-row" style="margin-top:1rem;">
<a class="btn" href="/mathematical-statistics/asymptotic-theory/delta-method/">
Continue to Lesson 5 →
</a>
</div>

</div>

<div class="callout-side">

<div class="mini" style="border-left:4px solid #1a73e8;padding-left:12px;">

<div class="mini-title" style="color:#1a73e8;">
Previous lesson
</div>

<div class="mini-body">
<a href="/mathematical-statistics/asymptotic-theory/asymptotic-normality-of-mle/" style="color:#1a73e8;text-decoration:underline;">
Lesson 3: Asymptotic Normality of MLE
</a>
</div>

</div>

</div>

</div>

</section>