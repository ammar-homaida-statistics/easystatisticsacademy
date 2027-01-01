---
layout: default
title: "الدليل 7: الانحدار اللوجستي في R وPython"
description: "ملاءمة انحدار لوجستي في R وPython: نسب الأرجحية مع فترات الثقة، واختبار نسبة الإمكان، وفحص المعايرة، والتنبؤ بالاحتمالات، وفقرة للتقرير."
permalink: /ar/software/logistic-regression/
lang: ar
sidebar: false
learning_resource: true
translation_pair: software-logistic-regression
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">البرمجيات</span>
      <span class="badge">الدليل 7</span>
      <span class="badge">R وPython</span>
    </div>
    <h1>الانحدار اللوجستي في R وPython</h1>
    <p><a href="/software/logistic-regression/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">حلّل نتيجة لها قيمتان، مثل النجاح وعدمه، وانتهِ بفقرة للتقرير. تتبع اللغتان الخطوات الست نفسها وتعطيان الأعداد نفسها.</p>
    <p class="muted-mini">البيانات مبتكرة: 152 متدربًا قبل امتحان، مع ساعات تدريبهم، وهل حضروا دورة تحضيرية، وهل نجحوا.</p>
    <noscript><p class="muted-mini">من دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/ar/software/">نظرة عامة على البرمجيات</a>
      <a class="btn btn-outline" href="/ar/software/multiple-linear-regression/">الدليل 6: الانحدار الخطي المتعدد</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="في هذه الصفحة"><details><summary>في هذه الصفحة</summary><ol>
  <li><a href="#start">قبل أن تبدأ</a></li>
  <li><a href="#load">الخطوة 1: التحميل والنظر إلى البيانات</a></li>
  <li><a href="#fit">الخطوة 2: ملاءمة النموذج</a></li>
  <li><a href="#odds">الخطوة 3: نسب الأرجحية</a></li>
  <li><a href="#check">الخطوة 4: فحص النموذج</a></li>
  <li><a href="#predict">الخطوة 5: التنبؤ بالاحتمالات</a></li>
  <li><a href="#report">الخطوة 6: التقرير</a></li>
  <li><a href="#differences">أين قد تفاجئك البرامج</a></li>
  <li><a href="#practice">اختبر نفسك</a></li>
  <li><a href="#references">المراجع</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="start">قبل أن تبدأ</h2>
<p>السؤال: كيف يتغير احتمال النجاح في امتحان مع ساعات التدريب، وهل هو أعلى لدى من حضروا دورة تحضيرية؟ للنتيجة قيمتان فقط: نعم ولا. وقد يعطي الخط المستقيم للمتوسط احتمالات أصغر من 0 أو أكبر من 1. أما الانحدار اللوجستي فينمذج لوغاريتم <a href="/ar/modeling/extensions/odds/">الأرجحية</a> بدلًا من ذلك.</p>
<p>تفترض الطريقة أن المتدربين مستقلون بعضهم عن بعض، وأن لوغاريتم الأرجحية مجموع حدود النموذج. والفترات والاختبارات تقريبات للعيّنات الكبيرة، وتحتاج إلى عدد كافٍ من الناجحين ومن غير الناجحين. ابدأ أولًا بدليل <a href="/ar/software/multiple-linear-regression/">الانحدار الخطي المتعدد</a>.</p>
<p>تحتاج إلى <span dir="ltr" style="white-space:nowrap">R 4.0</span> أو أحدث، أو إلى <span dir="ltr" style="white-space:nowrap">Python 3</span> مع pandas وSciPy و<span dir="ltr" style="white-space:nowrap">statsmodels 0.14</span> أو أحدث. المخرجات أدناه من <span dir="ltr" style="white-space:nowrap">R 4.3.3</span> و<span dir="ltr" style="white-space:nowrap">pandas 3.0.5</span> و<span dir="ltr" style="white-space:nowrap">statsmodels 0.15.0</span>.</p>
<ul>
  <li><a href="/software/logistic-regression/exam.csv" download>البيانات: exam.csv</a></li>
  <li><a href="/software/logistic-regression/logistic-regression.R" download>نص R: logistic-regression.R</a></li>
  <li><a href="/software/logistic-regression/logistic-regression.py" download>نص Python: logistic-regression.py</a></li>
</ul>

<h2 id="load">الخطوة 1: التحميل والنظر إلى البيانات</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>url &lt;- "https://easystatisticsacademy.com/software/logistic-regression/exam.csv"
d &lt;- read.csv(url, stringsAsFactors = TRUE)
summary(d[, -1])
d &lt;- d[complete.cases(d), ]
nrow(d)
levels(d$passed)
groups &lt;- cut(d$hours, c(0, 5, 10, 15, 30))
round(tapply(d$passed == "yes", groups, mean), 2)
table(groups)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>     hours        course   passed
 Min.   : 1.000   no :81   no :68
 1st Qu.: 5.500   yes:71   yes:84
 Median : 8.500
 Mean   : 9.157
 3rd Qu.:12.375
 Max.   :24.500
 NA's   :2
[1] 150
[1] "no"  "yes"
  (0,5]  (5,10] (10,15] (15,30]
   0.19    0.52    0.82    0.94
groups
  (0,5]  (5,10] (10,15] (15,30]
     36      60      38      16</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

url = "https://easystatisticsacademy.com/software/logistic-regression/exam.csv"
d = pd.read_csv(url)
print(d["hours"].describe().round(2).to_string())
print(d["course"].value_counts().to_dict(), d["passed"].value_counts().to_dict())
d = d.dropna()
print(len(d))
d["y"] = (d["passed"] == "yes").astype(int)
groups = pd.cut(d["hours"], [0, 5, 10, 15, 30])
print(d.groupby(groups, observed=True)["y"].agg(["size", "mean"]).round(2))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>count    150.00
mean       9.16
std        4.74
min        1.00
25%        5.50
50%        8.50
75%       12.38
max       24.50
{'no': 81, 'yes': 71} {'yes': 84, 'no': 68}
150
          size  mean
hours
(0, 5]      36  0.19
(5, 10]     60  0.52
(10, 15]    38  0.82
(15, 30]    16  0.94</code></pre>
  </div>
</div>
<p>لا ساعات مسجلة لمتدربَين، فيبقى 150: نجح منهم 84 ولم ينجح 66. وترتفع نسبة الناجحين من 0.19 (حتى 5 ساعات) إلى 0.94 (أكثر من 15 ساعة). ولا ترتفع بالمقدار نفسه في كل مجموعة، وهذا معتاد في الاحتمالات.</p>
<p>تحقق من النتيجة التي يصفها النموذج. تعدّ R المستوى الأول للعامل «إخفاقًا»، وهو هنا <code dir="ltr">no</code>، فيصف النموذج احتمال <code dir="ltr">yes</code>. وفي Python ننشئ عمودًا <code dir="ltr">y</code> قيمته 1 لمن نجح و0 لمن لم ينجح.</p>

<h2 id="fit">الخطوة 2: ملاءمة النموذج</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>fit &lt;- glm(passed ~ hours + course, data = d, family = binomial)
signif(coef(summary(fit)), 3)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>            Estimate Std. Error z value Pr(&gt;|z|)
(Intercept)    -3.21     0.6070   -5.29 1.25e-07
hours           0.33     0.0598    5.52 3.42e-08
courseyes       1.33     0.4190    3.17 1.54e-03</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>fit = smf.logit("y ~ hours + course", data=d).fit(disp=0)
table = pd.DataFrame({"estimate": fit.params, "SE": fit.bse, "z": fit.tvalues})
print(table.round(3))
print(fit.pvalues.map("{:.2e}".format).to_string())</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>               estimate     SE      z
Intercept        -3.208  0.607 -5.286
course[T.yes]     1.327  0.419  3.167
hours             0.330  0.060  5.518
Intercept        1.25e-07
course[T.yes]    1.54e-03
hours            3.42e-08</code></pre>
  </div>
</div>
<p>المعاملات على مقياس لوغاريتم الأرجحية. وإذا كانت course تساوي 1 لمن حضر الدورة و0 لغيره فالنموذج المقدَّر هو:</p>
<p dir="ltr" style="text-align:center"><strong>log-odds = −3.21 + 0.330 × hours + 1.33 × course</strong></p>
<p>المعامل الموجب يعني احتمالًا أعلى. لكن مقداره يصعب تصوره على هذا المقياس، ولذلك تنتقل الخطوة 3 إلى نسب الأرجحية والخطوة 5 إلى الاحتمالات. واسم log-odds هو لوغاريتم الأرجحية.</p>
<svg viewBox="0 0 340 230" role="img" aria-labelledby="log-fit-t log-fit-d" direction="ltr" style="display:block;width:100%;max-width:520px;height:auto;margin:1rem auto" font-size="13" fill="#102a43"><title id="log-fit-t">الاحتمال المقدَّر للنجاح مقابل ساعات التدريب</title><desc id="log-fit-d">منحنيان صاعدان. من دون الدورة يبلغ الاحتمال نحو 0.05 عند ساعة واحدة و0.52 عند 10 ساعات و0.97 عند 20 ساعة. ومع الدورة (الخط المتقطع) يقع المنحنى أعلى: نحو 0.17 و0.81 و0.99. والعلامات القصيرة في الأعلى متدربون نجحوا، وفي الأسفل متدربون لم ينجحوا.</desc><text x="40" y="207" text-anchor="middle">0</text><text x="98" y="207" text-anchor="middle">5</text><text x="155" y="207" text-anchor="middle">10</text><text x="213" y="207" text-anchor="middle">15</text><text x="270" y="207" text-anchor="middle">20</text><text x="328" y="207" text-anchor="middle">25</text><line x1="40" x2="328" y1="180.0" y2="180.0" stroke="#dce7ec"/><text x="34" y="184" text-anchor="end">0</text><line x1="40" x2="328" y1="105.0" y2="105.0" stroke="#dce7ec"/><text x="34" y="109" text-anchor="end">0.5</text><line x1="40" x2="328" y1="30.0" y2="30.0" stroke="#dce7ec"/><text x="34" y="34" text-anchor="end">1</text><text x="184" y="225" text-anchor="middle">ساعات التدريب؛ عموديًا: احتمال النجاح</text><polyline points="51.5,153.8 57.3,150.0 63.0,145.8 68.8,141.3 74.6,136.3 80.3,131.1 86.1,125.5 91.8,119.6 97.6,113.6 103.4,107.4 109.1,101.2 114.9,95.1 120.6,89.1 126.4,83.3 132.2,77.8 137.9,72.6 143.7,67.7 149.4,63.2 155.2,59.2 161.0,55.5 166.7,52.2 172.5,49.2 178.2,46.6 184.0,44.3 189.8,42.3 195.5,40.6 201.3,39.1 207.0,37.8 212.8,36.6 218.6,35.7 224.3,34.8 230.1,34.1 235.8,33.5 241.6,33.0 247.4,32.5 253.1,32.2 258.9,31.8 264.6,31.6 270.4,31.3 276.2,31.1 281.9,31.0 287.7,30.8 293.4,30.7 299.2,30.6 305.0,30.5 310.7,30.4 316.5,30.4 322.2,30.3" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-dasharray="6 4"/><polyline points="51.5,172.0 57.3,170.7 63.0,169.1 68.8,167.3 74.6,165.3 80.3,162.9 86.1,160.3 91.8,157.3 97.6,153.9 103.4,150.1 109.1,146.0 114.9,141.5 120.6,136.5 126.4,131.3 132.2,125.7 137.9,119.8 143.7,113.8 149.4,107.7 155.2,101.5 161.0,95.3 166.7,89.3 172.5,83.5 178.2,78.0 184.0,72.7 189.8,67.9 195.5,63.4 201.3,59.3 207.0,55.6 212.8,52.3 218.6,49.3 224.3,46.7 230.1,44.4 235.8,42.4 241.6,40.7 247.4,39.1 253.1,37.8 258.9,36.7 264.6,35.7 270.4,34.9 276.2,34.1 281.9,33.5 287.7,33.0 293.4,32.6 299.2,32.2 305.0,31.8 310.7,31.6 316.5,31.3 322.2,31.1" fill="none" stroke="#0f766e" stroke-width="2.4"/><path d="M103.4 185v7M68.8 185v7M230.1 18v7M172.5 18v7M120.6 185v7M63.0 185v7M137.9 18v7M201.3 18v7M109.1 185v7M114.9 185v7M120.6 18v7M137.9 185v7M201.3 18v7M195.5 18v7M178.2 18v7M68.8 185v7M74.6 185v7M143.7 185v7M149.4 18v7M143.7 18v7M132.2 185v7M91.8 18v7M86.1 185v7M126.4 18v7M126.4 185v7M103.4 185v7M212.8 185v7M137.9 18v7M161.0 18v7M74.6 185v7M155.2 18v7M97.6 185v7M143.7 18v7M143.7 18v7M74.6 185v7M91.8 185v7M172.5 18v7M132.2 185v7M207.0 18v7M178.2 18v7M120.6 185v7M86.1 185v7M172.5 18v7M132.2 18v7M258.9 18v7M212.8 185v7M86.1 18v7M91.8 185v7M132.2 18v7M132.2 185v7M114.9 18v7M178.2 18v7M109.1 185v7M143.7 185v7M212.8 18v7M264.6 18v7M264.6 18v7M143.7 18v7M143.7 185v7M235.8 18v7M74.6 185v7M97.6 185v7M201.3 18v7M161.0 18v7M155.2 18v7M207.0 18v7M207.0 18v7M103.4 185v7M195.5 18v7M149.4 18v7M114.9 18v7M161.0 18v7M212.8 185v7M80.3 185v7M80.3 185v7M103.4 18v7M235.8 18v7M189.8 18v7M120.6 185v7M91.8 185v7M184.0 18v7M126.4 18v7M247.4 18v7M68.8 185v7M161.0 185v7M143.7 18v7M114.9 185v7M149.4 185v7M51.5 185v7M322.2 18v7M126.4 185v7M120.6 18v7M97.6 18v7M63.0 185v7M189.8 18v7M161.0 18v7M201.3 18v7M97.6 18v7M97.6 185v7M126.4 18v7M126.4 18v7M114.9 185v7M224.3 18v7M178.2 185v7M91.8 185v7M91.8 185v7M132.2 185v7M189.8 18v7M97.6 185v7M230.1 18v7M218.6 18v7M149.4 18v7M63.0 18v7M143.7 18v7M97.6 185v7M184.0 18v7M91.8 185v7M114.9 185v7M109.1 185v7M189.8 18v7M149.4 18v7M114.9 185v7M207.0 185v7M91.8 185v7M86.1 18v7M91.8 18v7M253.1 185v7M109.1 185v7M172.5 18v7M195.5 18v7M172.5 18v7M258.9 18v7M143.7 185v7M120.6 185v7M126.4 18v7M305.0 18v7M155.2 185v7M103.4 18v7M91.8 185v7M103.4 18v7M224.3 18v7M57.3 185v7M218.6 18v7M126.4 18v7M57.3 185v7M195.5 18v7M137.9 18v7M178.2 18v7M178.2 185v7M143.7 18v7" stroke="#52667a" stroke-width="1" stroke-opacity=".7"/><text x="104" y="76" text-anchor="middle" fill="#1d4ed8">مع الدورة</text><text x="196" y="132" text-anchor="middle" fill="#0f766e">من دون الدورة</text></svg>
<p>يعرض المنحنيان الاحتمال المقدَّر مع الدورة ومن دونها. والعلامات في الأعلى متدربون نجحوا، وفي الأسفل متدربون لم ينجحوا.</p>

<h2 id="odds">الخطوة 3: نسب الأرجحية</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>round(exp(cbind(OR = coef(fit), confint.default(fit)))[-1, ], 2)
round(exp(5 * coef(fit)[["hours"]]), 2)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>            OR 2.5 % 97.5 %
hours     1.39  1.24   1.56
courseyes 3.77  1.66   8.57
[1] 5.21</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>ratios = np.exp(pd.concat([fit.params, fit.conf_int()], axis=1))
ratios.columns = ["OR", "low", "high"]
print(ratios.iloc[1:].round(2))
print(round(np.exp(5 * fit.params["hours"]), 2))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>                 OR   low  high
course[T.yes]  3.77  1.66  8.57
hours          1.39  1.24  1.56
5.21</code></pre>
  </div>
</div>
<ul>
  <li><strong>الساعات:</strong> كل ساعة إضافية تضرب أرجحية النجاح في 1.39 (فترة الثقة 95% من 1.24 إلى 1.56)، لمتدربين لهم حالة الدورة نفسها. ولخمس ساعات يكون العامل 5.21، لأن العوامل تُضرب: فهو ليس <span dir="ltr" style="white-space:nowrap">5 × 1.39</span>.</li>
  <li><strong>الدورة:</strong> عند عدد الساعات نفسه تعادل أرجحية النجاح مع الدورة 3.77 مرة من قيمتها من دونها (من 1.66 إلى 8.57).</li>
</ul>
<p>نسبة الأرجحية ليست نسبة احتمالين. فعند 10 ساعات يبلغ الاحتمال المقدَّر 0.52 من دون الدورة و0.81 معها. ونسبتهما 1.54 لا 3.77.</p>

<h2 id="check">الخطوة 4: فحص النموذج</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>without &lt;- glm(passed ~ hours, data = d, family = binomial)
anova(without, fit, test = "Chisq")
curved &lt;- update(fit, . ~ . + I(hours^2))
round(anova(fit, curved, test = "Chisq")$"Pr(&gt;Chi)"[2], 2)
p &lt;- fitted(fit)
band &lt;- cut(p, c(0, 0.25, 0.5, 0.75, 1))
round(cbind(n = table(band), predicted = tapply(p, band, mean),
            observed = tapply(d$passed == "yes", band, mean)), 2)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>Analysis of Deviance Table

Model 1: passed ~ hours
Model 2: passed ~ hours + course
  Resid. Df Resid. Dev Df Deviance  Pr(&gt;Chi)
1       148     161.09
2       147     150.18  1   10.915 0.0009539 ***
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1
[1] 0.08
            n predicted observed
(0,0.25]   24      0.14     0.08
(0.25,0.5] 48      0.38     0.44
(0.5,0.75] 30      0.65     0.63
(0.75,1]   48      0.89     0.88</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>without = smf.logit("y ~ hours", data=d).fit(disp=0)
lr = 2 * (fit.llf - without.llf)
print(f"LR = {lr:.3f}, p = {stats.chi2.sf(lr, 1):.5f}")
curved = smf.logit("y ~ hours + course + I(hours**2)", data=d).fit(disp=0)
print(round(stats.chi2.sf(2 * (curved.llf - fit.llf), 1), 2))
d["p"] = fit.predict(d)
band = pd.cut(d["p"], [0, 0.25, 0.5, 0.75, 1])
print(d.groupby(band, observed=True).agg(
    n=("y", "size"), predicted=("p", "mean"), observed=("y", "mean")).round(2))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>LR = 10.915, p = 0.00095
0.08
              n  predicted  observed
p
(0.0, 0.25]  24       0.14      0.08
(0.25, 0.5]  48       0.38      0.44
(0.5, 0.75]  30       0.65      0.63
(0.75, 1.0]  48       0.89      0.88</code></pre>
  </div>
</div>
<ul>
  <li><strong>هل تضيف الدورة شيئًا؟</strong> يقارن اختبار نسبة الإمكان النموذجين معها ومن دونها: 10.915 بدرجة حرية واحدة، و<span dir="ltr" style="white-space:nowrap">p = 0.00095</span>. ويجب أن يستخدم النموذجان الصفوف نفسها.</li>
  <li><strong>هل أثر الساعات خطي على مقياس لوغاريتم الأرجحية؟</strong> يعطي الحد التربيعي <span dir="ltr" style="white-space:nowrap">p = 0.08</span>. وهذا دليل ضعيف على وجود انحناء، وليس برهانًا على صحة الخط. وينبغي طرح السؤال من جديد عند توفر بيانات أكثر.</li>
  <li><strong>هل تلائم الاحتمالات البيانات؟</strong> في كل فئة من الاحتمال المتوقع ينبغي أن تكون النسبة المشاهدة قريبة منه. وأكبر فرق هو 0.06 في الفئتين الدنيا. وقد استُخدم المتدربون أنفسهم في ملاءمة النموذج، ولذلك تكون الفروق مع متدربين جدد أكبر عادةً.</li>
</ul>
<p>لا يفيد كثيرًا هنا الرسم المعتاد للبواقي مقابل القيم الملائَمة، لأن كل نتيجة 0 أو 1 فتقع النقاط دائمًا على منحنيين. اجمع المتدربين في فئات كما في الجدول.</p>

<h2 id="predict">الخطوة 5: التنبؤ بالاحتمالات</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>new &lt;- data.frame(hours = c(5, 10, 10, 15), course = c("no", "no", "yes", "no"))
eta &lt;- predict(fit, new, se.fit = TRUE)
z &lt;- qnorm(0.975)
round(cbind(p = plogis(eta$fit), low = plogis(eta$fit - z * eta$se.fit),
            high = plogis(eta$fit + z * eta$se.fit)), 2)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>     p  low high
1 0.17 0.09 0.30
2 0.52 0.39 0.66
3 0.81 0.68 0.89
4 0.85 0.70 0.93</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>new = pd.DataFrame({"hours": [5, 10, 10, 15], "course": ["no", "no", "yes", "no"]})
pred = fit.get_prediction(new).summary_frame(alpha=0.05)
print(pred[["predicted", "ci_lower", "ci_upper"]].round(2))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>   predicted  ci_lower  ci_upper
0       0.17      0.09      0.30
1       0.52      0.39      0.66
2       0.81      0.68      0.89
3       0.85      0.70      0.93</code></pre>
  </div>
</div>
<p>الصفوف هي 5 و10 و10 و15 ساعة؛ والثالث وحده مع الدورة. فبعد 10 ساعات من دون الدورة يبلغ الاحتمال المقدَّر 0.52 (فترة الثقة 95% من 0.39 إلى 0.66). وتُحسب الفترة على مقياس لوغاريتم الأرجحية ثم تُحوَّل، فلا يمكن أن تخرج عن المجال من 0 إلى 1. وهي تصف عدم اليقين في الاحتمال. أما المتدرب الواحد فإما أن ينجح أو لا ينجح.</p>
<p>الساعة الإضافية نفسها تغيّر الاحتمال بمقادير مختلفة. فمن دون الدورة تضيف 0.026 من ساعتين إلى 3 ساعات، و0.081 من 10 إلى 11 ساعة، و0.009 من 20 إلى 21 ساعة. ونسبة الأرجحية 1.39 في الحالات الثلاث.</p>

<h2 id="report">الخطوة 6: التقرير</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>or &lt;- exp(coef(fit))
ci &lt;- exp(confint.default(fit))
sprintf("%s: OR %.2f (95%% CI %.2f to %.2f)", names(or)[-1], or[-1], ci[-1, 1], ci[-1, 2])</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>[1] "hours: OR 1.39 (95% CI 1.24 to 1.56)"
[2] "courseyes: OR 3.77 (95% CI 1.66 to 8.57)"</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>for name in ratios.index[1:]:
    r = ratios.loc[name]
    print(f"{name}: OR {r['OR']:.2f} (95% CI {r['low']:.2f} to {r['high']:.2f})")</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>course[T.yes]: OR 3.77 (95% CI 1.66 to 8.57)
hours: OR 1.39 (95% CI 1.24 to 1.56)</code></pre>
  </div>
</div>
<div class="concept-box"><strong>فقرة للتقرير:</strong><p>سُجلت ساعات التدريب لـ 150 من 152 متدربًا، نجح منهم 84. وفي انحدار لوجستي يضم ساعات التدريب والدورة ارتبطت كل ساعة إضافية بأرجحية نجاح تعادل 1.39 مرة (فترة الثقة 95% من 1.24 إلى 1.56)، وارتبطت الدورة بأرجحية تعادل 3.77 مرة (من 1.66 إلى 8.57). وعند 10 ساعات بلغ الاحتمال المقدَّر للنجاح 0.52 (من 0.39 إلى 0.66) من دون الدورة و0.81 (من 0.68 إلى 0.89) معها.</p></div>
<p>اذكر الاحتمالات إلى جانب نسب الأرجحية، لأن كثيرًا من القراء يظنون أن نسبة الأرجحية نسبة احتمالين. وعبارة «ارتبط بـ» مقصودة: فقد اختار المتدربون الدورة بأنفسهم، وقد يختارها الأكثر حماسًا أكثر من غيرهم.</p>

<h2 id="differences">أين قد تفاجئك البرامج</h2>
<div style="max-width:100%;overflow-x:auto">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:anywhere">
<caption>الفروق والفخاخ في اللغتين</caption>
<thead><tr><th scope="col">الموضوع</th><th scope="col">R</th><th scope="col">Python</th></tr></thead>
<tbody>
<tr><th scope="row">نتيجة مخزنة نصًا</th><td>المستوى الأول للعامل يُعدّ 0</td><td>يتوقف <code dir="ltr">smf.logit</code> برسالة خطأ؛ أنشئ عمودًا بالقيمتين 0 و1</td></tr>
<tr><th scope="row">الناتج الافتراضي للأمر <code dir="ltr">predict</code></th><td>لوغاريتم الأرجحية؛ استخدم <code dir="ltr">type = "response"</code> للاحتمالات</td><td>الاحتمالات</td></tr>
<tr><th scope="row">فترات الثقة</th><td><code dir="ltr">confint.default</code>: فترات والد؛ <code dir="ltr">confint</code>: الإمكان الجانبي</td><td><code dir="ltr">conf_int</code>: فترات والد</td></tr>
<tr><th scope="row">الساعات تفصل المجموعتين تمامًا</th><td>تقديرات وأخطاء معيارية ضخمة مع تحذيرات</td><td>مثل ذلك، مع تحذيرات</td></tr>
<tr><th scope="row">دوال أخرى</th><td>–</td><td>تقلّص <code dir="ltr">LogisticRegression</code> في <span dir="ltr" style="white-space:nowrap">scikit-learn</span> المعاملات افتراضيًا</td></tr>
</tbody>
</table>
</div>
<p>فترات الإمكان الجانبي التي يعطيها <code dir="ltr">confint</code> لهذه البيانات هي من 1.25 إلى 1.58 للساعة ومن 1.70 إلى 8.85 للدورة. فاذكر نوع الفترة في التقرير. وبالإعدادات الافتراضية يعطي <span dir="ltr" style="white-space:nowrap">scikit-learn 1.9.1</span> نسبة أرجحية 3.10 للدورة بدلًا من 3.77، لأن الجزاء يسحب المعاملات نحو الصفر. وقد يفيد ذلك في التنبؤ، لكنه ليس تقدير الإمكان الأعظم الذي يعتمده هذا الدليل.</p>

<h2 id="practice">اختبر نفسك</h2>
<details class="clab-answer">
  <summary>1. ما نسبة الأرجحية لساعتين إضافيتين من التدريب؟</summary>
  <p>1.94، لأن <span dir="ltr" style="white-space:nowrap">exp(2 × 0.3303) = 1.94</span>. أما جمع النسبتين (<span dir="ltr" style="white-space:nowrap">2 × 1.39 = 2.78</span>) فخطأ: نسب الأرجحية تُضرب.</p>
</details>
<details class="clab-answer">
  <summary>2. نمذجت احتمال عدم النجاح بدلًا من النجاح. ماذا يحدث لنسب الأرجحية؟</summary>
  <p>تصبح مقلوباتها: <span dir="ltr" style="white-space:nowrap">1/1.39 = 0.72</span> للساعة و<span dir="ltr" style="white-space:nowrap">1/3.77 = 0.27</span> للدورة. وتبقى قيم p والملاءمة كما هي. وإذا بدت كل الإشارات معكوسة فتحقق من النتيجة التي عدّها البرنامج 1.</p>
</details>
<details class="clab-answer">
  <summary>3. كم ساعة من دون الدورة تعطي احتمالًا مقدَّرًا قدره 50%؟</summary>
  <p>عندئذ يكون لوغاريتم الأرجحية 0، فعدد الساعات <span dir="ltr" style="white-space:nowrap">3.208/0.3303 = 9.7</span>. ومع الدورة <span dir="ltr" style="white-space:nowrap">(3.208 − 1.327)/0.3303</span>، أي 5.7 ساعة. وهذا وصف لهؤلاء المتدربين، وليس وعدًا بأن الدورة توفر 4 ساعات.</p>
</details>

<h2 id="references">المراجع</h2>
<ul>
  <li>وثائق R: ‏<code dir="ltr">?glm</code> و<code dir="ltr">?predict.glm</code> و<code dir="ltr">?anova.glm</code> و<code dir="ltr">?confint</code>.</li>
  <li>وثائق statsmodels: ‏<code dir="ltr">statsmodels.formula.api.logit</code> و<code dir="ltr">get_prediction</code>. ووثائق <span dir="ltr" style="white-space:nowrap">scikit-learn</span>: ‏<code dir="ltr">LogisticRegression</code>.</li>
  <li>الدروس التي يعتمد عليها الدليل: <a href="/ar/modeling/extensions/logistic-regression/">الانحدار اللوجستي</a>، <a href="/ar/modeling/extensions/odds/">الأرجحية</a>، <a href="/ar/modeling/extensions/interpreting-logistic-coefficients/">تفسير معاملات الانحدار اللوجستي</a>؛ وتحليل كامل في <a href="/ar/modeling/case-study/">دراسة الحالة عن طيور البطريق</a>.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/software/multiple-linear-regression/">→ الدليل 6: الانحدار الخطي المتعدد</a>
    <a class="btn" href="/ar/software/before-after-control/">الدليل 8: قبل وبعد مع مجموعة ضابطة ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
