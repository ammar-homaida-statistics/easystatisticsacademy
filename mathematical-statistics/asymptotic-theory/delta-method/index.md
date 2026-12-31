---
layout: default
title: "5. Delta Method"
seo_title: "The Delta Method in Statistics"
description: "Approximate the distribution of transformations of estimators using Taylor expansion."
permalink: /mathematical-statistics/asymptotic-theory/delta-method/
sidebar: false
learning_resource: true
translation_pair: delta-method
math: true
---

<style>
  #esa-crlb-lab, #esa-delta-lab {max-width:100%;min-width:0;overflow-wrap:anywhere}
  @media (max-width:760px) {
    /* Keep long existing TeX formulas within independently scrollable sections,
       rather than allowing a wide formula to expand the entire document. */
    main.container > section.section,
    main.container > section.hero {max-width:100%;min-width:0;overflow-x:auto}
    main.container .content-narrow,
    main.container .hero-card,
    main.container .callout,
    main.container .card {max-width:100%;min-width:0;overflow-wrap:anywhere}
    main.container .card,
    main.container .esa-math-ltr {overflow-x:auto}
  }
</style>

<!-- Continue-reading tracking -->
<script>
(function(){
  "use strict";
  try {
  localStorage.setItem(
    "esa_continue_ms_asymptotics_last_lesson_v0",
    JSON.stringify({
      url:"/mathematical-statistics/asymptotic-theory/delta-method/",
      label:"Lesson 5 — Delta Method",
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
        <span class="badge">Lesson 5</span>
        <span class="badge">Delta Method</span>
        <span class="badge">Transformations</span>
      </div>

      <h1>5. Delta Method</h1>
{% include lab-noscript.html %}
      <p><a href="/ar/mathematical-statistics/asymptotic-theory/delta-method/" lang="ar" dir="rtl">اقرأ بالعربية: طريقة دلتا</a></p>

      <p class="lead">
        The delta method approximates the distribution of functions of estimators
        using Taylor expansion and asymptotic normality.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/asymptotic-theory/">Back to Block 6</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        This method is widely used to obtain approximate variances of transformed estimators.
      </p>

    </div>
  </div>
</section>

<section class="section">
<div class="section-head">
<h2>Learning objective</h2>
<p>
Understand how Taylor expansion can be used to approximate the distribution
of functions of asymptotically normal estimators.
</p>
</div>
</section>

<section class="section">
<div class="section-head">
<h2>1) Basic idea</h2>
</div>

<div class="card">

Suppose an estimator satisfies

\[
\sqrt{n}(\hat{\theta}-\theta)
\xrightarrow{d}
N(0,\sigma^2).
\]

</div>

<p>
We often want the distribution of a transformed estimator \(g(\hat{\theta})\).
</p>

<div class="card">

The delta method approximates this distribution using
a first-order Taylor expansion.
</div>

</section>

<section class="section">
<div class="section-head">
<h2>2) First-order Taylor approximation</h2>
</div>

<div class="card">

For a differentiable function \(g(\theta)\),

\[
g(\hat{\theta})
\approx
g(\theta)
+
g'(\theta)(\hat{\theta}-\theta).
\]

</div>

<p>
This linear approximation allows the asymptotic distribution
to be derived easily.
</p>

</section>

<section class="section">
<div class="section-head">
<h2>3) Delta method result</h2>
</div>

<div class="card">

If \(g\) is differentiable at \(\theta\) with \(g'(\theta)\neq 0\), and

\[
\sqrt{n}(\hat{\theta}-\theta)
\xrightarrow{d}
N(0,\sigma^2)
\]

then

\[
\sqrt{n}(g(\hat{\theta})-g(\theta))
\xrightarrow{d}
N(0,[g'(\theta)]^2\sigma^2).
\]

</div>

<p class="muted-mini">
The variance of the limit is scaled by the square of the derivative.
</p>

</section>

<section class="section">
<div class="section-head">
<h2>4) Interpretation</h2>
</div>

<div class="grid grid-2">

<div class="card">
<h3>Transformation effect</h3>
<p style="margin:0;">
A transformation changes the variance of the estimator, also a linear one: 2θ̂ has four times the variance of θ̂. For nonlinear functions the factor depends on θ.
</p>
</div>

<div class="card">
<h3>Derivative role</h3>
<p style="margin:0;">
The derivative \(g'(\theta)\) measures sensitivity to changes in the parameter.
</p>
</div>

<div class="card">
<h3>Approximate inference</h3>
<p style="margin:0;">
Confidence intervals for transformed parameters use this result.
</p>
</div>

<div class="card">
<h3>General applicability</h3>
<p style="margin:0;">
The method needs an asymptotically normal estimator and a function that is differentiable at the true value with a nonzero derivative.
</p>
</div>

</div>

</section>

<section class="section">
  <div class="section-head">
    <h2>5) Example: the logarithm of a proportion</h2>
  </div>

  <div class="card">
    For the sample proportion of n Bernoulli(p) observations with 0 &lt; p &lt; 1,
    \[
    \sqrt{n}(\hat{p}-p) \xrightarrow{d} N(0,\,p(1-p)).
    \]
    Take g(p) = log(p), so g′(p) = 1/p. The delta method gives
    \[
    \sqrt{n}(\log\hat{p}-\log p) \xrightarrow{d} N\!\left(0,\,\frac{1-p}{p}\right).
    \]
  </div>

  <p>
    For large n this leads to the usual standard error
  </p>

  <div class="card">
    \[
    \operatorname{SE}(\log\hat{p}) \approx \sqrt{\frac{1-p}{np}}.
    \]
    With p = 0.3 and n = 100 it is √(0.7/30) = 0.153.
  </div>

  <div class="card">
    <strong>This is not the exact variance of log p̂.</strong> With probability (1 − p)ⁿ all observations are 0, and then log p̂ is minus infinity.
    So log p̂ has no finite variance for any n. The formula is the variance of the limiting normal distribution, divided by n.
    With p = 0.1 and n = 20 the probability of p̂ = 0 is 12.2%, and the approximation should not be used.
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) When the derivative is zero</h2>
  </div>

  <div class="card">
    If g′(θ) = 0, the first-order term vanishes and √n is the wrong scale. If g″(θ) exists and is not zero, then
    \[
    n\,(g(\hat{\theta})-g(\theta)) \xrightarrow{d} \frac{\sigma^2 g''(\theta)}{2}\,\chi^2_1.
    \]
  </div>

  <p>
    For g(x) = x² and θ = 0 the limit is σ²χ²₁, which has variance 2σ⁴. This agrees with the exact variance 2v² of the explorer below, because v = σ²/n.
  </p>
</section>

<section class="section" aria-labelledby="esa-delta-title">
<div class="content-narrow">
<div class="concept-box" id="esa-delta-lab" style="max-width:100%;min-width:0;overflow-x:clip;overflow-wrap:anywhere">
<h2 id="esa-delta-title">Interactive Delta Method Explorer — Exact Normal Benchmarks</h2>
<p>Suppose independent measurements satisfy \(X_i\sim N(\theta,\sigma^2)\), with known positive \(\sigma\).
The sample mean has the <strong>exact</strong> distribution \(\bar X\sim N(\theta,v)\), where \(v=\sigma^2/n\).
Select a transformation \(g\), then compare the first-order delta approximation
\([g'(\theta)]^2v\) with the <strong>exact finite-sample variance</strong> of \(g(\bar X)\).
These results are derived algebraically, not estimated by simulation.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,190px),1fr));gap:1rem;align-items:end">
<label for="esa-delta-theta">Normal mean θ (−2 to 2)
<input id="esa-delta-theta" type="number" value="0" min="-2" max="2" step="0.1" inputmode="decimal" style="display:block;width:100%;min-width:0"></label>
<label for="esa-delta-sigma">Normal standard deviation σ (0.1 to 2)
<input id="esa-delta-sigma" type="number" value="1" min="0.1" max="2" step="0.1" inputmode="decimal" style="display:block;width:100%;min-width:0"></label>
<label for="esa-delta-n">Sample size n (2–500)
<input id="esa-delta-n" type="number" value="20" min="2" max="500" step="1" inputmode="numeric" style="display:block;width:100%;min-width:0"></label>
<label for="esa-delta-transform">Transformation g(x)
<select id="esa-delta-transform" style="display:block;width:100%;min-width:0">
<option value="identity">Identity: g(x) = x</option>
<option value="square" selected>Square: g(x) = x²</option>
<option value="exponential">Exponential: g(x) = exp(x)</option>
</select></label>
</div>
<div style="display:flex;gap:.6rem;flex-wrap:wrap;margin:1rem 0">
<button class="btn" id="esa-delta-run" type="button">Compare variances</button>
<button class="btn btn-outline" id="esa-delta-reset" type="button">Reset example</button>
</div>
<p id="esa-delta-status" role="status" aria-live="polite"></p>
<dl style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,175px),1fr));gap:.7rem">
<div><dt>Var(X̄) = σ²/n</dt><dd id="esa-delta-variance-input">—</dd></div>
<div><dt>Derivative g′(θ)</dt><dd id="esa-delta-derivative">—</dd></div>
<div><dt>Delta-method variance</dt><dd id="esa-delta-approx">—</dd></div>
<div><dt>Exact finite-sample variance</dt><dd id="esa-delta-exact">—</dd></div>
<div><dt>Exact minus approximation</dt><dd id="esa-delta-difference">—</dd></div>
<div><dt>Approximation / exact</dt><dd id="esa-delta-relative">—</dd></div>
</dl>
<h3>Exact mathematical reference</h3>
<div class="esa-math-ltr" dir="ltr" role="region" aria-label="Exact transformed-normal variances" tabindex="0" style="max-width:100%;overflow-x:auto">
\[
v=\frac{\sigma^2}{n},\quad
\operatorname{Var}(\bar X)=v,\quad
\operatorname{Var}(\bar X^{2})=4\theta^2v+2v^2.
\]
\[
\operatorname{Var}(e^{\bar X})=
e^{2\theta+v}(e^v-1).
\]
\[
\operatorname{Var}_{\text{delta}}[g(\bar X)]=[g'(\theta)]^2v.
\]
</div>
<p><strong>Important edge case:</strong> For \(g(x)=x^2\) and \(\theta=0\), \(g'(\theta)=0\). First-order approximation gives zero, but the exact variance is \(2v^2>0\). This is not a contradiction: the first-order term vanishes and a second-order argument is needed.</p>
<p><strong>Independent reference example:</strong> At \(\theta=0\), \(\sigma=1\), \(n=20\), \(v=0.05\). For \(g(x)=x^2\), the first-order variance is \(0\) and the exact variance is \(0.005\). For \(g(x)=e^x\), the first-order approximation is \(0.05\), while the exact variance is approximately \(0.0538998217\).</p>
<p><strong>Scope:</strong> These exact benchmarks depend on the IID normal model with fixed \(\theta,\sigma\). They illustrate the approximation; they do not establish how accurate the delta method will be for arbitrary distributions, transformations or small samples.</p>
</div></div></section>

<section class="section section-slim">

<div class="callout">
<div class="callout-copy">

<h2>Outcome of this lesson</h2>

<ul class="bullets">
<li>Understand the purpose of the delta method</li>
<li>Use Taylor expansion for approximation</li>
<li>Compute approximate variances of transformed estimators</li>
<li>Prepare for inference with nonlinear parameters</li>
</ul>

</div>
</div>

</section>

<section class="section section-slim">

<div class="callout">

<div class="callout-copy">

<h2>Next block</h2>

<p style="margin:0;">
We now move beyond maximum likelihood and study
alternative estimation strategies used in statistical modeling.
</p>

<div class="pill-row" style="margin-top:1rem;">
<a class="btn" href="/mathematical-statistics/alternative-estimation-methods/">
Continue to Block 7 →
</a>
</div>

</div>

<div class="callout-side">

<div class="mini" style="border-left:4px solid #1a73e8;padding-left:12px;">

<div class="mini-title" style="color:#1a73e8;">
Previous lesson
</div>

<div class="mini-body">
<a href="/mathematical-statistics/asymptotic-theory/slutsky-theorem-and-continuous-mapping/" style="color:#1a73e8;text-decoration:underline;">
Lesson 4: Slutsky Theorem
</a>
</div>

</div>

</div>

</div>

</section>
<script src="/js/delta-method-normal-explorer.js" defer></script>
