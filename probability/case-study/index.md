---
layout: default
title: "Case Study: Horse-Kick Deaths and the Poisson Model"
description: "A complete probability case study with real data: Prussian horse-kick deaths, Poisson expected counts, a dispersion test, differences between groups, and a report, in R and Python."
permalink: /probability/case-study/
sidebar: false
learning_resource: true
translation_pair: probability-case-study
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">Probability</span>
      <span class="badge">Case study</span>
      <span class="badge">R and Python</span>
    </div>
    <h1>Case Study: Horse-Kick Deaths and the Poisson Model</h1>
    <p><a href="/ar/probability/case-study/" lang="ar" dir="rtl">اقرأ بالعربية: دراسة حالة: الوفيات بركلات الخيل ونموذج بواسون</a></p>
    <p class="lead">A famous data set, a famous model, and a check that is easy to forget: does one rate fit every group and every year?</p>
    <p class="muted-mini">The data are real: 14 corps of the Prussian army, 1875 to 1894.</p>
    <noscript><p class="muted-mini">Without JavaScript the R and Python versions appear one below the other.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/probability/">Probability</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="On this page"><details><summary>On this page</summary><ol>
  <li><a href="#question">Step 1: The question</a></li>
  <li><a href="#data">Step 2: The data</a></li>
  <li><a href="#look">Step 3: Mean and variance</a></li>
  <li><a href="#model">Step 4: The model</a></li>
  <li><a href="#fit">Step 5: Expected counts</a></li>
  <li><a href="#check">Step 6: Is the spread too large?</a></li>
  <li><a href="#groups">Step 7: The same rate everywhere?</a></li>
  <li><a href="#ten">Step 8: The well-known version</a></li>
  <li><a href="#use">Step 9: What the model is good for</a></li>
  <li><a href="#report">Step 10: The report</a></li>
  <li><a href="#limits">Step 11: What the result does not show</a></li>
  <li><a href="#practice">Check yourself</a></li>
  <li><a href="#references">References</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="question">Step 1: The question</h2>
<p>In the 19th century a few soldiers died every year from the kick of a horse. In 1898 Ladislaus von Bortkiewicz used these deaths to show how regular rare events can be. His table is one of the best-known examples of the Poisson distribution. We ask:</p>
<p><strong>Can one Poisson distribution, with the same rate for every corps and every year, describe the number of deaths?</strong></p>
<p>The question has two parts. Do the counts <em>look like</em> a Poisson distribution? And do its <em>conditions</em> hold? A good answer to the first part does not settle the second.</p>

<h2 id="data">Step 2: The data</h2>
<p>Each row is one corps in one year, a “corps-year”. There are 14 corps and 20 years, so the file has 280 rows. The column <code>standard</code> marks the ten corps with a similar composition. We need it in step 8.</p>
  <ul>
    <li><a href="/probability/case-study/horse-kicks.csv" download>Data: horse-kicks.csv</a></li>
    <li><a href="/probability/case-study/case-study.R" download>R script: case-study.R</a></li>
    <li><a href="/probability/case-study/case-study.py" download>Python script: case-study.py</a></li>
  </ul>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>url &lt;- "https://easystatisticsacademy.com/probability/case-study/horse-kicks.csv"
d &lt;- read.csv(url)
dim(d)
sum(d$deaths)
table(d$deaths)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>[1] 280   4
[1] 196

  0   1   2   3   4 
144  91  32  11   2 </code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import numpy as np
import pandas as pd
from scipy import stats

url = "https://easystatisticsacademy.com/probability/case-study/horse-kicks.csv"
d = pd.read_csv(url)
print(d.shape)
print(d["deaths"].sum())
print(d["deaths"].value_counts().sort_index())</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>(280, 4)
196
deaths
0    144
1     91
2     32
3     11
4      2
Name: count, dtype: int64</code></pre>
  </div>
</div>
<p>There were 196 deaths. In 144 of the 280 corps-years nobody died, and no corps had more than four deaths in one year.</p>

<h2 id="look">Step 3: Mean and variance</h2>
<p>In a <a href="/probability/distributions/poisson-distribution/">Poisson distribution</a> the variance equals the mean. This gives a quick first check.</p>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>m &lt;- mean(d$deaths)
round(c(mean = m, variance = var(d$deaths), ratio = var(d$deaths) / m), 3)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>    mean variance    ratio 
   0.700    0.763    1.090 </code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>m = d["deaths"].mean()
v = d["deaths"].var()
print(f"mean {m:.3f}, variance {v:.3f}, ratio {v / m:.3f}")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>mean 0.700, variance 0.763, ratio 1.090</code></pre>
  </div>
</div>
<p>The variance is 9% larger than the mean. Is that much? Even true Poisson data do not give a ratio of exactly 1. Step 6 measures how large a difference chance can produce.</p>

<h2 id="model">Step 4: The model</h2>
<p>The count of a corps-year follows a Poisson distribution if the deaths come from a Poisson process with a constant rate:</p>
  <ul>
    <li>One death does not make another one more or less likely.</li>
    <li>Two deaths do not happen in the same moment.</li>
    <li>Every corps-year has the <strong>same expected number</strong> of deaths, λ.</li>
  </ul>
<p>The third condition is a strong one. It says that all corps are equally large and equally at risk, and that nothing changed in 20 years. If the rate differs between groups, the pooled counts have a variance larger than the mean. This is called <strong>overdispersion</strong>.</p>
<p>We estimate λ by the mean: 0.70 deaths per corps-year.</p>

<h2 id="fit">Step 5: Expected counts</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>n &lt;- nrow(d)
expected &lt;- n * c(dpois(0:3, m), 1 - ppois(3, m))
data.frame(deaths = c("0", "1", "2", "3", "4+"),
           observed = as.vector(table(d$deaths)),
           expected = round(expected, 1))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>  deaths observed expected
1      0      144    139.0
2      1       91     97.3
3      2       32     34.1
4      3       11      7.9
5     4+        2      1.6</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>n = len(d)
expected = n * np.append(stats.poisson.pmf(range(4), m), stats.poisson.sf(3, m))
print(pd.DataFrame({"deaths": ["0", "1", "2", "3", "4+"],
                    "observed": np.bincount(d["deaths"]),
                    "expected": expected.round(1)}).to_string(index=False))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>deaths  observed  expected
     0       144     139.0
     1        91      97.3
     2        32      34.1
     3        11       7.9
    4+         2       1.6</code></pre>
  </div>
</div>
<svg viewBox="0 0 360 262" role="img" aria-labelledby="cs3-t cs3-d" direction="ltr" style="display:block;width:100%;max-width:560px;height:auto;margin:1rem auto" font-size="12" fill="#102a43"><title id="cs3-t">Observed and expected corps-years</title><desc id="cs3-d">Bars show the observed number of corps-years with 0, 1, 2, 3 and 4 or more deaths: 144, 91, 32, 11, 2. Circles show the Poisson expectation: 139.0, 97.3, 34.1, 7.9, 1.6.</desc><line x1="46" x2="342" y1="190.0" y2="190.0" stroke="#102a43"/><text x="40" y="194.0" text-anchor="end">0</text><line x1="46" x2="342" y1="138.4" y2="138.4" stroke="#dce7ec"/><text x="40" y="142.4" text-anchor="end">50</text><line x1="46" x2="342" y1="86.9" y2="86.9" stroke="#dce7ec"/><text x="40" y="90.9" text-anchor="end">100</text><line x1="46" x2="342" y1="35.3" y2="35.3" stroke="#dce7ec"/><text x="40" y="39.3" text-anchor="end">150</text><rect x="54" y="41.5" width="42" height="148.5" fill="#0f766e" fill-opacity=".8"/><circle cx="75" cy="46.6" r="5" fill="#fff" stroke="#b45309" stroke-width="2.4"/><text x="75" y="207" text-anchor="middle">0</text><rect x="112" y="96.2" width="42" height="93.8" fill="#0f766e" fill-opacity=".8"/><circle cx="133" cy="89.6" r="5" fill="#fff" stroke="#b45309" stroke-width="2.4"/><text x="133" y="207" text-anchor="middle">1</text><rect x="170" y="157.0" width="42" height="33.0" fill="#0f766e" fill-opacity=".8"/><circle cx="191" cy="154.9" r="5" fill="#fff" stroke="#b45309" stroke-width="2.4"/><text x="191" y="207" text-anchor="middle">2</text><rect x="228" y="178.7" width="42" height="11.3" fill="#0f766e" fill-opacity=".8"/><circle cx="249" cy="181.8" r="5" fill="#fff" stroke="#b45309" stroke-width="2.4"/><text x="249" y="207" text-anchor="middle">3</text><rect x="286" y="187.9" width="42" height="2.1" fill="#0f766e" fill-opacity=".8"/><circle cx="307" cy="188.3" r="5" fill="#fff" stroke="#b45309" stroke-width="2.4"/><text x="307" y="207" text-anchor="middle">4+</text><text x="194" y="226" text-anchor="middle">Deaths in one corps-year</text><text x="12" y="108" text-anchor="middle" transform="rotate(-90 12 108)">Corps-years</text><rect x="92" y="244" width="11" height="11" fill="#0f766e" fill-opacity=".8"/><text x="108" y="254">Observed</text><circle cx="207" cy="250" r="5" fill="#fff" stroke="#b45309" stroke-width="2.4"/><text x="218" y="254">Poisson</text></svg>
<p>The agreement is close. Many books stop here. But the table has lost information: it no longer shows <em>which</em> corps and <em>which</em> year had the deaths.</p>

<h2 id="check">Step 6: Is the spread too large?</h2>
<p>If all counts come from one Poisson distribution, the statistic D has approximately a <a href="/probability/sampling-distributions/chi-square-and-variance/">chi-square distribution</a> with n − 1 degrees of freedom:</p>
<p style="text-align:center">D = Σ (count − mean)² / mean = (n − 1) × variance / mean</p>
<p>This is the <strong>dispersion test</strong>. The second part of the code asks how often the test would notice a variance that is truly 10%, 20% or 30% larger than the mean.</p>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>D &lt;- sum((d$deaths - m)^2) / m
round(c(D = D, df = n - 1, p = 1 - pchisq(D, n - 1)), 3)
set.seed(157)
power &lt;- function(ratio) {
  y &lt;- matrix(rnbinom(10000 * n, size = m / (ratio - 1), mu = m), ncol = n)
  mean(apply(y, 1, var) * (n - 1) / rowMeans(y) &gt; qchisq(0.95, n - 1))
}
round(sapply(c(1.1, 1.2, 1.3), power), 2)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>      D      df       p 
304.000 279.000   0.145 
[1] 0.32 0.67 0.89</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>D = ((d["deaths"] - m)**2).sum() / m
print(f"D = {D:.1f}, df = {n - 1}, p = {stats.chi2.sf(D, n - 1):.3f}")
rng = np.random.default_rng(157)
for ratio in (1.1, 1.2, 1.3):
    y = rng.negative_binomial(m / (ratio - 1), 1 / ratio, (10000, n))
    D_new = y.var(axis=1, ddof=1) * (n - 1) / y.mean(axis=1)
    print(ratio, round(np.mean(D_new &gt; stats.chi2.ppf(0.95, n - 1)), 2))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>D = 304.0, df = 279, p = 0.145
1.1 0.32
1.2 0.67
1.3 0.89</code></pre>
  </div>
</div>
  <ul>
    <li><strong>No clear sign of overdispersion.</strong> D = 304.0 with 279 degrees of freedom, p = 0.145.</li>
    <li><strong>This is not proof of a constant rate.</strong> If the true ratio were 1.1, the test would find it in only 32% of such data sets. The power is 67% for a ratio of 1.2 and 89% for 1.3.</li>
  </ul>

<h2 id="groups">Step 7: The same rate everywhere?</h2>
<p>The dispersion test looks for any kind of extra spread. It is better to ask the two questions that the design suggests. Do the <strong>corps</strong> differ? Do the <strong>years</strong> differ? Under one common rate, each corps should have 196/14 = 14 deaths and each year 196/20 = 9.8, apart from chance.</p>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>part &lt;- function(data, group) {
  total &lt;- tapply(data$deaths, data[[group]], sum)
  x &lt;- sum((total - mean(total))^2) / mean(total)
  c(chisq = x, df = length(total) - 1, p = 1 - pchisq(x, length(total) - 1))
}
tapply(d$deaths, factor(d$corps, unique(d$corps)), sum)
round(rbind(corps = part(d, "corps"), year = part(d, "year")), 3)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>   G    I   II  III   IV    V   VI  VII VIII   IX    X   XI  XIV   XV 
  16   16   12   12    8   11   17   12    7   13   15   25   24    8 
       chisq df     p
corps 27.286 13 0.011
year  37.469 19 0.007</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>print(d.groupby("corps", sort=False)["deaths"].sum().to_string())

def part(data, group):
    total = data.groupby(group)["deaths"].sum()
    x = ((total - total.mean())**2).sum() / total.mean()
    df = len(total) - 1
    print(f"{group}: chi-square {x:.2f}, df {df}, p {stats.chi2.sf(x, df):.3f}")

part(d, "corps")
part(d, "year")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>corps
G       16
I       16
II      12
III     12
IV       8
V       11
VI      17
VII     12
VIII     7
IX      13
X       15
XI      25
XIV     24
XV       8
corps: chi-square 27.29, df 13, p 0.011
year: chi-square 37.47, df 19, p 0.007</code></pre>
  </div>
</div>
<p>Both tests point to differences. The totals of the corps run from 7 to 25. The three parts belong together, because every cell has the same expected count: the whole D is the sum of the part between corps, the part between years and a remainder.</p>
  <div style="max-width:100%;overflow-x:auto">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>The parts of D</caption>
      <thead><tr><th scope="col">Part</th><th scope="col">Chi-square</th><th scope="col">df</th><th scope="col">p</th></tr></thead>
      <tbody>
        <tr><th scope="row">Between corps</th><td>27.3</td><td>13</td><td>0.011</td></tr>
        <tr><th scope="row">Between years</th><td>37.5</td><td>19</td><td>0.007</td></tr>
        <tr><th scope="row">Remainder</th><td>239.2</td><td>247</td><td>0.63</td></tr>
        <tr><th scope="row">Total</th><td>304.0</td><td>279</td><td>0.145</td></tr>
      </tbody>
    </table>
  </div>
<p>The remainder is as large as pure chance would make it. The overall test mixed it with the two parts that matter and so diluted them. <strong>A test aimed at one kind of difference usually has more power against it than a test for everything at once.</strong></p>
<p>A caution: we now have three tests, not one, and the choice of the two extra tests came from the design, not from the data. If you search through many groupings, small p-values appear by chance. See <a href="/inference/interpretation-reporting/multiple-testing-and-false-positives/">Multiple Testing</a>.</p>

<h2 id="ten">Step 8: The well-known version</h2>
<p>Four corps (G, I, VI and XI) had a different composition from the others, for example more squadrons or a third division. Bortkiewicz therefore showed a second table without them. It has 200 corps-years, and it is the version that many textbooks print.</p>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>ten &lt;- subset(d, standard == "yes")
m10 &lt;- mean(ten$deaths)
table(ten$deaths)
round(c(mean = m10, variance = var(ten$deaths)), 3)
round(200 * c(dpois(0:3, m10), 1 - ppois(3, m10)), 1)
round(rbind(corps = part(ten, "corps"), year = part(ten, "year")), 3)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>
  0   1   2   3   4 
109  65  22   3   1 
    mean variance 
   0.610    0.611 
[1] 108.7  66.3  20.2   4.1   0.7
       chisq df     p
corps 17.344  9 0.044
year  25.213 19 0.154</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>ten = d[d["standard"] == "yes"]
m10 = ten["deaths"].mean()
print(np.bincount(ten["deaths"]))
print(f"mean {m10:.3f}, variance {ten['deaths'].var():.3f}")
print((200 * np.append(stats.poisson.pmf(range(4), m10), stats.poisson.sf(3, m10))).round(1))
part(ten, "corps")
part(ten, "year")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>[109  65  22   3   1]
mean 0.610, variance 0.611
[108.7  66.3  20.2   4.1   0.7]
corps: chi-square 17.34, df 9, p 0.044
year: chi-square 25.21, df 19, p 0.154</code></pre>
  </div>
</div>
<p>Now the mean and the variance are almost equal, 0.610 and 0.611, and the counts fit almost perfectly. Two lessons follow:</p>
  <ul>
    <li><strong>The unit must be comparable.</strong> A count needs an exposure: how many people, horses and days stand behind it. Unequal exposure gives unequal rates. The reason for leaving out the four corps was their composition, not their results.</li>
    <li><strong>A perfect table is still not proof.</strong> Even among the ten corps the totals run from 7 to 24, and the test between corps gives p = 0.044.</li>
  </ul>

<h2 id="use">Step 9: What the model is good for</h2>
<p>In 1882 corps XIV had four deaths. Was something wrong there? With λ = 0.70, four or more deaths in one given corps-year are rare.</p>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>p4 &lt;- 1 - ppois(3, m)
round(c(one = p4, any = 1 - (1 - p4)^n), 4)
round(as.numeric(poisson.test(sum(d$deaths), n)$conf.int), 2)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>   one    any 
0.0058 0.8012 
[1] 0.61 0.81</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>p4 = stats.poisson.sf(3, m)
print(f"one {p4:.4f}, any {1 - (1 - p4)**n:.4f}")
total = d["deaths"].sum()
low, high = stats.chi2.ppf(0.025, 2 * total) / 2 / n, stats.chi2.ppf(0.975, 2 * total + 2) / 2 / n
print(f"{low:.2f} to {high:.2f}")</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>one 0.0058, any 0.8012
0.61 to 0.81</code></pre>
  </div>
</div>
<p>The probability is only 0.58%. But we did not choose this corps and year in advance. Among 280 corps-years, the probability that <strong>at least one</strong> has four or more deaths is 80%. One such year somewhere is expected, even if nothing is wrong. This is the most useful lesson of the model: it shows what chance alone can do.</p>
<p>The last line gives a 95% interval for the common rate: 0.61 to 0.81 deaths per corps-year. It assumes one common rate, which step 7 puts in doubt.</p>

<h2 id="report">Step 10: The report</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">Methods and result in one paragraph</p>
  <p>We analysed deaths from horse kicks in 14 corps of the Prussian army from 1875 to 1894 (280 corps-years, 196 deaths). The mean was 0.70 deaths per corps-year and the variance 0.76. The distribution of the counts was close to a Poisson distribution, and a dispersion test did not detect extra variation (D = 304.0, df = 279, p = 0.145), although its power against a variance 10% above the mean was only 32%. Totals differed between corps (chi-square 27.3, df = 13, p = 0.011) and between years (37.5, df = 19, p = 0.007), so one common rate is not a full description. In the ten corps of similar composition (200 corps-years) the mean was 0.610 and the variance 0.611.</p>
</div>

<h2 id="limits">Step 11: What the result does not show</h2>
  <ul>
    <li><strong>Why the corps differ.</strong> The file has no numbers of soldiers or horses. Different size and different risk cannot be separated.</li>
    <li><strong>Why the years differ.</strong> Changes in the army, in training or in the recording of deaths would all look the same here.</li>
    <li><strong>That the deaths were independent.</strong> The totals of a year cannot show whether two deaths came from the same event.</li>
    <li><strong>That other rare events are Poisson.</strong> Infections spread and accidents can come in groups. Check the variance and the groups each time. If the rate depends on known variables, use a model with predictors: see <a href="/modeling/extensions/glm/">Generalized Linear Models</a>.</li>
  </ul>

<h2 id="practice">Check yourself</h2>
<details class="clab-answer">
  <summary>1. A hospital counts falls per ward and month. The mean is 2.0 and the variance 5.0. What does this suggest?</summary>
  <p>The variance is 2.5 times the mean, so one Poisson distribution is doubtful. Wards may differ in size or risk, or falls may come in groups. Compare falls per patient-day, ward by ward.</p>
</details>
<details class="clab-answer">
  <summary>2. The model with λ = 0.70 gives the probability 0.497 for a corps-year without deaths. How many such corps-years do you expect among 280?</summary>
  <p>280 × 0.4966 = 139.0. We observed 144.</p>
</details>
<details class="clab-answer">
  <summary>3. Someone says: “The dispersion test gave p = 0.145, so the deaths follow a Poisson distribution.” What is wrong?</summary>
  <p>A large p-value does not prove the model. The test has little power against small differences, and the tests for corps and years did find differences.</p>
</details>

<h2 id="references">References</h2>
<ul>
  <li>Bortkiewicz L von (1898). <em>Das Gesetz der kleinen Zahlen</em>. Leipzig: Teubner. § 12, example 4.</li>
  <li>Preece DA, Ross GJS, Kirby SPJ (1988). Bortkewitsch’s horse-kicks and the generalised linear model. <em>The Statistician</em> 37(3), 313–318. doi:10.2307/2348169</li>
  <li>Data: table VonBort in the R package vcd. The counts of the ten corps agree with the transcription of § 12 published by the University of York. We changed the order and the names of the columns.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/probability/distributions/poisson-distribution/">← Poisson distribution</a>
    <a class="btn" href="/probability/summary/">Probability summary →</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
