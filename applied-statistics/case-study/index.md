---
layout: default
title: "Case Study: From a Question to a Report with Real Paired Data"
description: "A complete analysis of real data on Adélie penguin pairs: question, design, method, checks, estimate, sensitivity analyses and report, in R and Python."
permalink: /applied-statistics/case-study/
sidebar: false
learning_resource: true
translation_pair: applied-case-study
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">Applied Statistics</span>
      <span class="badge">Case study</span>
      <span class="badge">R and Python</span>
    </div>
    <h1>Case Study: From a Question to a Report</h1>
    <p><a href="/ar/applied-statistics/case-study/" lang="ar" dir="rtl">اقرأ بالعربية: دراسة حالة من السؤال إلى التقرير</a></p>
    <p class="lead">One question, one real data set, and every step of the analysis: design, method, checks, estimate, sensitivity analyses and report.</p>
    <p class="muted-mini">The data are real: 76 nests of Adélie penguins near Palmer Station, Antarctica, observed from 2007 to 2009.</p>
    <noscript><p class="muted-mini">Without JavaScript the R and Python versions appear one below the other.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/applied-statistics/">Applied Statistics</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="On this page"><details><summary>On this page</summary><ol>
  <li><a href="#question">Step 1: The question</a></li>
  <li><a href="#data">Step 2: The data and the design</a></li>
  <li><a href="#pairs">Step 3: One row per pair</a></li>
  <li><a href="#method">Step 4: The method</a></li>
  <li><a href="#look">Step 5: Look at the differences</a></li>
  <li><a href="#estimate">Step 6: The estimate</a></li>
  <li><a href="#sensitivity">Step 7: Does the answer depend on our choices?</a></li>
  <li><a href="#report">Step 8: The report</a></li>
  <li><a href="#limits">Step 9: What the result does not show</a></li>
  <li><a href="#practice">Check yourself</a></li>
  <li><a href="#references">References</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="question">Step 1: The question</h2>
<p>Male Adélie penguins are usually heavier than females. We ask how large the difference is:</p>
<p><strong>In a breeding pair, how much heavier is the male than the female, on average?</strong></p>
<p>The question names the outcome (body mass in grams), the comparison (male and female of the same nest) and the quantity to estimate (the mean difference within pairs). It asks “how much” and not only “is there a difference”. See <a href="/applied-statistics/method-selection/research-questions/">Research Questions</a>.</p>

<h2 id="data">Step 2: The data and the design</h2>
<p>Before the season’s eggs were laid, the researchers marked study nests where a pair was present. When a nest had one egg, they captured both adults, weighed them and took a blood sample to determine the sex.</p>
<p>The file has one row per bird, for all 152 Adélie penguins of the published data:</p>
<ul>
  <li><a href="/applied-statistics/case-study/adelie-pairs.csv" download>Data: adelie-pairs.csv</a></li>
  <li><a href="/applied-statistics/case-study/case-study.R" download>R script: case-study.R</a></li>
  <li><a href="/applied-statistics/case-study/case-study.py" download>Python script: case-study.py</a></li>
</ul>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>url &lt;- "https://easystatisticsacademy.com/applied-statistics/case-study/adelie-pairs.csv"
d &lt;- read.csv(url, na.strings = "")
dim(d)
colSums(is.na(d))
table(table(paste(d$year, d$nest)))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>[1] 152   6
  year island   nest   bird    sex mass_g 
     0      0      0      0      6      1 

 2 
76 </code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import pandas as pd
from scipy import stats

url = "https://easystatisticsacademy.com/applied-statistics/case-study/adelie-pairs.csv"
d = pd.read_csv(url)
print(d.shape)
print(d.isna().sum())
print(d.groupby(["year", "nest"]).size().value_counts())</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>(152, 6)
year      0
island    0
nest      0
bird      0
sex       6
mass_g    1
dtype: int64
2    76
Name: count, dtype: int64</code></pre>
  </div>
</div>
<p>There are 76 nests with two birds each. The sex is missing for 6 birds and the mass for 1.</p>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">What the design tells us</p>
  <ul>
    <li><strong>The unit is the nest.</strong> The two birds of a nest belong together, so we have 76 pairs and not 152 independent birds.</li>
    <li><strong>The study is observational.</strong> Nobody can assign the sex of a bird.</li>
    <li><strong>The nests were chosen by the researchers.</strong> The description of the data does not mention a random selection.</li>
  </ul>
</div>

<h2 id="pairs">Step 3: One row per pair</h2>
<p>A difference can be computed only if both birds have a known sex and a known mass.</p>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>ok &lt;- d[!is.na(d$sex) &amp; !is.na(d$mass_g), ]
p &lt;- merge(ok[ok$sex == "male", ], ok[ok$sex == "female", ],
           by = c("year", "island", "nest"), suffixes = c("_m", "_f"))
p$diff &lt;- p$mass_g_m - p$mass_g_f
nrow(p)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>[1] 72</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>ok = d.dropna(subset=["sex", "mass_g"])
p = ok[ok["sex"] == "male"].merge(ok[ok["sex"] == "female"],
                                  on=["year", "island", "nest"], suffixes=("_m", "_f"))
p["diff"] = p["mass_g_m"] - p["mass_g_f"]
print(len(p))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>72</code></pre>
  </div>
</div>
<p>72 of 76 nests remain. The other four, all from 2007, are left out for these reasons: one bird was not captured, two nests have no blood sample, and one sex test failed. We return to them in step 7.</p>

<h2 id="method">Step 4: The method</h2>
<p>We go through the five questions of the <a href="/applied-statistics/method-selection/decision-framework/">Decision Framework</a>:</p>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Five questions of the decision framework and their answers for this study">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Question</th><th scope="col">Answer here</th></tr></thead>
<tbody>
<tr><th scope="row">Research question</th><td>Estimate a mean difference</td></tr>
<tr><th scope="row">Variables</th><td>Mass: numerical. Sex: two categories</td></tr>
<tr><th scope="row">Goal</th><td>Comparison</td></tr>
<tr><th scope="row">Structure</th><td>Paired: two birds per nest</td></tr>
<tr><th scope="row">Assumptions</th><td>Independent nests; the mean of the differences is approximately normal</td></tr>
</tbody>
</table>
</div>
<p>This leads to the <a href="/inference/classical-tests/paired-t-test/">paired t-test</a> and, more important here, to its <a href="/inference/confidence-intervals/ci-for-paired-mean-difference/">confidence interval</a>. The two-sample t-test is not suitable, because it assumes that the birds are independent of each other. The method follows from the design, so it can be chosen before looking at any result.</p>

<h2 id="look">Step 5: Look at the differences</h2>
<p>The method uses the differences only, so these are the values to check.</p>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>summary(p$diff)
sd(p$diff)
sum(p$diff &gt; 0)
cor(p$mass_g_m, p$mass_g_f)
hist(p$diff, breaks = seq(-190, 1610, 200))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>   Min. 1st Qu.  Median    Mean 3rd Qu.    Max. 
  -50.0   350.0   687.5   681.6   956.2  1600.0 
[1] 402.1289
[1] 69
[1] 0.1524221</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>print(p["diff"].describe())
print((p["diff"] &gt; 0).sum())
print(p["mass_g_m"].corr(p["mass_g_f"]))
# p["diff"].plot.hist(bins=range(-190, 1611, 200))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>count      72.000000
mean      681.597222
std       402.128865
min       -50.000000
25%       350.000000
50%       687.500000
75%       956.250000
max      1600.000000
Name: diff, dtype: float64
69
0.15242208699533383</code></pre>
  </div>
</div>
<svg viewBox="0 0 360 240" role="img" aria-labelledby="cs-fig-t cs-fig-d" direction="ltr" style="display:block;width:100%;max-width:560px;height:auto;margin:1rem auto" font-size="12" fill="#102a43"><title id="cs-fig-t">Differences within 72 pairs</title><desc id="cs-fig-d">Histogram of male minus female body mass in grams. Almost all differences are above zero; the mean is 682.</desc><line x1="40" x2="340" y1="190" y2="190" stroke="#dce7ec"/><text x="34" y="194" text-anchor="end">0</text><line x1="40" x2="340" y1="140" y2="140" stroke="#dce7ec"/><text x="34" y="144" text-anchor="end">5</text><line x1="40" x2="340" y1="90" y2="90" stroke="#dce7ec"/><text x="34" y="94" text-anchor="end">10</text><line x1="40" x2="340" y1="40" y2="40" stroke="#dce7ec"/><text x="34" y="44" text-anchor="end">15</text><rect x="40.5" y="160" width="32.3" height="30" fill="#7fb5b1"/><rect x="73.8" y="100" width="32.3" height="90" fill="#7fb5b1"/><rect x="107.2" y="90" width="32.3" height="100" fill="#7fb5b1"/><rect x="140.5" y="100" width="32.3" height="90" fill="#7fb5b1"/><rect x="173.8" y="30" width="32.3" height="160" fill="#7fb5b1"/><rect x="207.2" y="90" width="32.3" height="100" fill="#7fb5b1"/><rect x="240.5" y="110" width="32.3" height="80" fill="#7fb5b1"/><rect x="273.8" y="150" width="32.3" height="40" fill="#7fb5b1"/><rect x="307.2" y="160" width="32.3" height="30" fill="#7fb5b1"/><text x="71.7" y="206" text-anchor="middle">0</text><text x="155.0" y="206" text-anchor="middle">500</text><text x="238.3" y="206" text-anchor="middle">1000</text><text x="321.7" y="206" text-anchor="middle">1500</text><line x1="71.7" x2="71.7" y1="20" y2="190" stroke="#102a43" stroke-width="1.5"/><line x1="185.3" x2="185.3" y1="20" y2="190" stroke="#b42318" stroke-width="2" stroke-dasharray="5 3"/><text x="185.3" y="14" text-anchor="middle" fill="#b42318" font-weight="700">Mean 682</text><text x="190" y="228" text-anchor="middle">Male − female (grams)</text><text x="12" y="105" text-anchor="middle" transform="rotate(-90 12 105)">Pairs</text></svg>
<p>The male is heavier in 69 of 72 pairs, equal in one and lighter in two. The differences are spread widely, from −50 to 1,600 grams, with one peak, no strong skewness and no isolated value. With 72 pairs, the mean is close to normally distributed, and the t-interval is reasonable.</p>
<p>The masses of partners are only weakly related (correlation 0.15). Pairing therefore improves the precision only a little. It is still the right analysis, because it follows the design.</p>

<h2 id="estimate">Step 6: The estimate</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>t.test(p$mass_g_m, p$mass_g_f, paired = TRUE)
100 * mean(p$diff) / mean(p$mass_g_f)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>	Paired t-test

data:  p$mass_g_m and p$mass_g_f
t = 14.382, df = 71, p-value &lt; 2.2e-16
alternative hypothesis: true mean difference is not equal to 0
95 percent confidence interval:
 587.1016 776.0929
sample estimates:
mean difference 
       681.5972 

[1] 20.22252</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>result = stats.ttest_rel(p["mass_g_m"], p["mass_g_f"])
print(p["diff"].mean(), result.statistic, result.df, result.pvalue)
print(result.confidence_interval())
print(100 * p["diff"].mean() / p["mass_g_f"].mean())</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>681.5972222222222 14.382315509105805 71 1.0027352874458333e-22
ConfidenceInterval(low=np.float64(587.1015716483253), high=np.float64(776.0928727961191))
20.222519831049755</code></pre>
  </div>
</div>
<p>On average the male is 682 grams heavier than his partner, with a 95% confidence interval from 587 to 776 grams. This is 20% of the average female mass of 3,370 grams.</p>
<p>The p-value is about 10<sup>−22</sup>. It says that a mean difference of zero does not fit these data. It does not say how large the difference is. The estimate and its interval do. See <a href="/applied-statistics/effect-sizes/statistical-vs-practical-significance/">Statistical vs Practical Significance</a>.</p>

<h2 id="sensitivity">Step 7: Does the answer depend on our choices?</h2>
<p>A sensitivity analysis repeats the calculation with other reasonable choices, and here also with an unfavorable one.</p>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>ci &lt;- function(x) round(c(n = length(x), mean = mean(x), low = t.test(x)$conf.int[1],
                          high = t.test(x)$conf.int[2]))
t(sapply(split(p$diff, p$island), ci))
both &lt;- tapply(d$mass_g, paste(d$year, d$nest), function(m) abs(diff(m)))
left_out &lt;- both[!names(both) %in% paste(p$year, p$nest) &amp; !is.na(both)]
ci(c(p$diff, -left_out))
round(t.test(p$mass_g_m, p$mass_g_f)$conf.int[1:2])</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>           n mean low high
Biscoe    22  681 492  870
Dream     27  724 577  871
Torgersen 23  633 449  817
   n mean  low high 
  75  633  526  739 
[1] 580 783</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>def ci(x):
    low, high = stats.ttest_1samp(x, 0).confidence_interval()
    return len(x), round(x.mean()), round(low), round(high)

for island, g in p.groupby("island"):
    print(island, ci(g["diff"]))
both = d.groupby(["year", "nest"])["mass_g"].agg(lambda m: abs(m.iloc[1] - m.iloc[0]))
used = pd.MultiIndex.from_frame(p[["year", "nest"]])
left_out = both[~both.index.isin(used)].dropna()
print(ci(pd.concat([p["diff"], -left_out])))
welch = stats.ttest_ind(p["mass_g_m"], p["mass_g_f"], equal_var=False).confidence_interval()
print(round(welch.low), round(welch.high))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>Biscoe (22, 681, 492, 870)
Dream (27, 724, 577, 871)
Torgersen (23, 633, 449, 817)
(75, 633, 526, 739)
580 783</code></pre>
  </div>
</div>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Mean difference and 95% confidence interval under different choices">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Analysis</th><th scope="col">Pairs</th><th scope="col">Mean (g)</th><th scope="col">95% interval</th></tr></thead>
<tbody>
<tr><th scope="row">Main analysis</th><td>72</td><td>682</td><td>587 to 776</td></tr>
<tr><th scope="row">Biscoe only</th><td>22</td><td>681</td><td>492 to 870</td></tr>
<tr><th scope="row">Dream only</th><td>27</td><td>724</td><td>577 to 871</td></tr>
<tr><th scope="row">Torgersen only</th><td>23</td><td>633</td><td>449 to 817</td></tr>
<tr><th scope="row">Unfavorable case for omitted nests</th><td>75</td><td>633</td><td>526 to 739</td></tr>
<tr><th scope="row">Pairs ignored (wrong design)</th><td>72</td><td>682</td><td>580 to 783</td></tr>
</tbody>
</table>
</div>
<ul>
  <li><strong>Islands.</strong> The three estimates are similar and their intervals overlap widely.</li>
  <li><strong>Omitted nests.</strong> In three of the four nests both birds were weighed. The unfavorable case assumes that the female was the heavier bird in all three. For one of them we know that this is false, because the bird of known sex is a male and is heavier. Even so, the difference stays above 500 grams.</li>
  <li><strong>Pairs ignored.</strong> The interval is slightly wider. Here the wrong method does little harm, because partners are weakly related. We could not have known this in advance.</li>
</ul>

<h2 id="report">Step 8: The report</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">Methods and result in one paragraph</p>
  <p>We compared the body mass of male and female Adélie penguins within 72 breeding pairs near Palmer Station, Antarctica (2007–2009), at the one-egg stage. Four of 76 nests were left out because the sex or the mass of a bird was missing. Males were on average 682 g heavier than their partners (SD of the differences 402 g; 95% CI 587 to 776 g; paired t-test, t(71) = 14.38, p &lt; 0.001), which is 20% of the mean female mass. The male was the heavier bird in 69 of 72 pairs. The estimates for the three islands ranged from 633 to 724 g.</p>
</div>
<p>The paragraph gives the design, the number of pairs, the omitted cases, the estimate with its unit and interval, the test, and a comparison that a reader can picture. See <a href="/applied-statistics/reporting/writing-statistical-statements/">Writing Statistical Statements</a>.</p>

<h2 id="limits">Step 9: What the result does not show</h2>
<ul>
  <li><strong>Other places and years.</strong> The nests come from three islands and three seasons and were not described as a random sample. The interval covers random variation between nests, not this uncertainty.</li>
  <li><strong>Other times of the year.</strong> The body mass of penguins changes during the breeding season. The result belongs to the one-egg stage.</li>
  <li><strong>All pairs.</strong> The interval from 587 to 776 grams is for the mean. Single pairs differ much more: from −50 to 1,600 grams.</li>
  <li><strong>The reason.</strong> The data show that the masses differ. They do not explain why.</li>
</ul>

<h2 id="practice">Check yourself</h2>
<details class="clab-answer">
  <summary>1. A colleague reports n = 144 birds and uses a two-sample t-test. What is wrong?</summary>
  <p>The two birds of a nest are not independent. The analysis has 72 independent units, the pairs. The estimate stays 682 g, but the standard error comes from a formula for a different design.</p>
</details>
<details class="clab-answer">
  <summary>2. The standard error is 402/√72 = 47.4 g. It would be 51.4 g without pairing. Why is the gain so small?</summary>
  <p>Pairing helps through the correlation between partners, which is only 0.15 here. With a correlation of 0 there would be no gain. The <a href="/inference/classical-tests/paired-t-test/">paired t-test lesson</a> has a lab for this.</p>
</details>
<details class="clab-answer">
  <summary>3. May we write “95% of males are 587 to 776 g heavier than their partners”?</summary>
  <p>No. The interval is a statement about the mean difference. The single differences have a standard deviation of 402 g, so many pairs lie outside it.</p>
</details>

<h2 id="references">References</h2>
<ul>
  <li>Gorman KB, Williams TD, Fraser WR (2014). Ecological sexual dimorphism and environmental variability within a community of Antarctic penguins (genus <em>Pygoscelis</em>). <em>PLoS ONE</em> 9(3), e90081. doi:10.1371/journal.pone.0090081</li>
  <li>Horst AM, Hill AP, Gorman KB (2022). Palmer Archipelago penguins data in the palmerpenguins R package: an alternative to Anderson’s irises. <em>The R Journal</em> 14(1), 244–254. doi:10.32614/RJ-2022-020</li>
  <li>Data: package palmerpenguins, file penguins_raw, licence CC0. Collected by Kristen Gorman with the Palmer Station Long Term Ecological Research program. We kept the Adélie rows and six columns, and split the bird label (N1A1) into nest and bird.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/applied-statistics/">← Applied Statistics</a>
    <a class="btn" href="/applied-statistics/method-selection/decision-framework/">Method selection: Decision Framework →</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
