---
layout: default
title: "Guide 5: Comparing Several Groups in R and Python"
description: "One-way ANOVA in R and Python: plot, F test, Welch's version, Tukey comparisons with intervals, effect size, and a paragraph for a report."
permalink: /software/compare-several-groups/
sidebar: false
learning_resource: true
translation_pair: software-compare-several-groups
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">Software</span>
      <span class="badge">Guide 5</span>
      <span class="badge">R and Python</span>
    </div>
    <h1>Comparing Several Groups in R and Python</h1>
    <p><a href="/ar/software/compare-several-groups/" lang="ar" dir="rtl">اقرأ بالعربية: مقارنة عدة مجموعات في R وPython</a></p>
    <p class="lead">Start from three groups and one numerical outcome, and finish with a paragraph for a report. Both languages follow the same five steps and give the same numbers.</p>
    <p class="muted-mini">The data are invented: 60 students, assigned at random to one of three study methods, and their scores in a test.</p>
    <noscript><p class="muted-mini">Without JavaScript the R and Python versions appear one below the other.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/software/">Software overview</a>
      <a class="btn btn-outline" href="/software/compare-two-groups/">Guide 2: comparing two groups</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="On this page"><details><summary>On this page</summary><ol>
  <li><a href="#start">Before you start</a></li>
  <li><a href="#load">Step 1: Load and look</a></li>
  <li><a href="#anova">Step 2: One-way ANOVA</a></li>
  <li><a href="#check">Step 3: Check, and Welch's version</a></li>
  <li><a href="#which">Step 4: Which groups differ?</a></li>
  <li><a href="#report">Step 5: Report</a></li>
  <li><a href="#differences">Where the software can surprise you</a></li>
  <li><a href="#practice">Check yourself</a></li>
  <li><a href="#references">References</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="start">Before you start</h2>
<p>The question: do the mean scores differ between the three methods, and if so, between which ones? The groups are <code>reread</code> (reading the text again), <code>notes</code> (writing notes) and <code>quiz</code> (answering practice questions).</p>
<p>One-way ANOVA assumes independent observations, normal errors and the same error variance in every group. With two groups it gives the same p-value as the t test with a pooled variance. The lesson on <a href="/inference/classical-tests/one-way-anova-f-test/">one-way ANOVA</a> explains the F statistic.</p>
<p>You need R 4.0 or later, or Python 3 with pandas, Matplotlib and SciPy 1.16 or later, because Welch's version of <code>f_oneway()</code> is new in 1.16. The output below comes from R 4.3.3, pandas 3.0.5 and SciPy 1.18.1.</p>
<ul>
  <li><a href="/software/compare-several-groups/study-methods.csv" download>Data: study-methods.csv</a></li>
  <li><a href="/software/compare-several-groups/compare-several-groups.R" download>R script: compare-several-groups.R</a></li>
  <li><a href="/software/compare-several-groups/compare-several-groups.py" download>Python script: compare-several-groups.py</a></li>
</ul>

<h2 id="load">Step 1: Load and look</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>url &lt;- "https://easystatisticsacademy.com/software/compare-several-groups/study-methods.csv"
d &lt;- read.csv(url)
d$method &lt;- factor(d$method, levels = c("reread", "notes", "quiz"))
d &lt;- d[!is.na(d$score), ]
s &lt;- split(d$score, d$method)
round(rbind(n = lengths(s), mean = sapply(s, mean), sd = sapply(s, sd)), 2)
boxplot(score ~ method, data = d)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>     reread notes  quiz
n     19.00 20.00 19.00
mean  66.84 72.35 76.47
sd     9.42  7.39  8.66</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats

url = "https://easystatisticsacademy.com/software/compare-several-groups/study-methods.csv"
d = pd.read_csv(url).dropna(subset=["score"])
order = ["reread", "notes", "quiz"]
groups = [d.loc[d["method"] == m, "score"] for m in order]
table = d.groupby("method")["score"].agg(["count", "mean", "std"])
print(table.loc[order].round(2))
plt.boxplot(groups)
plt.xticks([1, 2, 3], order)
plt.show()</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>        count   mean   std
method
reread     19  66.84  9.42
notes      20  72.35  7.39
quiz       19  76.47  8.66</code></pre>
  </div>
</div>
<p>Two students have no score, so 58 remain: 19, 20 and 19. The means rise from 66.84 to 76.47, and the standard deviations are 9.42, 7.39 and 8.66.</p>
<svg viewBox="0 0 340 230" role="img" aria-labelledby="csg-fig-t csg-fig-d" direction="ltr" style="display:block;width:100%;max-width:520px;height:auto;margin:1rem auto" font-size="13" fill="#102a43"><title id="csg-fig-t">Scores in the three groups</title><desc id="csg-fig-d">Each score as a point, with a line at the group mean: 66.84 for reread, 72.35 for notes and 76.47 for quiz. The groups overlap widely.</desc><line x1="40" x2="328" y1="190.0" y2="190.0" stroke="#dce7ec"/><text x="34" y="194" text-anchor="end">50</text><line x1="40" x2="328" y1="145.5" y2="145.5" stroke="#dce7ec"/><text x="34" y="150" text-anchor="end">60</text><line x1="40" x2="328" y1="101.0" y2="101.0" stroke="#dce7ec"/><text x="34" y="105" text-anchor="end">70</text><line x1="40" x2="328" y1="56.5" y2="56.5" stroke="#dce7ec"/><text x="34" y="60" text-anchor="end">80</text><line x1="40" x2="328" y1="12.0" y2="12.0" stroke="#dce7ec"/><text x="34" y="16" text-anchor="end">90</text><text x="90" y="209" text-anchor="middle">reread</text><circle cx="90" cy="176.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="172.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="167.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="154.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="145.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="141.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="136.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="127.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="118.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="109.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="81" cy="109.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="105.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="81" cy="105.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="101.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="81" cy="101.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="92.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="43.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="38.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="81" cy="38.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><line x1="60" x2="120" y1="115.1" y2="115.1" stroke="#9a3412" stroke-width="2.5"/><text x="184" y="209" text-anchor="middle">notes</text><circle cx="184" cy="154.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="136.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="123.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="114.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="175" cy="114.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="109.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="175" cy="109.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="101.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="175" cy="101.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="96.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="175" cy="96.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="92.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="83.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="78.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="69.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="56.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="175" cy="56.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="43.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="175" cy="43.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="29.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><line x1="154" x2="214" y1="90.5" y2="90.5" stroke="#9a3412" stroke-width="2.5"/><text x="278" y="209" text-anchor="middle">quiz</text><circle cx="278" cy="145.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="127.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="118.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="269" cy="118.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="96.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="269" cy="96.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="92.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="83.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="78.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="60.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="269" cy="60.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="56.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="52.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="269" cy="52.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="38.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="29.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="25.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="20.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="16.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><line x1="248" x2="308" y1="72.2" y2="72.2" stroke="#9a3412" stroke-width="2.5"/><text x="184" y="226" text-anchor="middle">method; vertical: score</text></svg>
<p>Look at the plot before the test. The groups overlap widely, there is no extreme value, and the spread is similar. The differences between the means are smaller than the range inside each group.</p>

<h2 id="anova">Step 2: One-way ANOVA</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>fit &lt;- aov(score ~ method, data = d)
summary(fit)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>            Df Sum Sq Mean Sq F value  Pr(&gt;F)
method       2    888   443.8   6.127 0.00396 **
Residuals   55   3984    72.4</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>n, k = len(d), len(groups)
ss_between = sum(len(g) * (g.mean() - d["score"].mean()) ** 2 for g in groups)
ss_within = sum(((g - g.mean()) ** 2).sum() for g in groups)
ms_within = ss_within / (n - k)
print(f"between: SS {ss_between:.1f}, df {k - 1}, MS {ss_between / (k - 1):.1f}")
print(f"within:  SS {ss_within:.1f}, df {n - k}, MS {ms_within:.1f}")
res = stats.f_oneway(*groups)
print(f"F = {res.statistic:.3f}, p = {res.pvalue:.4f}")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>between: SS 887.6, df 2, MS 443.8
within:  SS 3983.8, df 55, MS 72.4
F = 6.127, p = 0.0040</code></pre>
  </div>
</div>
<p>The F statistic compares two estimates of variance: 443.8 between the groups and 72.4 within them. Their ratio is 6.13, and p = 0.0040. If the three population means were equal, an F this large or larger would occur in about 4 of 1,000 studies.</p>
<p>The test says that the means are not all equal. It does not say which ones differ, or by how much. Steps 4 and 5 answer that.</p>

<h2 id="check">Step 3: Check, and Welch's version</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>plot(fitted(fit), resid(fit)); abline(h = 0)
qqnorm(resid(fit)); qqline(resid(fit))
round(range(rstandard(fit)), 2)
w &lt;- oneway.test(score ~ method, data = d)
sprintf("Welch: F = %.2f, df = %.0f and %.1f, p = %.4f",
        w$statistic, w$parameter[1], w$parameter[2], w$p.value)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>[1] -1.99  2.07
[1] "Welch: F = 5.30, df = 2 and 36.0, p = 0.0096"</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>fitted = d.groupby("method")["score"].transform("mean")
resid = d["score"] - fitted
size = d.groupby("method")["score"].transform("count")
plt.scatter(fitted, resid)
plt.axhline(0)
plt.show()
stats.probplot(resid, plot=plt)
plt.show()
standardized = resid / (ms_within * (1 - 1 / size)) ** 0.5
print(round(standardized.min(), 2), round(standardized.max(), 2))
w = stats.f_oneway(*groups, equal_var=False)
print(f"Welch: F = {w.statistic:.2f}, p = {w.pvalue:.4f}")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>-1.99 2.07
Welch: F = 5.30, p = 0.0096</code></pre>
  </div>
</div>
<ul>
  <li><strong>Spread:</strong> the largest standard deviation is 1.3 times the smallest (9.42 and 7.39). That is no cause for concern with groups of almost equal size.</li>
  <li><strong>Errors:</strong> the standardized residuals run from −1.99 to 2.07, and the points of the Q–Q plot lie close to the line.</li>
  <li><strong>Independence:</strong> no plot can show it. It comes from the design: each student was assigned separately and has one score.</li>
</ul>
<p>Welch's version does not assume equal variances. Here it gives F = 5.30 and p = 0.0096, and the conclusion is the same. When the spreads and the group sizes both differ, the classical test can be clearly wrong, and Welch's version is the safer choice. Choose it before you see the results, not after a test of equal variances.</p>

<h2 id="which">Step 4: Which groups differ?</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>round(TukeyHSD(fit)$method, 3)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>              diff    lwr    upr p adj
notes-reread 5.508 -1.060 12.075 0.117
quiz-reread  9.632  2.980 16.283 0.003
quiz-notes   4.124 -2.444 10.691 0.293</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>tukey = stats.tukey_hsd(*groups)
ci = tukey.confidence_interval()
for i, j in [(1, 0), (2, 0), (2, 1)]:
    print(f"{order[i]}-{order[j]}: {tukey.statistic[i, j]:.3f} "
          f"({ci.low[i, j]:.3f} to {ci.high[i, j]:.3f}), p = {tukey.pvalue[i, j]:.3f}")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>notes-reread: 5.508 (-1.060 to 12.075), p = 0.117
quiz-reread: 9.632 (2.980 to 16.283), p = 0.003
quiz-notes: 4.124 (-2.444 to 10.691), p = 0.293</code></pre>
  </div>
</div>
<p>Tukey's method compares every pair and keeps the chance of at least one false difference at 5% for the whole family, if the assumptions hold. The intervals show more than the p-values:</p>
<ul>
  <li><strong>quiz − reread:</strong> 9.6 points, 95% interval 3.0 to 16.3. The data support a difference.</li>
  <li><strong>notes − reread:</strong> 5.5 points, −1.1 to 12.1. The data allow no difference, and also a large one.</li>
  <li><strong>quiz − notes:</strong> 4.1 points, −2.4 to 10.7. Again undecided.</li>
</ul>
<p>An interval that contains 0 does not show that two methods are equal. The lesson on <a href="/inference/classical-tests/post-hoc-tests-and-multiple-comparisons-preview/">post-hoc comparisons</a> compares Tukey with other methods.</p>

<h2 id="report">Step 5: Report</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>a &lt;- summary(fit)[[1]]
ss &lt;- a[["Sum Sq"]]
eta2 &lt;- ss[1] / sum(ss)
omega2 &lt;- (ss[1] - a$Df[1] * a[["Mean Sq"]][2]) / (sum(ss) + a[["Mean Sq"]][2])
sprintf("F(%d, %d) = %.2f, p = %.4f, eta squared %.2f, omega squared %.2f",
        a$Df[1], a$Df[2], a[["F value"]][1], a[["Pr(&gt;F)"]][1], eta2, omega2)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>[1] "F(2, 55) = 6.13, p = 0.0040, eta squared 0.18, omega squared 0.15"</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>ss_total = ss_between + ss_within
eta2 = ss_between / ss_total
omega2 = (ss_between - (k - 1) * ms_within) / (ss_total + ms_within)
print(f"F({k - 1}, {n - k}) = {res.statistic:.2f}, p = {res.pvalue:.4f}, "
      f"eta squared {eta2:.2f}, omega squared {omega2:.2f}")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>F(2, 55) = 6.13, p = 0.0040, eta squared 0.18, omega squared 0.15</code></pre>
  </div>
</div>
<p>Eta squared is the share of the variation in these data that lies between the groups: 888 of 4,871, or 18%. It is too large on average as an estimate for the population. Omega squared corrects most of this and gives 15%.</p>
<div class="concept-box"><strong>A paragraph for a report:</strong><p>Sixty students were assigned at random to one of three study methods, and 58 completed the test. The mean scores were 66.8 (SD 9.4) for rereading, 72.4 (SD 7.4) for notes and 76.5 (SD 8.7) for practice questions. The means differed (one-way ANOVA, F(2, 55) = 6.13, p = 0.004, ω² = 0.15). In Tukey comparisons, practice questions scored 9.6 points higher than rereading (95% CI 3.0 to 16.3). The other two differences were uncertain: 5.5 points (−1.1 to 12.1) for notes against rereading, and 4.1 points (−2.4 to 10.7) for practice questions against notes.</p></div>

<h2 id="differences">Where the software can surprise you</h2>
<div style="max-width:100%;overflow-x:auto">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>Differences and traps in the two languages</caption>
<thead><tr><th scope="col">Topic</th><th scope="col">R</th><th scope="col">Python</th></tr></thead>
<tbody>
<tr><th scope="row">Order of the groups</th><td>alphabetical, unless you set <code>levels</code></td><td>the order in which you pass the groups</td></tr>
<tr><th scope="row">Groups coded 1, 2, 3</th><td><code>aov()</code> fits a line, unless you use <code>factor()</code></td><td>no effect: the groups are separate arguments</td></tr>
<tr><th scope="row">Missing values</th><td><code>aov()</code> drops the rows without a message</td><td><code>f_oneway()</code> returns <code>nan</code></td></tr>
<tr><th scope="row">Default test</th><td><code>aov()</code>: equal variances; <code>oneway.test()</code>: Welch</td><td><code>f_oneway()</code>: equal variances</td></tr>
<tr><th scope="row">Pairs with unequal variances</th><td>not in <code>TukeyHSD()</code></td><td><code>tukey_hsd(equal_var=False)</code></td></tr>
</tbody>
</table>
</div>
<p>The second row is the most expensive one. With the codes 1, 2 and 3 for notes, quiz and reread, R tests a straight line through the codes: F = 3.46 with 1 degree of freedom and p = 0.068. Look at the degrees of freedom: three groups need 2.</p>

<h2 id="practice">Check yourself</h2>
<details class="clab-answer">
  <summary>1. A colleague compares notes and reread with a single t test and finds p = 0.049. Tukey gives 0.117. Who is right?</summary>
  <p>Both calculations are correct, but they answer different questions. The t test controls the error for one comparison planned in advance. Here there are three comparisons. If all means are equal and each pair is tested at 5% with the common variance, at least one false difference appears in about 12% of studies.</p>
</details>
<details class="clab-answer">
  <summary>2. Must the F test be significant before you may use Tukey?</summary>
  <p>No. Tukey's method controls the error by itself. If your question is about the pairs from the start, you can go directly to Step 4.</p>
</details>
<details class="clab-answer">
  <summary>3. Two students have no score. Could that change the conclusion?</summary>
  <p>It could, if they are missing because of the method, for example because rereading was boring and a weak student gave up. With two of 60 missing the effect is limited. Report the number per group (one in reread, one in quiz) and the reason, if you know it.</p>
</details>

<h2 id="references">References</h2>
<ul>
  <li>R documentation: <code>?aov</code>, <code>?oneway.test</code>, <code>?TukeyHSD</code>.</li>
  <li>SciPy documentation: <code>scipy.stats.f_oneway</code>, <code>scipy.stats.tukey_hsd</code>.</li>
  <li>Lessons behind this guide: <a href="/inference/classical-tests/one-way-anova-f-test/">one-way ANOVA</a>, <a href="/inference/classical-tests/post-hoc-tests-and-multiple-comparisons-preview/">post-hoc comparisons</a>, <a href="/inference/interpretation-reporting/multiple-testing-and-false-positives/">multiple testing</a>.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/software/simple-linear-regression/">← Guide 4: simple linear regression</a>
    <a class="btn btn-outline" href="/inference/classical-tests/one-way-anova-f-test/">The lesson on one-way ANOVA</a>
    <a class="btn" href="/software/multiple-linear-regression/">Guide 6: multiple linear regression →</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
