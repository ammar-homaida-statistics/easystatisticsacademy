---
layout: default
title: "Guide 1: From a CSV File to a Description in R and Python"
description: "Import a small CSV file in R and Python, find its five problems, clean it with a script and describe it, with the exact output of both languages."
permalink: /software/import-to-description/
sidebar: false
learning_resource: true
translation_pair: software-import-to-description
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">Software</span>
      <span class="badge">Guide 1</span>
      <span class="badge">R and Python</span>
    </div>
    <h1>From a CSV File to a Description in R and Python</h1>
    <p><a href="/ar/software/import-to-description/" lang="ar" dir="rtl">اقرأ بالعربية: من ملف CSV إلى الوصف في R وPython</a></p>
    <p class="lead">Import a file, check it, clean it with a script and describe it. Both languages follow the same six steps and give the same numbers.</p>
    <p class="muted-mini">The data are invented for this guide: 20 students, their course mode, weekly study hours and exam score.</p>
    <noscript><p class="muted-mini">Without JavaScript the R and Python versions appear one below the other.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/software/">Software overview</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="On this page"><details><summary>On this page</summary><ol>
  <li><a href="#start">Before you start</a></li>
  <li><a href="#import">Step 1: Import</a></li>
  <li><a href="#check">Step 2: Check</a></li>
  <li><a href="#clean">Step 3: Clean</a></li>
  <li><a href="#describe">Step 4: Describe one variable</a></li>
  <li><a href="#groups">Step 5: Describe groups</a></li>
  <li><a href="#save">Step 6: Save</a></li>
  <li><a href="#differences">Where R and Python differ</a></li>
  <li><a href="#practice">Check yourself</a></li>
  <li><a href="#references">References</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="start">Before you start</h2>
<p>You need R 4.0 or later, or Python 3 with pandas. No other package is used. The output below comes from R 4.3.3 and pandas 3.0.5.</p>
<ul>
  <li><a href="/software/import-to-description/study-habits.csv" download>Data: study-habits.csv</a></li>
  <li><a href="/software/import-to-description/import-to-description.R" download>R script: import-to-description.R</a></li>
  <li><a href="/software/import-to-description/import-to-description.py" download>Python script: import-to-description.py</a></li>
</ul>
<p>Open the file in a text editor first. These are the header and the first six rows:</p>
<pre class="clab-output" tabindex="0"><code>id,mode,hours,score
1,Online,6,71
2,Campus,9,78
3,Online,4,62
4,Campus,7,74
5,online,5,66
6,Campus,-99,81</code></pre>
<p>In the last row the study time is −99. The person who entered the data used −99 for “not recorded”. R and Python cannot know this.</p>

<h2 id="import">Step 1: Import</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>url &lt;- "https://easystatisticsacademy.com/software/import-to-description/study-habits.csv"
raw &lt;- read.csv(url)</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import pandas as pd

url = "https://easystatisticsacademy.com/software/import-to-description/study-habits.csv"
raw = pd.read_csv(url)</code></pre>
  </div>
</div>
<p>To work with a file on your computer, replace the address by the file name. Do not edit the original file. All changes belong in the script.</p>

<h2 id="check">Step 2: Check</h2>
<p>Ask five questions before any calculation: How many rows and columns are there? What type is each column? How many values are missing? Are the smallest and largest values possible? Which categories occur?</p>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>dim(raw)
str(raw)
colSums(is.na(raw))
summary(raw$hours)
table(raw$mode)
sum(duplicated(raw$id))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>[1] 21  4
'data.frame':	21 obs. of  4 variables:
 $ id   : int  1 2 3 4 5 6 7 8 9 10 ...
 $ mode : chr  "Online" "Campus" "Online" "Campus" ...
 $ hours: int  6 9 4 7 5 -99 8 10 3 6 ...
 $ score: int  71 78 62 74 66 81 80 85 58 NA ...
   id  mode hours score 
    0     0     1     1 
   Min. 1st Qu.  Median    Mean 3rd Qu.    Max.    NA's 
 -99.00    4.75    6.50    1.55    8.25   12.00       1 

 Campus  Online Online   online 
     11       8       1       1 
[1] 1</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>print(raw.shape)
print(raw.dtypes)
print(raw.isna().sum())
print(raw["hours"].describe())
print(raw["mode"].value_counts())
print(raw["id"].duplicated().sum())</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>(21, 4)
id         int64
mode         str
hours    float64
score    float64
dtype: object
id       0
mode     0
hours    1
score    1
dtype: int64
count    20.000000
mean      1.550000
std      23.820546
min     -99.000000
25%       4.750000
50%       6.500000
75%       8.250000
max      12.000000
Name: hours, dtype: float64
mode
Campus     11
Online      8
online      1
Online      1
Name: count, dtype: int64
1</code></pre>
  </div>
</div>
<p>The output shows five problems:</p>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Five problems in the raw file and how the script treats them">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Problem</th><th scope="col">Where you see it</th><th scope="col">Treatment</th></tr></thead>
<tbody>
<tr><th scope="row">Code −99</th><td>smallest value of hours</td><td>set to missing</td></tr>
<tr><th scope="row">Empty cells</th><td>one in hours, one in score</td><td>keep as missing</td></tr>
<tr><th scope="row">Two spellings</th><td>Online and online</td><td>lower case</td></tr>
<tr><th scope="row">Hidden space</th><td>Online appears twice</td><td>remove outer spaces</td></tr>
<tr><th scope="row">Repeated row</th><td>21 rows, one repeated id</td><td>keep one copy</td></tr>
</tbody>
</table>
</div>
<p>The mean of the raw hours is 1.55. With −99 set to missing it is 6.84, and without the repeated row it is 6.56. Neither language gives a warning.</p>

<h2 id="clean">Step 3: Clean</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>d &lt;- raw
d$hours[d$hours == -99] &lt;- NA
d$mode &lt;- tolower(trimws(d$mode))
d &lt;- d[!duplicated(d), ]
stopifnot(!anyDuplicated(d$id), all(d$mode %in% c("campus", "online")))
dim(d)
colSums(is.na(d))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>[1] 20  4
   id  mode hours score 
    0     0     2     1 </code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>d = raw.copy()
d["hours"] = d["hours"].mask(d["hours"] == -99)
d["mode"] = d["mode"].str.strip().str.lower()
d = d.drop_duplicates()
assert d["id"].is_unique and d["mode"].isin(["campus", "online"]).all()
print(d.shape)
print(d.isna().sum())</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>(20, 4)
id       0
mode     0
hours    2
score    1
dtype: int64</code></pre>
  </div>
</div>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">Two rules for cleaning</p>
  <ul>
    <li>Remove a repeated row only after you have checked that it is the same unit entered twice. Here all four values are equal, and an id must occur once.</li>
    <li>Let the script stop when something unexpected appears. <code>stopifnot()</code> and <code>assert</code> do this: a new spelling such as “on-line” would cause an error, not a silent third group.</li>
  </ul>
</div>
<p>We did not fill in the missing values. They stay missing, and the number of values used is reported with every result.</p>

<h2 id="describe">Step 4: Describe one variable</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>x &lt;- d$score[!is.na(d$score)]
c(n = length(x), mean = mean(x), sd = sd(x))
quantile(x, c(0, .25, .5, .75, 1))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>        n      mean        sd 
19.000000 72.368421  9.411639 
  0%  25%  50%  75% 100% 
55.0 65.5 72.0 79.5 90.0 </code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>x = d["score"].dropna()
print(len(x), x.mean(), x.std())
print(x.quantile([0, .25, .5, .75, 1]))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>19 72.36842105263158 9.411638931048143
0.00    55.0
0.25    65.5
0.50    72.0
0.75    79.5
1.00    90.0
Name: score, dtype: float64</code></pre>
  </div>
</div>
<p>A sentence for a report: <em>Exam scores were available for 19 of 20 students (mean 72.4, SD 9.4, median 72, range 55 to 90).</em></p>

<h2 id="groups">Step 5: Describe groups</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>describe &lt;- function(v) {
  v &lt;- v[!is.na(v)]
  c(n = length(v), mean = mean(v), sd = sd(v), median = median(v))
}
round(t(sapply(split(d$score, d$mode), describe)), 2)</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>        n mean   sd median
campus  9 77.0 7.87     78
online 10 68.2 9.02     68</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>print(d.groupby("mode")["score"].agg(["count", "mean", "std", "median"]).round(2))</code></pre>
<p class="clab-output-label">Output</p>
<pre class="clab-output" tabindex="0"><code>        count  mean   std  median
mode                             
campus      9  77.0  7.87    78.0
online     10  68.2  9.02    68.0</code></pre>
  </div>
</div>
<p>The campus group has a mean 8.8 points higher. This describes these students. It does not show that the course mode caused the difference, because the students were not assigned to a mode at random. See <a href="/descriptive/reporting/association-not-causation/">Association Is Not Causation</a>.</p>

<h2 id="save">Step 6: Save</h2>
<div class="clab-tabs" data-label="Language">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>write.csv(d, "study-habits-clean.csv", row.names = FALSE)</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>d.to_csv("study-habits-clean.csv", index=False)</code></pre>
  </div>
</div>
<p>Save the cleaned data under a new name and keep the script next to it. The original file and the script together are enough to repeat every step.</p>

<h2 id="differences">Where R and Python differ</h2>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="Differences between base R and pandas in this guide">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">Topic</th><th scope="col">R</th><th scope="col">pandas</th></tr></thead>
<tbody>
<tr><th scope="row">Mean with missing values</th><td><code>mean(x)</code> gives <code>NA</code></td><td><code>x.mean()</code> skips them</td></tr>
<tr><th scope="row">Standard deviation</th><td><code>sd()</code> divides by n − 1</td><td><code>std()</code> divides by n − 1</td></tr>
<tr><th scope="row">NumPy</th><td>—</td><td><code>np.std()</code> divides by n by default</td></tr>
<tr><th scope="row">Empty text cell</th><td><code>""</code> in a text column</td><td>missing</td></tr>
<tr><th scope="row">Default quantile</th><td>type 7, linear</td><td>linear, same values</td></tr>
<tr><th scope="row">Text type</th><td><code>chr</code></td><td><code>str</code>; <code>object</code> before pandas 3</td></tr>
</tbody>
</table>
</div>

<h2 id="practice">Check yourself</h2>
<details class="clab-answer">
  <summary>1. You skip the line that replaces −99. Which results of steps 4 and 5 change?</summary>
  <p>None. Both steps use the scores only. A description of the hours would be wrong: over the 20 different students the mean would be 1.00 and not 6.56.</p>
</details>
<details class="clab-answer">
  <summary>2. You keep the repeated row. What is the mean score then?</summary>
  <p>73.25 from 20 scores, and not 72.37 from 19. The student with the highest score would count twice.</p>
</details>
<details class="clab-answer">
  <summary>3. Why does the script use <code>trimws()</code> or <code>str.strip()</code>?</summary>
  <p>One row contains “Online” with a space at the end. On the screen it looks the same, but for the computer it is a different category.</p>
</details>

<h2 id="references">References</h2>
<ul>
  <li>R documentation: <code>?read.csv</code>, <code>?quantile</code>, <code>?duplicated</code>.</li>
  <li>pandas documentation: <code>pandas.read_csv</code>, <code>DataFrame.drop_duplicates</code>, <code>Series.std</code>.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/software/">← Software overview</a>
    <a class="btn btn-outline" href="/code-lab/beginner/">Practice: Code Lab, Beginner</a>
    <a class="btn" href="/software/compare-two-groups/">Next: Guide 2, comparing two groups →</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
