---
layout: default
title: "Probability: Printable Summary"
description: "Probability on a short sheet to print: six rules with checked examples, twelve distributions with mean and variance, two theorems, common mistakes and R code."
permalink: /probability/summary/
sidebar: false
learning_resource: true
translation_pair: probability-summary
math: true
---
<style>
#esa-print-summary[hidden]{display:none}
.esa-pb-cards .card{min-width:0}
.esa-pb-table :is(th,td){text-align:center!important}
.esa-pb-table :is(.esa-pb-f,th){white-space:nowrap}
@media print{@page{size:A4;margin:8mm 12mm}.esa-lesson-toc,noscript{display:none!important}.hero-card{padding:6px 12px!important}main{font-size:9.5pt!important;line-height:1.35!important}.lead{font-size:10pt!important}.esa-pb-table :is(th,td){padding:2px 6px!important}main li{margin:0!important}.esa-pb-cards{display:grid!important;grid-template-columns:1fr 1fr!important;gap:8px!important}.esa-pb-cards .card{break-inside:avoid;padding:8px!important}.esa-pb-cards .esa-math-ltr{overflow:visible!important}mjx-container[display]{margin:.1em 0!important}.hero-card a[lang]{display:none!important}main h1{font-size:18pt!important;margin:0!important}main h2{font-size:13pt!important}main pre,main pre code{line-height:1.25!important}main section.section{margin:0 0 .25em!important}.lesson-nav,.badge-row{display:none!important}main p,main ul,main h2,main h3{margin-top:.35em!important;margin-bottom:.35em!important}main section{padding:0!important;margin:0 0 .6em!important}main .table-wrap,main pre{break-inside:avoid}main h2{break-after:avoid}main pre,main pre code{background:#fff!important;color:#111!important}main pre{border:1px solid #999!important;padding:6px!important;margin:.3em 0!important}}
</style>
<section class="hero hero-lesson">
  <div class="hero-card">
    <div class="badge-row"><span class="badge">Probability</span><span class="badge">Summary</span></div>
    <h1>Probability: Summary</h1>
    <p><a href="/ar/probability/summary/" lang="ar" dir="rtl">اقرأ بالعربية: ملخص الاحتمالات</a></p>
    <p class="lead">Six rules, twelve distributions, two theorems and the usual mistakes. For review after the lessons, or to print.</p>
    <div class="hero-actions">
      <button type="button" class="btn" id="esa-print-summary" hidden>Print this summary</button>
      <a class="btn btn-outline" href="/probability/">All blocks of Probability</a>
    </div>
    <noscript><p class="muted-mini">To print, use the print command of your browser.</p></noscript>
  </div>
</section>

<section class="section">
  <h2>Before you calculate</h2>
<ol class="bullets">
  <li>Write down the outcomes and the event. Is each outcome equally likely?</li>
  <li>Is anything already known? Then the probability is <a href="/probability/conditional/what-is-conditional-probability/">conditional</a>.</li>
  <li>For “at least one”, use the complement: P(at least one) = 1 − P(none).</li>
</ol>
</section>

<section class="section">
  <h2>Six rules with checked examples</h2>
<div class="grid grid-2 esa-pb-cards">
  <div class="card">
    <h3><a href="/probability/basics/union-intersection-and-venn-thinking/">A or B</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ P(A\cup B)=P(A)+P(B)-P(A\cap B) \]</div>
    <p><strong>Use:</strong> subtract the overlap, or it is counted twice.</p>
    <p><strong>Example:</strong> one card, king or heart: 4/52 + 13/52 − 1/52 = 16/52 = 0.308.</p>
  </div>
  <div class="card">
    <h3><a href="/probability/conditional/multiplication-rule/">A and B</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ P(A\cap B)=P(A)\,P(B\mid A) \]</div>
    <p><strong>Use:</strong> for independent events the second factor is P(B).</p>
    <p><strong>Example:</strong> two aces without replacement: 4/52 × 3/51 = 0.0045.</p>
  </div>
  <div class="card">
    <h3><a href="/probability/conditional/law-of-total-probability/">Total probability</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ P(B)=\sum_i P(A_i)\,P(B\mid A_i) \]</div>
    <p><strong>Use:</strong> the cases A<sub>i</sub> must not overlap and must cover everything.</p>
    <p><strong>Example:</strong> test with prevalence 1%, sensitivity 95%, specificity 95%: P(+) = 0.0095 + 0.0495 = 0.059.</p>
  </div>
  <div class="card">
    <h3><a href="/probability/conditional/bayes-theorem/">Bayes’ theorem</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ P(A\mid B)=\frac{P(A)\,P(B\mid A)}{P(B)} \]</div>
    <p><strong>Use:</strong> it reverses the condition. The base rate P(A) matters.</p>
    <p><strong>Example:</strong> the same test: 0.0095/0.059 = 0.161. Only 16.1% of positive results are true.</p>
  </div>
  <div class="card">
    <h3><a href="/probability/expectation-variance/variance-rules-and-sums/">Variance of a sum</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \operatorname{Var}(X\pm Y)=\sigma_X^2+\sigma_Y^2\pm 2\operatorname{Cov}(X,Y) \]</div>
    <p><strong>Use:</strong> the covariance is 0 for independent variables. Means always add.</p>
    <p><strong>Example:</strong> SDs 3 and 4, correlation 0.5: Var(X + Y) = 9 + 16 + 12 = 37, SD 6.08. For X − Y: 13, SD 3.61.</p>
  </div>
  <div class="card">
    <h3><a href="/probability/lln-clt/normal-approximation/">Mean of n values</a></h3>
    <div class="esa-math-ltr" dir="ltr" style="max-width:100%;overflow-x:auto">\[ \bar X\approx N\!\left(\mu,\ \frac{\sigma^2}{n}\right) \]</div>
    <p><strong>Use:</strong> independent values with finite variance and n large enough for the shape.</p>
    <p><strong>Example:</strong> μ = 170, σ = 12, n = 100: SE 1.2, P(X̄ &gt; 172) = P(Z &gt; 1.67) = 0.048.</p>
  </div>
</div>
</section>

<section class="section">
  <h2>Twelve distributions</h2>
<div class="table-wrap"><table class="esa-pb-table" style="white-space:normal"><caption>Discrete distributions: counts</caption><thead><tr><th scope="col">Distribution</th><th scope="col">Describes</th><th scope="col">Mean</th><th scope="col">Variance</th></tr></thead><tbody><tr><th scope="row"><a href="/probability/distributions/bernoulli-distribution/">Bernoulli(p)</a></th><td>one trial, 1 or 0</td><td class="esa-pb-f">p</td><td class="esa-pb-f">p(1 − p)</td></tr><tr><th scope="row"><a href="/probability/distributions/binomial-distribution/">Binomial(n, p)</a></th><td>successes in n independent trials</td><td class="esa-pb-f">np</td><td class="esa-pb-f">np(1 − p)</td></tr><tr><th scope="row"><a href="/probability/distributions/hypergeometric-distribution/">Hypergeometric(N, K, n)</a></th><td>successes in n draws without replacement, K of N are successes</td><td class="esa-pb-f">nK/N</td><td class="esa-pb-f">n(K/N)(1 − K/N)(N − n)/(N − 1)</td></tr><tr><th scope="row"><a href="/probability/distributions/geometric-distribution/">Geometric(p)</a></th><td>trials up to and including the first success</td><td class="esa-pb-f">1/p</td><td class="esa-pb-f">(1 − p)/p²</td></tr><tr><th scope="row"><a href="/probability/distributions/negative-binomial-distribution/">Negative binomial(r, p)</a></th><td>trials up to and including success number r</td><td class="esa-pb-f">r/p</td><td class="esa-pb-f">r(1 − p)/p²</td></tr><tr><th scope="row"><a href="/probability/distributions/poisson-distribution/">Poisson(λ)</a></th><td>events in a fixed time at a constant rate</td><td class="esa-pb-f">λ</td><td class="esa-pb-f">λ</td></tr></tbody></table></div>
<div class="table-wrap"><table class="esa-pb-table" style="white-space:normal"><caption>Continuous distributions: measurements</caption><thead><tr><th scope="col">Distribution</th><th scope="col">Describes</th><th scope="col">Mean</th><th scope="col">Variance</th></tr></thead><tbody><tr><th scope="row"><a href="/probability/distributions/uniform-distribution/">Uniform(a, b)</a></th><td>every value between a and b equally likely in density</td><td class="esa-pb-f">(a + b)/2</td><td class="esa-pb-f">(b − a)²/12</td></tr><tr><th scope="row"><a href="/probability/distributions/normal-distribution/">Normal(μ, σ²)</a></th><td>symmetric measurements; means of many values</td><td class="esa-pb-f">μ</td><td class="esa-pb-f">σ²</td></tr><tr><th scope="row"><a href="/probability/distributions/exponential-distribution/">Exponential(λ)</a></th><td>waiting time to the next event at rate λ</td><td class="esa-pb-f">1/λ</td><td class="esa-pb-f">1/λ²</td></tr><tr><th scope="row"><a href="/probability/distributions/gamma-distribution/">Gamma(α, λ)</a></th><td>waiting time to event number α, if α is a whole number</td><td class="esa-pb-f">α/λ</td><td class="esa-pb-f">α/λ²</td></tr><tr><th scope="row"><a href="/probability/distributions/beta-distribution/">Beta(α, β)</a></th><td>a proportion between 0 and 1</td><td class="esa-pb-f">α/(α + β)</td><td class="esa-pb-f">αβ/[(α + β)²(α + β + 1)]</td></tr><tr><th scope="row"><a href="/probability/distributions/lognormal-distribution/">Lognormal(μ, σ²)</a></th><td>positive values whose logarithm is normal</td><td class="esa-pb-f">exp(μ + σ²/2)</td><td class="esa-pb-f">[exp(σ²) − 1] exp(2μ + σ²)</td></tr></tbody></table></div>
<p>λ is a rate: events per unit of time. Some books use the scale 1/λ instead. The parameters μ and σ² of the lognormal distribution belong to the logarithm, not to the values themselves.</p>
</section>

<section class="section">
  <h2>Two theorems about averages</h2>
<ul class="bullets">
  <li><strong><a href="/probability/lln-clt/law-of-large-numbers/">Law of large numbers</a>:</strong> for independent values from one distribution with a finite mean, the average gets close to that mean. Earlier deviations are diluted, not compensated.</li>
  <li><strong><a href="/probability/lln-clt/central-limit-theorem/">Central limit theorem</a>:</strong> with a finite variance as well, the distribution of the average becomes nearly normal. How large n must be depends on the shape; 30 is not a law.</li>
</ul>
</section>

<section class="section">
  <h2>Common mistakes</h2>
<ul class="bullets">
  <li><strong><a href="/probability/conditional/base-rate-neglect-and-fallacies/">P(A | B) read as P(B | A)</a>:</strong> in the test example the first is 16.1% and the second 95%.</li>
  <li><strong><a href="/probability/basics/independence-vs-disjointness/">Disjoint taken for independent</a>:</strong> if A excludes B, knowing A tells you a lot about B.</li>
  <li><strong><a href="/probability/expectation-variance/correlation/">Correlation 0 taken for independence</a>:</strong> X from −1, 0, 1 with equal probability and Y = X² have correlation 0, but X determines Y.</li>
  <li><strong><a href="/probability/random-variables/continuous-random-variables/">A density read as a probability</a>:</strong> a density can be above 1. Only areas are probabilities.</li>
  <li><strong><a href="/probability/expectation-variance/variance-rules-and-sums/">Adding standard deviations</a>:</strong> for independent variables the variances add: 3 and 4 give 5, not 7.</li>
</ul>
</section>

<section class="section">
  <h2>In R</h2>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="R code">
<pre><code>dbinom(3, 10, 0.2)                   # P(X = 3):  0.2013
pbinom(3, 10, 0.2)                   # P(X &lt;= 3): 0.8791
ppois(2, lambda = 4)                 # P(X &lt;= 2): 0.2381
1 - pnorm(172, mean = 170, sd = 1.2) # P(X &gt; 172): 0.0478
qnorm(0.975)                         # quantile:  1.96
dgeom(3 - 1, 0.5)                    # first success at trial 3: 0.125</code></pre>
</div>
<p><code>d</code> gives the probability or density, <code>p</code> the probability up to a value, and <code>q</code> the quantile. R counts the failures for the geometric and the negative binomial distribution, so subtract 1 (or r) from the number of trials.</p>
</section>

<section class="section section-slim">
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/probability/">← All blocks of Probability</a>
    <a class="btn" href="/inference/">Next: Statistical Inference →</a>
  </div>
</section>

<script>
(function(){"use strict";const b=document.getElementById("esa-print-summary");if(!b)return;b.hidden=false;b.addEventListener("click",()=>window.print());})();
</script>
