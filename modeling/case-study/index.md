---
layout: default
title: "Case Study: Predicting the Sex of Penguins with Logistic Regression"
description: "A complete logistic regression with real penguin data: question, model, checks, cross-validation by nest, sensitivity analyses and report, in R and Python."
permalink: /modeling/case-study/
sidebar: false
learning_resource: true
translation_pair: modeling-case-study
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">Modeling</span>
      <span class="badge">Case study</span>
      <span class="badge">R and Python</span>
    </div>
    <h1>Case Study: Predicting the Sex of Penguins with Logistic Regression</h1>
    <p><a href="/ar/modeling/case-study/" lang="ar" dir="rtl">اقرأ بالعربية: دراسة حالة: التنبؤ بجنس البطاريق بالانحدار اللوجستي</a></p>
    <p class="lead">From a yes-or-no question to a model that is tested on birds it has never seen: data, fit, checks, honest evaluation and report.</p>
    <p class="muted-mini">The data are real: 146 Adélie penguins near Palmer Station, Antarctica, measured from 2007 to 2009.</p>
    <noscript><p class="muted-mini">Without JavaScript the R and Python versions appear one below the other.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/modeling/">Statistical Modeling</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="On this page"><details><summary>On this page</summary><ol>
  <li><a href="#question">Step 1: The question</a></li>
  <li><a href="#data">Step 2: The data and the design</a></li>
  <li><a href="#look">Step 3: Look at the measurements</a></li>
  <li><a href="#method">Step 4: The method</a></li>
  <li><a href="#fit">Step 5: Fit the model</a></li>
  <li><a href="#check">Step 6: Check the model</a></li>
  <li><a href="#new">Step 7: How well does it work for new nests?</a></li>
  <li><a href="#choices">Step 8: Does the answer depend on our choices?</a></li>
  <li><a href="#report">Step 9: The report</a></li>
  <li><a href="#limits">Step 10: What the result does not show</a></li>
  <li><a href="#practice">Check yourself</a></li>
  <li><a href="#references">References</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="question">Step 1: The question</h2>
<p>Male and female Adélie penguins look alike. The surest way to tell them apart is a blood test. Measuring a bird is easier. We ask:</p>
<p><strong>How well can the sex of an adult Adélie penguin be predicted from the length and depth of its bill and its body mass, for birds from new nests?</strong></p>
<p>This is a question about <strong>prediction</strong>. We do not ask why the sexes differ. The words “from new nests” decide how the model must be tested. See <a href="/modeling/foundations/prediction-vs-explanation/">Prediction vs Explanation</a>.</p>

<h2 id="data">Step 2: The data and the design</h2>
<p>These are the penguins of the <a href="/applied-statistics/case-study/">first case study</a>, now with the bill and flipper measurements. The file has one row per bird, 152 in total.</p>
  <ul>
    <li><a href="/modeling/case-study/adelie-sex.csv" download>Data: adelie-sex.csv</a></li>
    <li><a href="/modeling/case-study/case-study.R" download>R script: case-study.R</a></li>
    <li><a href="/modeling/case-study/case-study.py" download>Python script: case-study.py</a></li>
  </ul>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>url &lt;- "https://easystatisticsacademy.com/modeling/case-study/adelie-sex.csv"
d &lt;- read.csv(url, na.strings = "")
colSums(is.na(d))
d &lt;- d[!is.na(d$sex), ]
d$male &lt;- as.integer(d$sex == "male")
d$mass_100g &lt;- d$mass_g / 100
d$id &lt;- paste(d$year, d$nest)
table(d$sex)
length(unique(d$id))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>      year     island       nest        sex  length_mm   depth_mm flipper_mm 
         0          0          0          6          1          1          1 
    mass_g 
         1 

female   male 
    73     73 
[1] 74</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

url = "https://easystatisticsacademy.com/modeling/case-study/adelie-sex.csv"
d = pd.read_csv(url)
print(d.isna().sum())
d = d.dropna(subset=["sex"]).copy()
d["male"] = (d["sex"] == "male").astype(int)
d["mass_100g"] = d["mass_g"] / 100
d["id"] = d["year"].astype(str) + " " + d["nest"]
print(d["sex"].value_counts())
print(d["id"].nunique())</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>year          0
island        0
nest          0
sex           6
length_mm     1
depth_mm      1
flipper_mm    1
mass_g        1
dtype: int64
sex
male      73
female    73
Name: count, dtype: int64
74</code></pre>
  </div>
</div>
<p>The sex is unknown for 6 birds, so they cannot be used. The other 146 birds have all measurements: 73 females and 73 males from 74 nests. In 72 nests both partners are included, in two nests only one.</p>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">What the design tells us</p>
  <ul>
    <li><strong>Half of the birds are male by design</strong>, because pairs were sampled. Guessing is right in 50% of cases.</li>
    <li><strong>Partners are not independent.</strong> If one bird of a nest is male, the other is female. When we test the model, the two must stay together.</li>
  </ul>
</div>

<h2 id="look">Step 3: Look at the measurements</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>x &lt;- c("length_mm", "depth_mm", "mass_g")
round(sapply(split(d[x], d$sex), colMeans), 1)
round(sapply(split(d[x], d$sex), function(g) sapply(g, sd)), 1)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>          female   male
length_mm   37.3   40.4
depth_mm    17.6   19.1
mass_g    3368.8 4043.5
          female  male
length_mm    2.0   2.3
depth_mm     0.9   1.0
mass_g     269.4 346.8</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>x = ["length_mm", "depth_mm", "mass_g"]
print(d.groupby("sex")[x].mean().T.round(1))
print(d.groupby("sex")[x].std().T.round(1))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>sex        female    male
length_mm    37.3    40.4
depth_mm     17.6    19.1
mass_g     3368.8  4043.5
sex        female   male
length_mm     2.0    2.3
depth_mm      0.9    1.0
mass_g      269.4  346.8</code></pre>
  </div>
</div>
<p>Males are larger on average in all three measurements. The groups differ by about 1.5 standard deviations in the length and depth of the bill and by a little more than two in body mass.</p>
<svg viewBox="0 0 360 262" role="img" aria-labelledby="cs2-t cs2-d" direction="ltr" style="display:block;width:100%;max-width:560px;height:auto;margin:1rem auto" font-size="12" fill="#102a43"><title id="cs2-t">Bill depth and body mass of 146 penguins</title><desc id="cs2-d">Scatterplot. Males lie mostly at the upper right, females at the lower left, with an overlap in the middle. One female has an unusually deep bill.</desc><line x1="46" x2="342" y1="174.6" y2="174.6" stroke="#dce7ec"/><text x="40" y="178.6" text-anchor="end">16</text><line x1="46" x2="342" y1="123.7" y2="123.7" stroke="#dce7ec"/><text x="40" y="127.7" text-anchor="end">18</text><line x1="46" x2="342" y1="72.9" y2="72.9" stroke="#dce7ec"/><text x="40" y="76.9" text-anchor="end">20</text><line x1="46" x2="342" y1="22.0" y2="22.0" stroke="#dce7ec"/><text x="40" y="26.0" text-anchor="end">22</text><text x="75.6" y="218" text-anchor="middle">3000</text><text x="149.6" y="218" text-anchor="middle">3500</text><text x="223.6" y="218" text-anchor="middle">4000</text><text x="297.6" y="218" text-anchor="middle">4500</text><line x1="46" x2="342" y1="200" y2="200" stroke="#102a43"/><circle cx="186.6" cy="105.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="191.2" y="136.2" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><rect x="109.8" y="120.9" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><rect x="139.4" y="87.9" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="171.8" cy="57.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="165.3" y="126.0" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="323.5" cy="83.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="102.4" y="131.1" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="194.0" cy="42.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="282.8" cy="44.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="176.4" y="126.0" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><rect x="139.4" y="95.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="297.6" cy="55.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="120.9" y="110.7" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="253.2" cy="34.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="132.0" y="113.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="164.4" cy="105.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="191.2" y="90.4" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="216.2" cy="121.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="194.0" cy="144.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="191.2" y="98.0" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="157.0" cy="108.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="102.4" y="123.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><rect x="95.0" y="105.7" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="216.2" cy="100.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="109.8" y="154.0" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="208.8" cy="121.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="117.2" y="126.0" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="208.8" cy="100.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="120.9" y="146.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="245.8" cy="44.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="216.2" cy="72.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="154.2" y="108.2" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><rect x="117.2" y="87.9" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="319.8" cy="95.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="95.0" y="120.9" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="208.8" cy="113.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="87.6" y="108.2" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="282.8" cy="80.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="72.8" y="148.9" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="312.4" cy="103.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="138.5" cy="98.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="139.4" y="123.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="245.8" cy="42.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="146.8" y="128.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="268.0" cy="100.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="139.4" y="123.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="231.0" cy="85.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="58.0" y="118.4" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="179.2" cy="108.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="154.2" y="133.6" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="194.0" cy="103.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="50.6" y="156.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="186.6" cy="95.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="95.0" y="148.9" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="282.8" cy="44.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="161.6" y="146.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="231.0" cy="118.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="50.6" y="143.8" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="216.2" cy="123.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="124.6" y="166.7" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="238.4" cy="95.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="80.2" y="156.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="290.2" cy="88.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="161.6" y="95.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="208.8" cy="113.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="154.2" y="141.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="245.8" cy="100.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="176.4" y="133.6" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="260.6" cy="111.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="176.4" y="151.4" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="208.8" cy="88.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="154.2" y="169.2" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="223.6" cy="95.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="102.4" y="141.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="327.2" cy="133.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="191.2" y="100.6" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="253.2" cy="88.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="124.6" y="126.0" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="157.0" cy="65.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="194.0" cy="85.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="146.8" y="105.7" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="216.2" cy="93.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="161.6" y="100.6" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><rect x="154.2" y="120.9" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="268.0" cy="121.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="132.0" y="143.8" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="290.2" cy="121.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="117.2" y="138.7" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="268.0" cy="100.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="176.4" y="105.7" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="275.4" cy="111.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="58.0" y="169.2" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="238.4" cy="111.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="180.1" y="123.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="330.9" cy="72.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="83.9" y="171.8" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="260.6" cy="72.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="61.7" y="105.7" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="157.0" cy="100.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="183.8" y="141.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="208.8" cy="72.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="98.7" y="146.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="338.3" cy="98.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="194.9" y="159.1" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="312.4" cy="65.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="102.4" y="128.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="264.3" cy="85.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="206.0" y="52.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="234.7" cy="116.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="58.0" y="146.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="190.3" cy="60.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="124.6" y="146.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="123.7" cy="108.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="95.0" y="141.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="149.6" cy="77.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="139.4" y="146.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="205.1" cy="111.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="80.2" y="174.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="223.6" cy="98.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="113.5" y="131.1" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="268.0" cy="116.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="80.2" y="143.8" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="223.6" cy="123.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="120.9" y="123.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="149.6" cy="93.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="146.8" y="108.2" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="293.9" cy="111.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="135.7" y="131.1" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="208.8" cy="136.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="98.7" y="133.6" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="219.9" cy="70.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="132.0" y="159.1" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="260.6" cy="126.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="132.0" y="143.8" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="145.9" cy="144.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="80.2" y="184.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="182.9" cy="149.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="72.8" y="151.4" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="171.8" cy="105.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="260.6" cy="108.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="143.1" y="110.7" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><rect x="139.4" y="126.0" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="186.6" cy="121.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="176.4" y="143.8" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="223.6" cy="111.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="208.8" cy="55.1" r="8" fill="none" stroke="#b42318" stroke-width="1.6"/><text x="194" y="236" text-anchor="middle">Body mass (g)</text><text x="12" y="111" text-anchor="middle" transform="rotate(-90 12 111)">Bill depth (mm)</text><circle cx="130" cy="250" r="3.2" fill="#0f766e"/><text x="140" y="254">Male</text><rect x="207" y="247.2" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><text x="220" y="254">Female</text></svg>
<p>No single line separates the groups perfectly, but two measurements together already do better than one. The red ring marks a female that we will meet again in step 6.</p>

<h2 id="method">Step 4: The method</h2>
<p>The outcome has two categories, so we use <a href="/modeling/extensions/logistic-regression/">logistic regression</a>. It gives every bird a probability of being male, not only a yes or no. We enter mass in units of 100 grams, because one gram is too small a step to interpret.</p>
<p>The model has three slopes, and the smaller group has 73 birds. That is enough for a simple model, but not for a long search among many models. In your own study, write the choice of predictors down before you see any result.</p>

<h2 id="fit">Step 5: Fit the model</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>fit &lt;- glm(male ~ length_mm + depth_mm + mass_100g, family = binomial, data = d)
round(coef(summary(fit)), 3)
round(exp(cbind(OR = coef(fit), confint.default(fit)))[-1, ], 2)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>            Estimate Std. Error z value Pr(&gt;|z|)
(Intercept)  -85.088     17.812  -4.777    0.000
length_mm      0.840      0.238   3.536    0.000
depth_mm       1.306      0.424   3.081    0.002
mass_100g      0.779      0.197   3.957    0.000
            OR 2.5 % 97.5 %
length_mm 2.32  1.45   3.69
depth_mm  3.69  1.61   8.47
mass_100g 2.18  1.48   3.21</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>formula = "male ~ length_mm + depth_mm + mass_100g"
fit = smf.logit(formula, d).fit(disp=0)
print(pd.DataFrame({"b": fit.params, "se": fit.bse, "z": fit.tvalues}).round(3))
odds = np.exp(fit.conf_int().set_axis(["low", "high"], axis=1))
odds.insert(0, "OR", np.exp(fit.params))
print(odds.iloc[1:].round(2))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>                b      se      z
Intercept -85.088  17.812 -4.777
length_mm   0.840   0.238  3.536
depth_mm    1.306   0.424  3.081
mass_100g   0.779   0.197  3.957
             OR   low  high
length_mm  2.32  1.45  3.69
depth_mm   3.69  1.61  8.47
mass_100g  2.18  1.48  3.21</code></pre>
  </div>
</div>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Odds ratios with 95% intervals">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Odds ratios with confidence intervals</caption>
      <thead><tr><th scope="col">One step more</th><th scope="col">Odds ratio</th><th scope="col">95% interval</th></tr></thead>
      <tbody>
        <tr><th scope="row">Bill length, 1 mm</th><td>2.32</td><td>1.45 to 3.69</td></tr>
        <tr><th scope="row">Bill depth, 1 mm</th><td>3.69</td><td>1.61 to 8.47</td></tr>
        <tr><th scope="row">Body mass, 100 g</th><td>2.18</td><td>1.48 to 3.21</td></tr>
      </tbody>
    </table>
  </div>
  <ul>
    <li><strong>Interpretation.</strong> Compare two birds with the same bill depth and mass. If one bill is 1 mm longer, the odds that this bird is male are 2.32 times as high. See <a href="/modeling/extensions/interpreting-logistic-coefficients/">Interpreting Logistic Coefficients</a>.</li>
    <li><strong>Do not rank the predictors by these numbers.</strong> Bill depth varies by only about 1 mm within a sex, bill length by about 2 mm. One millimetre is a large step for the first and a small one for the second.</li>
    <li><strong>One bird.</strong> For a bill of 39 mm by 18.5 mm and 3,700 g the model gives a probability of 0.66 of being male.</li>
  </ul>
<p>The intervals treat all birds as independent. This is not quite true for partners, so read them as approximate.</p>

<h2 id="check">Step 6: Check the model</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>curved &lt;- update(fit, . ~ . + I(length_mm^2) + I(depth_mm^2) + I(mass_100g^2))
test &lt;- anova(fit, curved, test = "Chisq")
round(c(chisq = test$Deviance[2], p = test[2, "Pr(&gt;Chi)"]), 3)
group &lt;- cut(fitted(fit), c(0, 0.2, 0.8, 1))
data.frame(birds = as.vector(table(group)),
           expected = round(as.vector(tapply(fitted(fit), group, sum)), 1),
           males = as.vector(tapply(d$male, group, sum)))
d[which.max(abs(residuals(fit, "pearson"))), c("year", "nest", "sex", x)]
round(max(ifelse(d$male == 1, 0, fitted(fit))), 3)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>chisq     p 
2.740 0.434 
  birds expected males
1    62      2.1     1
2    23     11.2    13
3    61     59.7    59
    year nest    sex length_mm depth_mm mass_g
115 2009  N61 female      39.6     20.7   3900
[1] 0.996</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>curved = smf.logit(formula + " + I(length_mm**2) + I(depth_mm**2) + I(mass_100g**2)", d).fit(disp=0, maxiter=200)
chisq = 2 * (curved.llf - fit.llf)
print(round(chisq, 3), round(stats.chi2.sf(chisq, 3), 3))
fitted = fit.predict(d)
group = pd.cut(fitted, [0, 0.2, 0.8, 1])
print(pd.DataFrame({"birds": fitted.groupby(group, observed=True).size(),
                    "expected": fitted.groupby(group, observed=True).sum().round(1),
                    "males": d["male"].groupby(group, observed=True).sum()}))
pearson = (d["male"] - fitted) / np.sqrt(fitted * (1 - fitted))
odd = pearson.abs().idxmax()
print(d.loc[[odd], ["year", "nest", "sex"] + x])
print(round(fitted[d["male"] == 0].max(), 3))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>2.74 0.434
            birds  expected  males
(0.0, 0.2]     62       2.1      1
(0.2, 0.8]     23      11.2     13
(0.8, 1.0]     61      59.7     59
     year nest     sex  length_mm  depth_mm  mass_g
114  2009  N61  female       39.6      20.7  3900.0
0.996</code></pre>
  </div>
</div>
  <ul>
    <li><strong>Curvature.</strong> The model assumes that the log-odds change along a straight line. Adding the squares of all three measurements improves the fit only as much as chance would (χ² = 2.74 with 3 degrees of freedom, p = 0.43).</li>
    <li><strong>Probabilities.</strong> Among the 62 birds with a probability up to 0.2 the model expects 2.1 males, and there is 1. In the middle it expects 11.2 of 23 and there are 13, at the top 59.7 of 61 and there are 59. This agrees well, but these are the birds the model was fitted to.</li>
    <li><strong>One strange bird.</strong> A female from nest N61 in 2009 has a bill depth of 20.7 mm and weighs 3,900 g. The model gives her a probability of 0.996 of being male. The data cannot tell us whether she is an unusual bird or whether a value was recorded wrongly. We keep her and check in step 8 what she changes.</li>
  </ul>

<h2 id="new">Step 7: How well does it work for new nests?</h2>
<p>We leave out one nest at a time, fit the model to all others and predict the birds of this nest. This is <a href="/machine-learning/cross-validation/repeated-and-grouped-cross-validation/">cross-validation by groups</a>. No bird is predicted by a model that has seen it or its partner.</p>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>new &lt;- numeric(nrow(d))
for (k in unique(d$id)) {
  part &lt;- update(fit, data = d[d$id != k, ])
  new[d$id == k] &lt;- predict(part, d[d$id == k, ], type = "response")
}
auc &lt;- function(p, y) mean(outer(p[y == 1], p[y == 0], "&gt;") + 0.5 * outer(p[y == 1], p[y == 0], "=="))
result &lt;- function(p, y) round(c(accuracy = mean((p &gt; 0.5) == y), AUC = auc(p, y), Brier = mean((p - y)^2)), 3)
rbind(same_birds = result(fitted(fit), d$male), new_nests = result(new, d$male))
table(sex = d$sex, called = ifelse(new &gt; 0.5, "male", "female"))
sure &lt;- new &lt; 0.1 | new &gt; 0.9
c(sure = sum(sure), wrong = sum((new[sure] &gt; 0.5) != d$male[sure]))
pair &lt;- merge(data.frame(id = d$id, m = new)[d$male == 1, ], data.frame(id = d$id, f = new)[d$male == 0, ])
c(pairs = nrow(pair), male_higher = sum(pair$m &gt; pair$f))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>           accuracy   AUC Brier
same_birds    0.918 0.980 0.052
new_nests     0.911 0.973 0.060
        called
sex      female male
  female     66    7
  male        6   67
 sure wrong 
  113     2 
      pairs male_higher 
         72          72 </code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>new = pd.Series(index=d.index, dtype=float)
for k in d["id"].unique():
    part = smf.logit(formula, d[d["id"] != k]).fit(disp=0)
    new[d["id"] == k] = part.predict(d[d["id"] == k])

def result(p, y):
    auc = stats.mannwhitneyu(p[y == 1], p[y == 0]).statistic / ((y == 1).sum() * (y == 0).sum())
    return [round(float(v), 3) for v in (((p &gt; 0.5) == y).mean(), auc, ((p - y) ** 2).mean())]

print("same birds", result(fitted, d["male"]))
print("new nests ", result(new, d["male"]))
print(pd.crosstab(d["sex"], np.where(new &gt; 0.5, "male", "female"), colnames=["called"]))
sure = (new &lt; 0.1) | (new &gt; 0.9)
print(sure.sum(), ((new[sure] &gt; 0.5) != d["male"][sure]).sum())
pair = d.assign(new=new).pivot(index="id", columns="sex", values="new").dropna()
print(len(pair), (pair["male"] &gt; pair["female"]).sum())</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>same birds [0.918, 0.98, 0.052]
new nests  [0.911, 0.973, 0.06]
called  female  male
sex                 
female      66     7
male         6    67
113 2
72 72</code></pre>
  </div>
</div>
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Performance on the same birds and on new nests">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>Performance on the same birds and on new nests</caption>
      <thead><tr><th scope="col">Birds</th><th scope="col">Accuracy</th><th scope="col">AUC</th><th scope="col">Brier score</th></tr></thead>
      <tbody>
        <tr><th scope="row">Guessing</th><td>0.500</td><td>0.500</td><td>0.250</td></tr>
        <tr><th scope="row">Same birds</th><td>0.918</td><td>0.980</td><td>0.052</td></tr>
        <tr><th scope="row">New nests</th><td>0.911</td><td>0.973</td><td>0.060</td></tr>
      </tbody>
    </table>
  </div>
  <ul>
    <li><strong>Accuracy.</strong> 133 of 146 birds are classified correctly, 91.1%. The Wilson interval from 85.4% to 94.7% is a rough guide to the uncertainty.</li>
    <li><strong>Honest and dishonest numbers are close here</strong>, because the model is simple and nothing was selected. With many predictors the gap would be larger.</li>
    <li><strong>Probabilities are more useful than labels.</strong> For 113 birds the probability is below 0.1 or above 0.9, and only 2 of these are wrong. The other 33 birds contain 11 of the 13 errors. For them a blood test is worth the effort.</li>
    <li><strong>Pairs are easier.</strong> If both partners are measured, call the one with the higher probability male. This was right in all 72 pairs. It uses extra knowledge: a pair has one male and one female.</li>
  </ul>
<p>The measures are explained in <a href="/machine-learning/evaluation-metrics/roc-auc-and-thresholds/">ROC, AUC and Choosing a Threshold</a>.</p>

<h2 id="choices">Step 8: Does the answer depend on our choices?</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>odd &lt;- which.max(abs(residuals(fit, "pearson")))
round(exp(coef(update(fit, data = d[-odd, ])))[-1], 2)
early &lt;- update(fit, data = d[d$year &lt; 2009, ])
late &lt;- d[d$year == 2009, ]
result(predict(early, late, type = "response"), late$male)
round(coef(summary(update(fit, . ~ . + flipper_mm)))["flipper_mm", ], 3)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>length_mm  depth_mm mass_100g 
     3.20      7.65      2.77 
accuracy      AUC    Brier 
   0.865    0.972    0.092 
  Estimate Std. Error    z value   Pr(&gt;|z|) 
    -0.036      0.061     -0.586      0.558 </code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>without = smf.logit(formula, d.drop(index=odd)).fit(disp=0)
print(np.exp(without.params.iloc[1:]).round(2))
early = smf.logit(formula, d[d["year"] &lt; 2009]).fit(disp=0)
late = d[d["year"] == 2009]
print(result(early.predict(late), late["male"]))
more = smf.logit(formula + " + flipper_mm", d).fit(disp=0)
print(round(more.params["flipper_mm"], 3), round(more.bse["flipper_mm"], 3), round(more.pvalues["flipper_mm"], 3))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>length_mm    3.20
depth_mm     7.65
mass_100g    2.77
dtype: float64
[0.865, 0.972, 0.092]
-0.036 0.061 0.558</code></pre>
  </div>
</div>
  <ul>
    <li><strong>Without the strange female</strong> the odds ratio for bill depth rises from 3.69 to 7.65, that for bill length from 2.32 to 3.20 and that for mass from 2.18 to 2.77. One bird out of 146 matters a great deal for the coefficients. The direction of all three stays the same. We report the result with her, and say so.</li>
    <li><strong>Another year.</strong> A model fitted to 2007 and 2008 classifies 45 of the 52 birds of 2009 correctly (86.5%). It ranks the birds as well as before (AUC 0.972), but its probabilities are less accurate: the Brier score is 0.092.</li>
    <li><strong>Flipper length</strong> adds nothing visible once the other three are in the model (coefficient −0.036, standard error 0.061, p = 0.56).</li>
  </ul>

<h2 id="report">Step 9: The report</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">Methods and result in one paragraph</p>
  <p>We fitted a logistic regression for the sex of 146 adult Adélie penguins (73 males) from 74 nests near Palmer Station, Antarctica (2007–2009), with bill length, bill depth and body mass as predictors. Six birds of unknown sex were left out. The odds of being male were 2.32 times as high per mm of bill length (95% CI 1.45 to 3.69), 3.69 times per mm of bill depth (1.61 to 8.47) and 2.18 times per 100 g of mass (1.48 to 3.21). In cross-validation that left out one nest at a time, 133 of 146 birds (91.1%) were classified correctly; the AUC was 0.973 and the Brier score 0.060. A model fitted to 2007 and 2008 classified 45 of 52 birds of 2009 correctly. One female with unusually male measurements was kept; without her all three odds ratios were larger.</p>
</div>

<h2 id="limits">Step 10: What the result does not show</h2>
  <ul>
    <li><strong>Other places.</strong> All nests come from three islands and three seasons, and they were not described as a random sample. A model for other colonies must be tested there.</li>
    <li><strong>Other times and ages.</strong> Body mass changes during the breeding season, and the birds were adults at the one-egg stage. The model is not for chicks and not for another season of the year.</li>
    <li><strong>Another share of males.</strong> Half of these birds are male. In a group with a different share, the probabilities must be recalculated.</li>
    <li><strong>Causes.</strong> A useful predictor is not a cause. A heavy meal does not turn a female into a male, but it does raise her predicted probability.</li>
  </ul>

<h2 id="practice">Check yourself</h2>
<details class="clab-answer">
  <summary>1. A colleague uses 10 random folds of birds instead of leaving out nests. What could go wrong?</summary>
  <p>The partner of a test bird would often be in the training part. The two are related, so the test would no longer imitate a new nest. Here the difference may be small, but you cannot know that in advance.</p>
</details>
<details class="clab-answer">
  <summary>2. May we say that the probability of being male is 2.32 times as high when the bill is 1 mm longer?</summary>
  <p>No. The odds are 2.32 times as high. A probability of 0.50 means odds of 1. The new odds of 2.32 correspond to a probability of 2.32/3.32 = 0.70, which is 1.4 times as high.</p>
</details>
<details class="clab-answer">
  <summary>3. Another team compares 30 models on these birds and reports the best cross-validated accuracy, 95%. Is their model better?</summary>
  <p>We cannot tell. The best of 30 results is too good on average. They need <a href="/machine-learning/cross-validation/nested-cross-validation/">nested cross-validation</a> or new birds.</p>
</details>

<h2 id="references">References</h2>
<ul>
  <li>Gorman KB, Williams TD, Fraser WR (2014). Ecological sexual dimorphism and environmental variability within a community of Antarctic penguins (genus <em>Pygoscelis</em>). <em>PLoS ONE</em> 9(3), e90081. doi:10.1371/journal.pone.0090081</li>
  <li>Horst AM, Hill AP, Gorman KB (2022). Palmer Archipelago penguins data in the palmerpenguins R package: an alternative to Anderson’s irises. <em>The R Journal</em> 14(1), 244–254. doi:10.32614/RJ-2022-020</li>
  <li>Data: package palmerpenguins, file penguins_raw, licence CC0. Collected by Kristen Gorman with the Palmer Station Long Term Ecological Research program. We kept the Adélie rows and eight columns. The original file calls the bill “culmen”.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/modeling/extensions/">← Modeling extensions</a>
    <a class="btn" href="/machine-learning/cross-validation/">Cross-validation →</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
