---
layout: default
title: "1. Modes of Convergence (Review)"
description: "Convergence in probability, almost surely, in mean and in distribution: definitions, proofs, counterexamples and an interactive explorer."
permalink: /mathematical-statistics/asymptotic-theory/modes-of-convergence-review/
sidebar: false
learning_resource: true
translation_pair: modes-of-convergence-review
math: true
---

<!-- Continue-reading tracking -->
<script>
(function(){
  "use strict";
  try {
  localStorage.setItem(
    "esa_continue_ms_asymptotics_last_lesson_v0",
    JSON.stringify({
      url:"/mathematical-statistics/asymptotic-theory/modes-of-convergence-review/",
      label:"Lesson 1 — Modes of Convergence",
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
        <span class="badge">Lesson 1</span>
        <span class="badge">Convergence</span>
        <span class="badge">Probability Theory</span>
      </div>

      <h1>1. Modes of Convergence</h1>
{% include lab-noscript.html %}
      <p><a href="/ar/mathematical-statistics/asymptotic-theory/modes-of-convergence-review/" lang="ar" dir="rtl">اقرأ بالعربية: أنماط التقارب (مراجعة)</a></p>

      <p class="lead">
        Asymptotic theory studies how random quantities behave as sample size grows.
        Convergence concepts formalize what it means for estimators to approach
        the true parameter.
      </p>

      <div class="hero-actions">
        <a class="btn btn-outline" href="/mathematical-statistics/asymptotic-theory/">Back to Block 6</a>
        <a class="btn btn-outline" href="/mathematical-statistics/">Mathematical Statistics home</a>
      </div>

      <p class="muted-mini">
        Different convergence types capture different asymptotic behaviors.
      </p>

    </div>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>Learning objective</h2>
    <p>
      Define four modes of convergence, prove which ones imply which,
      and know a counterexample for each implication that fails.
    </p>
  </div>
</section>

<section class="section">
  <div class="section-head">
    <h2>1) Convergence in probability</h2>
  </div>

<div class="card">
    \(X_n\) converges in probability to \(X\) if, for every \(\varepsilon>0\),
    \[
    P(|X_n - X| > \varepsilon) \to 0.
    \]
  </div>
  <p>At a large n, a big deviation is unlikely. Consistency of an estimator is convergence in probability to the true parameter.</p>
  <p><strong>Example.</strong> For IID data with mean μ and variance σ², Chebyshev’s inequality gives</p>
  <div class="card">
    \[
    P(|\bar X_n - \mu| > \varepsilon) \le \frac{\sigma^2}{n\varepsilon^2} \to 0.
    \]
  </div>
  <p>With σ = 1 and ε = 0.1, the bound is 0.1 at n = 1,000 and 0.01 at n = 10,000.</p>
</section>

<section class="section">
  <div class="section-head">
    <h2>2) Almost sure convergence</h2>
  </div>

<div class="card">
    \(X_n\) converges almost surely to \(X\) if
    \[
    P\Bigl(\lim_{n\to\infty} X_n = X\Bigr) = 1.
    \]
  </div>
  <p>This is a statement about whole paths, not about one n at a time. An equivalent form makes the difference visible: for every ε &gt; 0,</p>
  <div class="card">
    \[
    P\Bigl(\sup_{m \ge n} |X_m - X| > \varepsilon\Bigr) \to 0.
    \]
  </div>
  <p>
    Convergence in probability looks at the deviation <em>at</em> time n. Almost sure convergence looks at the largest deviation <em>from time n on</em>.
    The Strong Law of Large Numbers states that the sample mean converges almost surely to μ.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>3) Convergence in mean</h2>
  </div>

<div class="card">
    For \(r \ge 1\), \(X_n\) converges to \(X\) in \(r\)-th mean if
    \[
    E|X_n - X|^r \to 0.
    \]
  </div>
  <p>
    The case r = 2 is convergence in mean square. For an estimator and a constant θ, E(θ̂ − θ)² is the mean squared error.
    So an estimator whose bias and variance both go to zero converges in mean square.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>4) Convergence in distribution</h2>
  </div>

<div class="card">
    \(X_n\) converges in distribution to \(X\) if
    \[
    F_{X_n}(x) \to F_X(x)
    \]
    at every point \(x\) where \(F_X\) is continuous.
  </div>
  <p>
    <strong>Why only continuity points?</strong> Let Xₙ = 1/n. It should converge to X = 0. At x = 0, however, every F<sub>Xₙ</sub>(0) = 0 while F<sub>X</sub>(0) = 1.
    The definition ignores this point, because F<sub>X</sub> jumps there.
  </p>
  <p>
    This mode compares distributions, not random variables. The variables need not even be defined on the same probability space.
    The Central Limit Theorem and asymptotic normality are statements of this kind.
  </p>
</section>

<section class="section">
  <div class="section-head">
    <h2>5) Which mode implies which</h2>
  </div>

<div class="card">
    \[
    X_n \xrightarrow{a.s.} X \;\Rightarrow\; X_n \xrightarrow{p} X \;\Rightarrow\; X_n \xrightarrow{d} X
    \]
    \[
    E|X_n - X|^r \to 0 \;\Rightarrow\; X_n \xrightarrow{p} X
    \]
  </div>
  <p>Almost sure convergence and convergence in mean do not imply each other. The proofs are short:</p>
  <ul class="bullets">
    <li><strong>Almost sure ⇒ probability.</strong> The deviation at time n is at most the largest deviation from time n on, and the probability of a large one goes to zero.</li>
    <li><strong>Mean ⇒ probability.</strong> Markov’s inequality: P(|Xₙ − X| &gt; ε) ≤ E|Xₙ − X|<sup>r</sup> / ε<sup>r</sup>.</li>
    <li><strong>Probability ⇒ distribution.</strong> If Xₙ ≤ x, then either X ≤ x + ε or |Xₙ − X| &gt; ε. Hence:</li>
  </ul>
  <div class="card">
    \[
    F_{X_n}(x) \le F_X(x+\varepsilon) + P(|X_n - X| > \varepsilon).
    \]
  </div>
  <p>The same argument from below gives the matching lower limit. Let n → ∞ first and then ε → 0. At a continuity point both limits equal F<sub>X</sub>(x).</p>
</section>

<section class="section">
  <div class="section-head">
    <h2>6) Why the reverse implications fail</h2>
  </div>

<p>In the first three rows the Xₙ are independent, equal to a height h with probability pₙ and to 0 otherwise. In all three, Xₙ converges to 0 in probability, because pₙ → 0.</p>
  <div class="table-wrap" tabindex="0" role="region" aria-label="Counterexamples for the reverse implications">
    <table style="display:table;min-width:0;white-space:normal">
      <caption>Counterexamples</caption>
      <thead><tr><th scope="col">Sequence</th><th scope="col">Holds</th><th scope="col">Fails</th></tr></thead>
      <tbody>
      <tr><th scope="row">pₙ = 1/n, h = 1</th><td>in probability, in every mean</td><td>almost surely</td></tr>
      <tr><th scope="row">pₙ = 1/n, h = n</th><td>in probability</td><td>in mean: E|Xₙ| = 1 for every n</td></tr>
      <tr><th scope="row">pₙ = 1/n², h = n</th><td>almost surely; E|Xₙ| = 1/n → 0</td><td>in mean square: E|Xₙ|² = 1</td></tr>
      <tr><th scope="row">Xₙ = −Z, X = Z, with Z ~ N(0, 1)</th><td>in distribution</td><td>in probability: P(|2Z| &gt; 1) = 0.617</td></tr>
      </tbody>
    </table>
  </div>
  <p>
    The first and third rows use the Borel–Cantelli lemmas. If Σ pₙ is finite, as for 1/n², then with probability 1 only finitely many Xₙ differ from 0.
    If the events are independent and Σ pₙ is infinite, as for 1/n, then with probability 1 infinitely many of them occur, so the path never settles.
  </p>
</section>

<section class="section" aria-labelledby="esa-modes-title">
<div class="content-narrow">
  <div class="concept-box" id="esa-modes-lab" style="max-width:100%;min-width:0;overflow-wrap:anywhere">
    <h2 id="esa-modes-title">Interactive Explorer: One Time or All Later Times?</h2>
    <p>Each Xₙ is independent and equals 1 with probability pₙ, otherwise 0. Compare the chance of a 1 <strong>at</strong> time m with the chance of at least one 1 <strong>from</strong> time m to time N.</p>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(190px,100%),1fr));gap:1rem">
      <label>Probability of a 1 at time n
        <select id="esa-modes-rule" style="display:block;width:100%"><option value="1">1/n</option><option value="2">1/n²</option></select></label>
      <label>Start time m (2–1000)
        <input id="esa-modes-m" type="number" min="2" max="1000" step="1" value="100" style="display:block;width:100%"></label>
      <label>End time N (up to 1,000,000)
        <input id="esa-modes-end" type="number" min="2" max="1000000" step="1" value="10000" style="display:block;width:100%"></label>
      <label>Random seed
        <input id="esa-modes-seed" type="number" min="1" max="999999" step="1" value="130" style="display:block;width:100%"></label>
    </div>
    <p style="display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem">
      <button type="button" class="btn" id="esa-modes-new">New random paths</button>
      <button type="button" class="btn btn-outline" id="esa-modes-reset">Reset</button>
    </p>
    <p id="esa-modes-status" role="status" aria-live="polite"></p>
    <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Exact and simulated probabilities">
      <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
        <caption>Exact values and 2,000 simulated paths</caption>
        <thead><tr><th scope="col">Chance of a 1</th><th scope="col">Exact</th><th scope="col">Simulated</th></tr></thead>
        <tbody id="esa-modes-table"></tbody>
      </table>
    </div>
    <figure style="margin:0;max-width:520px">
      <svg id="esa-modes-chart" viewBox="0 0 360 230" role="img" aria-label="Times of the ones on 20 simulated paths" style="width:100%;height:auto"></svg>
      <figcaption>Each row is one path. Dots mark the times n at which Xₙ = 1, on a logarithmic axis. The dashed line is time m.</figcaption>
    </figure>
    <p><strong>Try this:</strong></p>
    <ul class="bullets">
      <li>With 1/n, keep m = 100 and raise N to 1,000,000. The chance at time m stays 0.01, but the chance of a later 1 approaches 1.</li>
      <li>Choose 1/n². The chance of a later 1 stays close to 1/m, however large N is. Almost all paths show no 1 after time m.</li>
    </ul>
    <p>The exact values come from two products. No 1 occurs from m to N with probability (m − 1)/N for the rule 1/n, and (m − 1)(N + 1)/(mN) for the rule 1/n².</p>
  </div>
</div>
</section>

<section class="section">
  <div class="section-head">
    <h2>7) When a reverse implication does hold</h2>
  </div>

<ul class="bullets">
    <li><strong>Constant limit.</strong> If Xₙ converges in distribution to a constant c, it also converges in probability to c.</li>
    <li><strong>Subsequences.</strong> If Xₙ converges in probability, some subsequence converges almost surely.</li>
    <li><strong>Bounded variables.</strong> If |Xₙ| ≤ K for all n, convergence in probability gives convergence in every r-th mean.</li>
  </ul>
  <p>The first result is the one used most in statistics. Its proof needs only that c − ε and c + ε are continuity points of the limit:</p>
  <div class="card">
    \[
    P(|X_n - c| > \varepsilon) \le F_{X_n}(c-\varepsilon) + 1 - F_{X_n}(c+\varepsilon) \to 0.
    \]
  </div>
  <p>In a consistency proof it is therefore enough to show convergence in distribution to the true parameter.</p>
</section>

<section class="section">
  <div class="section-head">
    <h2>8) What to remember in asymptotic statistics</h2>
  </div>

<div class="grid grid-2">

    <div class="card">
      <h3>Consistency</h3>
      <p style="margin:0;">
        Usually convergence in probability. Strong consistency means almost sure convergence.
      </p>
    </div>

    <div class="card">
      <h3>MSE → 0</h3>
      <p style="margin:0;">
        Sufficient for consistency, not necessary. The second row of the table is consistent for 0, but its MSE is n²(1/n) = n and grows.
      </p>
    </div>

    <div class="card">
      <h3>Asymptotic normality</h3>
      <p style="margin:0;">
        Convergence in distribution. The standardized mean does not converge in probability to any random variable.
      </p>
    </div>

    <div class="card">
      <h3>Sums need care</h3>
      <p style="margin:0;">
        If Xₙ = Z and Yₙ = −Z, both are N(0, 1) for every n, but Xₙ + Yₙ = 0. Marginal limits do not give the limit of a sum.
      </p>
    </div>

  </div>

  <p>
    <a href="/mathematical-statistics/asymptotic-theory/slutsky-theorem-and-continuous-mapping/">Slutsky’s theorem</a> repairs the last point when one of the two limits is a constant.
    For an intuitive introduction see <a href="/probability/lln-clt/convergence-intuition/">Convergence Intuition</a> and <a href="/probability/lln-clt/weak-vs-strong-lln/">Weak vs Strong LLN</a>.
  </p>
</section>

<section class="section section-slim">
<div class="callout">
<div class="callout-copy">

<h2>Outcome of this lesson</h2>

<ul class="bullets">
<li>Define convergence in probability, almost surely, in mean and in distribution</li>
<li>Prove the implications between them</li>
<li>Give a counterexample when an implication fails</li>
<li>Use the constant-limit result in consistency proofs</li>
</ul>

</div>
</div>
</section>

<!-- Next + Previous navigation -->

<section class="section section-slim">

<div class="callout">

<div class="callout-copy">

<h2>Next lesson</h2>

<p style="margin:0;">
We now apply convergence concepts to estimation and explain
why the maximum likelihood estimator is consistent.
</p>

<div class="pill-row" style="margin-top:1rem;">
<a class="btn" href="/mathematical-statistics/asymptotic-theory/consistency-of-mle-idea/">
Continue to Lesson 2 →
</a>
</div>

</div>

<div class="callout-side">

<div class="mini" style="border-left:4px solid #1a73e8; padding-left:12px;">

<div class="mini-title" style="color:#1a73e8;">
Previous block
</div>

<div class="mini-body">
<a href="/mathematical-statistics/fisher-information-and-efficiency/" style="color:#1a73e8;text-decoration:underline;">
Block 5 — Fisher Information & Efficiency
</a>
</div>

</div>

</div>

</div>

</section>
<script src="/js/convergence-modes-lab.js" defer></script>
