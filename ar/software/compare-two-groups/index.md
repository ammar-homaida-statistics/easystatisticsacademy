---
layout: default
title: "الدليل 2: مقارنة مجموعتين في R وPython"
description: "مقارنة مجموعتين مستقلتين في R وPython: العدد والرسم واختبار ويلش وفترة الثقة وحجم الأثر وجملة للتقرير، مع مخرجات اللغتين كما هي."
permalink: /ar/software/compare-two-groups/
lang: ar
sidebar: false
learning_resource: true
translation_pair: software-compare-two-groups
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">البرمجيات</span>
      <span class="badge">الدليل 2</span>
      <span class="badge">R وPython</span>
    </div>
    <h1>مقارنة مجموعتين في R وPython</h1>
    <p><a href="/software/compare-two-groups/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">ابدأ من بيانات نظيفة وانتهِ بجملة واحدة للتقرير. تتبع اللغتان الخطوات الخمس نفسها وتعطيان الأعداد نفسها.</p>
    <p class="muted-mini">البيانات هي الملف المنظَّف من الدليل 1، وهي مبتكرة: 20 طالبًا، مع نمط الدراسة ودرجة الامتحان.</p>
    <noscript><p class="muted-mini">من دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/software/" hreflang="en" lang="en" dir="ltr">Software overview (English)</a>
      <a class="btn btn-outline" href="/ar/software/import-to-description/">الدليل 1: الاستيراد والوصف</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="في هذه الصفحة"><details><summary>في هذه الصفحة</summary><ol>
  <li><a href="#start">قبل أن تبدأ</a></li>
  <li><a href="#load">الخطوة 1: التحميل والعدّ</a></li>
  <li><a href="#plot">الخطوة 2: رسم القيم</a></li>
  <li><a href="#test">الخطوة 3: اختبار ويلش وفترة الثقة</a></li>
  <li><a href="#effect">الخطوة 4: حجم الأثر</a></li>
  <li><a href="#report">الخطوة 5: التقرير</a></li>
  <li><a href="#differences">أين تختلف R عن Python</a></li>
  <li><a href="#practice">اختبر نفسك</a></li>
  <li><a href="#references">المراجع</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="start">قبل أن تبدأ</h2>
<p>السؤال: هل يختلف متوسط درجة الامتحان بين طلاب الحرم (campus) وطلاب الدراسة عن بُعد (online)؟ ينتمي كل طالب إلى مجموعة واحدة فقط، فالمجموعتان مستقلتان. أما إذا كانت لديك قيمتان من الشخص نفسه فاستخدم <a href="/ar/inference/classical-tests/paired-t-test/">اختبار t للأزواج</a>.</p>
<p>تحتاج إلى <span dir="ltr" style="white-space:nowrap">R 4.0</span> أو أحدث، أو إلى <span dir="ltr" style="white-space:nowrap">Python 3</span> مع pandas وMatplotlib و<span dir="ltr" style="white-space:nowrap">SciPy 1.11</span> أو أحدث. المخرجات أدناه من <span dir="ltr" style="white-space:nowrap">R 4.3.3</span> و<span dir="ltr" style="white-space:nowrap">pandas 3.0.5</span> و<span dir="ltr" style="white-space:nowrap">SciPy 1.18.1</span>.</p>
<ul>
  <li><a href="/software/compare-two-groups/study-habits-clean.csv" download>البيانات: study-habits-clean.csv</a></li>
  <li><a href="/software/compare-two-groups/compare-two-groups.R" download>نص R: compare-two-groups.R</a></li>
  <li><a href="/software/compare-two-groups/compare-two-groups.py" download>نص Python: compare-two-groups.py</a></li>
</ul>

<h2 id="load">الخطوة 1: التحميل والعدّ</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>url &lt;- "https://easystatisticsacademy.com/software/compare-two-groups/study-habits-clean.csv"
d &lt;- read.csv(url)
table(d$mode, is.na(d$score))
d &lt;- d[!is.na(d$score), ]</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>
         FALSE TRUE
  campus     9    1
  online    10    0</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

url = "https://easystatisticsacademy.com/software/compare-two-groups/study-habits-clean.csv"
d = pd.read_csv(url)
print(pd.crosstab(d["mode"], d["score"].isna()))
d = d.dropna(subset=["score"])</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>score   False  True
mode
campus      9      1
online     10      0</code></pre>
  </div>
</div>
<p>لا توجد درجة امتحان لأحد طلاب الحرم. فيبقى 9 طلاب في الحرم و10 طلاب عن بُعد. اذكر هذا الفقد في التقرير: فإذا كان الطلاب الذين يغيبون عن الامتحان مختلفين عن غيرهم فقد تكون المقارنة متحيزة.</p>

<h2 id="plot">الخطوة 2: رسم القيم</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>stripchart(score ~ mode, data = d, vertical = TRUE,
           method = "stack", pch = 19, ylab = "Exam score")
tapply(d$score, d$mode, range)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>$campus
[1] 65 90

$online
[1] 55 83</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>plt.scatter(d["mode"], d["score"])
plt.ylabel("Exam score")
plt.show()
print(d.groupby("mode")["score"].agg(["min", "max"]))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>         min   max
mode
campus  65.0  90.0
online  55.0  83.0</code></pre>
  </div>
</div>
<svg viewBox="0 0 340 260" role="img" aria-labelledby="cg-t cg-d" direction="ltr" style="display:block;width:100%;max-width:480px;height:auto;margin:1rem auto" font-size="13" fill="#102a43"><title id="cg-t">درجات الامتحان بحسب نمط الدراسة</title><desc id="cg-d">مخطط نقاط. الدراسة في الحرم (campus): 9 درجات من 65 إلى 90 بمتوسط 77.0. الدراسة عن بُعد (online): 10 درجات من 55 إلى 83 بمتوسط 68.2. تتداخل المجموعتان.</desc><line x1="44" x2="330" y1="220" y2="220" stroke="#dce7ec"/><text x="38" y="224" text-anchor="end">50</text><line x1="44" x2="330" y1="175" y2="175" stroke="#dce7ec"/><text x="38" y="179" text-anchor="end">60</text><line x1="44" x2="330" y1="130" y2="130" stroke="#dce7ec"/><text x="38" y="134" text-anchor="end">70</text><line x1="44" x2="330" y1="85" y2="85" stroke="#dce7ec"/><text x="38" y="89" text-anchor="end">80</text><line x1="44" x2="330" y1="40" y2="40" stroke="#dce7ec"/><text x="38" y="44" text-anchor="end">90</text><circle cx="120" cy="152.5" r="5" fill="#0f766e" fill-opacity=".75"/><circle cx="120" cy="134.5" r="5" fill="#0f766e" fill-opacity=".75"/><circle cx="120" cy="121" r="5" fill="#0f766e" fill-opacity=".75"/><circle cx="120" cy="112" r="5" fill="#0f766e" fill-opacity=".75"/><circle cx="120" cy="94" r="5" fill="#0f766e" fill-opacity=".75"/><circle cx="120" cy="89.5" r="5" fill="#0f766e" fill-opacity=".75"/><circle cx="120" cy="80.5" r="5" fill="#0f766e" fill-opacity=".75"/><circle cx="120" cy="62.5" r="5" fill="#0f766e" fill-opacity=".75"/><circle cx="120" cy="40" r="5" fill="#0f766e" fill-opacity=".75"/><line x1="94" x2="146" y1="98.5" y2="98.5" stroke="#0f766e" stroke-width="3"/><text x="151" y="102.5">77.0</text><text x="120" y="246" text-anchor="middle">campus</text><circle cx="250" cy="197.5" r="5" fill="#9a3412" fill-opacity=".75"/><circle cx="250" cy="184" r="5" fill="#9a3412" fill-opacity=".75"/><circle cx="250" cy="166" r="5" fill="#9a3412" fill-opacity=".75"/><circle cx="250" cy="157" r="5" fill="#9a3412" fill-opacity=".75"/><circle cx="250" cy="148" r="5" fill="#9a3412" fill-opacity=".75"/><circle cx="250" cy="130" r="5" fill="#9a3412" fill-opacity=".75"/><circle cx="250" cy="125.5" r="5" fill="#9a3412" fill-opacity=".75"/><circle cx="250" cy="116.5" r="5" fill="#9a3412" fill-opacity=".75"/><circle cx="250" cy="85" r="5" fill="#9a3412" fill-opacity=".75"/><circle cx="250" cy="71.5" r="5" fill="#9a3412" fill-opacity=".75"/><line x1="224" x2="276" y1="138.1" y2="138.1" stroke="#9a3412" stroke-width="3"/><text x="281" y="142.1">68.2</text><text x="250" y="246" text-anchor="middle">online</text></svg>
<p>أُعيد رسم الشكل هنا مع خطين للمتوسطين. افحص ثلاثة أمور قبل الاختبار: القيم المتطرفة المنفردة، والالتواء الشديد، والاختلاف الكبير في التشتت. ولا يظهر أي منها هنا. تتداخل المجموعتان، ويقع معظم الدرجات في المدى المشترك بينهما.</p>

<h2 id="test">الخطوة 3: اختبار ويلش وفترة الثقة</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>result &lt;- t.test(score ~ mode, data = d)
result</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>	Welch Two Sample t-test

data:  score by mode
t = 2.2708, df = 16.99, p-value = 0.03645
alternative hypothesis: true difference in means between group campus and group online is not equal to 0
95 percent confidence interval:
  0.6235262 16.9764738
sample estimates:
mean in group campus mean in group online
                77.0                 68.2</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>campus = d.loc[d["mode"] == "campus", "score"]
online = d.loc[d["mode"] == "online", "score"]
result = stats.ttest_ind(campus, online, equal_var=False)
ci = result.confidence_interval()
print(f"t = {result.statistic:.4f}, df = {result.df:.3f}, p = {result.pvalue:.5f}")
print(f"95% CI: {ci.low:.4f} to {ci.high:.4f}")</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>t = 2.2708, df = 16.990, p = 0.03645
95% CI: 0.6235 to 16.9765</code></pre>
  </div>
</div>
<p>لا يفترض <a href="/ar/inference/classical-tests/two-sample-t-test-independent/">اختبار ويلش</a> تساوي التباينين، ولذلك لا حاجة إلى اختبار التباينين أولًا. الفرق المقدَّر 8.8 نقطة، وفترة الثقة 95% من 0.6 إلى 17.0.</p>
<p>اقرأ الفترة قبل القيمة الاحتمالية. تتوافق البيانات مع فرق يقل عن نقطة واحدة ومع فرق قدره 17 نقطة. والقيمة الاحتمالية 0.036 تعني أن فرقًا يساوي صفرًا تمامًا لا يلائم البيانات جيدًا. وهي لا تخبرنا بمقدار الفرق.</p>

<h2 id="effect">الخطوة 4: حجم الأثر</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>g &lt;- split(d$score, d$mode)
n &lt;- lengths(g)
s &lt;- sapply(g, sd)
diff &lt;- mean(g$campus) - mean(g$online)
sp &lt;- sqrt(sum((n - 1) * s^2) / (sum(n) - 2))
hedges &lt;- diff / sp * (1 - 3 / (4 * sum(n) - 9))
round(c(difference = diff, pooled_sd = sp, d = diff / sp, g = hedges), 2)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>difference  pooled_sd          d          g
      8.80       8.50       1.04       0.99</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>n1, n2 = len(campus), len(online)
diff = campus.mean() - online.mean()
sp = (((n1 - 1) * campus.var() + (n2 - 1) * online.var()) / (n1 + n2 - 2)) ** 0.5
hedges = diff / sp * (1 - 3 / (4 * (n1 + n2) - 9))
print(f"difference {diff:.2f}, pooled SD {sp:.2f}, d {diff / sp:.2f}, g {hedges:.2f}")</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>difference 8.80, pooled SD 8.50, d 1.04, g 0.99</code></pre>
  </div>
</div>
<p>يقسم معامل كوهين d الفرق على الانحراف المعياري المشترك: <span dir="ltr" style="white-space:nowrap">8.80 / 8.50 = 1.04</span>. وفي العيّنات الصغيرة يكون d أكبر مما ينبغي في المتوسط، ويصحح معامل هيدجز g ذلك: 0.99. وحدة الدرجة مألوفة هنا، ولذلك فإن الفرق بالنقاط هو العدد الأنفع. ويفيد حجم الأثر المعياري عندما تستخدم الدراسات مقاييس مختلفة.</p>

<h2 id="report">الخطوة 5: التقرير</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>sprintf("difference %.1f, 95%% CI %.1f to %.1f, t(%.2f) = %.2f, p = %.3f",
        diff, result$conf.int[1], result$conf.int[2],
        result$parameter, result$statistic, result$p.value)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>[1] "difference 8.8, 95% CI 0.6 to 17.0, t(16.99) = 2.27, p = 0.036"</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>print(f"difference {diff:.1f}, 95% CI {ci.low:.1f} to {ci.high:.1f}, "
      f"t({result.df:.2f}) = {result.statistic:.2f}, p = {result.pvalue:.3f}")</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>difference 8.8, 95% CI 0.6 to 17.0, t(16.99) = 2.27, p = 0.036</code></pre>
  </div>
</div>
<div class="concept-box"><strong>فقرة للتقرير:</strong><p>توفرت درجات الامتحان لـ 9 طلاب في الحرم و10 طلاب عن بُعد (وكانت درجة واحدة من الحرم مفقودة). بلغ المتوسط 77.0 (الانحراف المعياري 7.9) في الحرم و68.2 (الانحراف المعياري 9.0) عن بُعد، أي بفرق 8.8 نقطة (فترة الثقة 95% من 0.6 إلى 17.0؛ اختبار ويلش، <span dir="ltr" style="white-space:nowrap">t(16.99) = 2.27</span>، <span dir="ltr" style="white-space:nowrap">p = 0.036</span>). لم يوزَّع الطلاب على نمطي الدراسة عشوائيًا، ولذلك قد تكون للفرق أسباب أخرى.</p></div>

<h2 id="differences">أين تختلف R عن Python</h2>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="الفروق بين R وSciPy في هذا الدليل">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">الموضوع</th><th scope="col">R</th><th scope="col">Python</th></tr></thead>
<tbody>
<tr><th scope="row">اختبار t الافتراضي</th><td><code dir="ltr">t.test()</code>: ويلش</td><td><code dir="ltr">ttest_ind()</code>: تباينان متساويان؛ اكتب <code dir="ltr">equal_var=False</code></td></tr>
<tr><th scope="row">القيم المفقودة</th><td>تستبعدها <code dir="ltr">t.test()</code></td><td>تعيد <code dir="ltr">ttest_ind()</code> القيمة <code dir="ltr">nan</code>؛ احذفها أولًا</td></tr>
<tr><th scope="row">ترتيب المجموعتين</th><td>أبجدي: <span dir="ltr" style="white-space:nowrap">campus − online</span></td><td>الترتيب الذي تمررهما به</td></tr>
<tr><th scope="row">فترة الثقة</th><td>جزء من النتيجة</td><td><code dir="ltr">result.confidence_interval()</code></td></tr>
<tr><th scope="row">حجم الأثر</th><td>غير موجود في R الأساسية</td><td>لا تعيده <code dir="ltr">ttest_ind()</code></td></tr>
</tbody>
</table>
</div>
<p>الصف الأول هو الأهم. فالبيانات نفسها تعطي نتيجتين افتراضيتين مختلفتين في اللغتين.</p>

<h2 id="practice">اختبر نفسك</h2>
<details class="clab-answer">
  <summary>1. نسيت <code dir="ltr">equal_var=False</code> في Python. ماذا يتغير؟</summary>
  <p>تحصل على الاختبار بتباينين متساويين: <span dir="ltr" style="white-space:nowrap">t = 2.25</span> بدرجات حرية 17، و<span dir="ltr" style="white-space:nowrap">p = 0.038</span>، والفترة من 0.6 إلى 17.0. التغير صغير هنا لأن الانحرافين المعياريين متقاربان. أما مع تشتت مختلف وحجمين مختلفين للمجموعتين فقد تكون النتيجة خاطئة جدًا.</p>
</details>
<details class="clab-answer">
  <summary>2. بدّلت ترتيب المجموعتين. ماذا يحدث للنتائج؟</summary>
  <p>يصبح الفرق <span dir="ltr" style="white-space:nowrap">−8.8</span> والفترة من <span dir="ltr" style="white-space:nowrap">−17.0</span> إلى <span dir="ltr" style="white-space:nowrap">−0.6</span>. وتبقى القيمة الاحتمالية 0.036. اذكر دائمًا أي مجموعة طُرحت من الأخرى.</p>
</details>
<details class="clab-answer">
  <summary>3. استنتج قارئ أن التدريس في الحرم يرفع الدرجات 8.8 نقطة. ما الخطأ؟</summary>
  <p>توجد مشكلتان. لم يوزَّع الطلاب عشوائيًا، ولذلك قد تفسر فروق أخرى بين المجموعتين الدرجات. والعدد 8.8 تقدير فقط: فالفترة من 0.6 إلى 17.0.</p>
</details>

<h2 id="references">المراجع</h2>
<ul>
  <li><span dir="ltr">Welch, B. L. (1947). The generalization of “Student’s” problem when several different population variances are involved. <em>Biometrika</em>, 34(1–2), 28–35.</span></li>
  <li><span dir="ltr">Hedges, L. V. (1981). Distribution theory for Glass’s estimator of effect size and related estimators. <em>Journal of Educational Statistics</em>, 6(2), 107–128.</span></li>
  <li>وثائق R: ‏<code dir="ltr">?t.test</code> و<code dir="ltr">?stripchart</code>.</li>
  <li>وثائق SciPy: ‏<code dir="ltr">scipy.stats.ttest_ind</code>.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/software/import-to-description/">→ الدليل 1: الاستيراد والوصف</a>
    <a class="btn" href="/ar/software/two-categorical-variables/">التالي: الدليل 3، متغيران فئويان ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
