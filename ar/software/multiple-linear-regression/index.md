---
layout: default
title: "الدليل 6: الانحدار الخطي المتعدد في R وPython"
description: "ملاءمة انحدار بعدة متنبئات في R وPython: ميول معدَّلة ومتغير فئوي ومقارنة بالنموذج البسيط وفحوص وتنبؤ وتقرير."
permalink: /ar/software/multiple-linear-regression/
lang: ar
sidebar: false
learning_resource: true
translation_pair: software-multiple-linear-regression
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">البرمجيات</span>
      <span class="badge">الدليل 6</span>
      <span class="badge">R وPython</span>
    </div>
    <h1>الانحدار الخطي المتعدد في R وPython</h1>
    <p><a href="/software/multiple-linear-regression/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">استخدم عدة متنبئات معًا، أحدها فئوي، وانتهِ بفقرة للتقرير. تتبع اللغتان الخطوات الست نفسها وتعطيان الأعداد نفسها.</p>
    <p class="muted-mini">البيانات مبتكرة: 80 جولة توصيل لساعٍ واحد، مع المسافة بالكيلومتر وعدد الطرود وحالة المرور والزمن بالدقيقة.</p>
    <noscript><p class="muted-mini">من دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/ar/software/">نظرة عامة على البرمجيات</a>
      <a class="btn btn-outline" href="/ar/software/simple-linear-regression/">الدليل 4: الانحدار الخطي البسيط</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="في هذه الصفحة"><details><summary>في هذه الصفحة</summary><ol>
  <li><a href="#start">قبل أن تبدأ</a></li>
  <li><a href="#load">الخطوة 1: التحميل والنظر إلى البيانات</a></li>
  <li><a href="#fit">الخطوة 2: ملاءمة النموذج</a></li>
  <li><a href="#compare">الخطوة 3: المقارنة بالانحدار البسيط</a></li>
  <li><a href="#check">الخطوة 4: فحص النموذج</a></li>
  <li><a href="#predict">الخطوة 5: التنبؤ</a></li>
  <li><a href="#report">الخطوة 6: التقرير</a></li>
  <li><a href="#differences">أين قد تفاجئك البرامج</a></li>
  <li><a href="#practice">اختبر نفسك</a></li>
  <li><a href="#references">المراجع</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="start">قبل أن تبدأ</h2>
<p>السؤال: كم يزيد زمن الجولة مع كل كيلومتر إضافي، ومع كل طرد إضافي، وفي ساعة الازدحام؟ تحمل الجولات الأطول طرودًا أكثر أيضًا، فيخلط خط الانحدار على المسافة وحدها بين الأمرين. ويفصل الانحدار المتعدد بينهما بقدر ما تسمح به البيانات.</p>
<p>تفترض الطريقة أن متوسط الزمن هو مجموع حدود النموذج، وأن الأخطاء مستقلة، وأن تشتتها ثابت. وتفترض الفترات الدقيقة أيضًا أن الأخطاء تتبع التوزيع الطبيعي. ابدأ أولًا بدليل <a href="/ar/software/simple-linear-regression/">الانحدار الخطي البسيط</a>.</p>
<p>تحتاج إلى <span dir="ltr" style="white-space:nowrap">R 4.0</span> أو أحدث، أو إلى <span dir="ltr" style="white-space:nowrap">Python 3</span> مع pandas وMatplotlib و<span dir="ltr" style="white-space:nowrap">statsmodels 0.14</span> أو أحدث. المخرجات أدناه من <span dir="ltr" style="white-space:nowrap">R 4.3.3</span> و<span dir="ltr" style="white-space:nowrap">pandas 3.0.5</span> و<span dir="ltr" style="white-space:nowrap">statsmodels 0.15.0</span>.</p>
<ul>
  <li><a href="/software/multiple-linear-regression/tours.csv" download>البيانات: tours.csv</a></li>
  <li><a href="/software/multiple-linear-regression/multiple-linear-regression.R" download>نص R: multiple-linear-regression.R</a></li>
  <li><a href="/software/multiple-linear-regression/multiple-linear-regression.py" download>نص Python: multiple-linear-regression.py</a></li>
</ul>

<h2 id="load">الخطوة 1: التحميل والنظر إلى البيانات</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>url &lt;- "https://easystatisticsacademy.com/software/multiple-linear-regression/tours.csv"
d &lt;- read.csv(url, stringsAsFactors = TRUE)
summary(d[, -1])
d &lt;- d[complete.cases(d), ]
nrow(d)
round(cor(d$distance_km, d$parcels), 2)
pairs(d[, c("minutes", "distance_km", "parcels")])</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>  distance_km        parcels       traffic      minutes
 Min.   : 1.500   Min.   : 1.000   calm:46   Min.   :13.00
 1st Qu.: 6.500   1st Qu.: 4.000   rush:34   1st Qu.:32.00
 Median : 9.700   Median : 7.000             Median :45.00
 Mean   : 9.536   Mean   : 6.888             Mean   :44.85
 3rd Qu.:12.825   3rd Qu.:10.000             3rd Qu.:57.00
 Max.   :21.400   Max.   :12.000             Max.   :88.00
                                             NA's   :2
[1] 78
[1] 0.7</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import matplotlib.pyplot as plt
import pandas as pd
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm

url = "https://easystatisticsacademy.com/software/multiple-linear-regression/tours.csv"
d = pd.read_csv(url)
print(d[["distance_km", "parcels", "minutes"]].describe().round(2))
print(d["traffic"].value_counts().to_dict())
d = d.dropna()
print(len(d))
print(round(d["distance_km"].corr(d["parcels"]), 2))
pd.plotting.scatter_matrix(d[["minutes", "distance_km", "parcels"]])
plt.show()</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>       distance_km  parcels  minutes
count        80.00    80.00    78.00
mean          9.54     6.89    44.85
std           4.62     3.19    16.45
min           1.50     1.00    13.00
25%           6.50     4.00    32.00
50%           9.70     7.00    45.00
75%          12.82    10.00    57.00
max          21.40    12.00    88.00
{'calm': 46, 'rush': 34}
78
0.7</code></pre>
  </div>
</div>
<p>لا زمن لجولتين، فتبقى 78 جولة. والارتباط بين المسافة وعدد الطرود 0.70: فالجولات ذات الطرود الكثيرة طويلة عادةً. ولهذا يحتاج المتنبئان إلى نموذج واحد مشترك.</p>
<svg viewBox="0 0 340 230" role="img" aria-labelledby="mlr-fit-t mlr-fit-d" direction="ltr" style="display:block;width:100%;max-width:520px;height:auto;margin:1rem auto" font-size="13" fill="#102a43"><title id="mlr-fit-t">زمن الجولة مقابل المسافة وعدد الطرود</title><desc id="mlr-fit-d">مخطط انتشار لـ 78 جولة. تقع الجولات ذات الطرود الكثيرة (نقاط ممتلئة) في الغالب إلى اليمين وفوق الجولات ذات الطرود القليلة (دوائر مفرغة). ويرتفع خط الانحدار البسيط من نحو 19 دقيقة عند 1.5 كم إلى نحو 83 دقيقة عند 21.4 كم.</desc><text x="40" y="207" text-anchor="middle">0</text><text x="112" y="207" text-anchor="middle">6</text><text x="184" y="207" text-anchor="middle">12</text><text x="256" y="207" text-anchor="middle">18</text><text x="328" y="207" text-anchor="middle">24</text><line x1="40" x2="328" y1="190.0" y2="190.0" stroke="#dce7ec"/><text x="34" y="194" text-anchor="end">0</text><line x1="40" x2="328" y1="130.7" y2="130.7" stroke="#dce7ec"/><text x="34" y="135" text-anchor="end">30</text><line x1="40" x2="328" y1="71.3" y2="71.3" stroke="#dce7ec"/><text x="34" y="75" text-anchor="end">60</text><line x1="40" x2="328" y1="12.0" y2="12.0" stroke="#dce7ec"/><text x="34" y="16" text-anchor="end">90</text><text x="184" y="225" text-anchor="middle">المسافة (كم)؛ عموديًا: الزمن (دقيقة)</text><circle cx="268.0" cy="53.5" r="3.4" fill="#0f766e"/><circle cx="203.2" cy="47.6" r="3.4" fill="#0f766e"/><circle cx="58.0" cy="164.3" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="257.2" cy="59.5" r="3.4" fill="#0f766e"/><circle cx="161.2" cy="101.0" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="260.8" cy="49.6" r="3.4" fill="#0f766e"/><circle cx="186.4" cy="95.1" r="3.4" fill="#0f766e"/><circle cx="152.8" cy="106.9" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="166.0" cy="108.9" r="3.4" fill="#0f766e"/><circle cx="125.2" cy="118.8" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="137.2" cy="89.1" r="3.4" fill="#0f766e"/><circle cx="137.2" cy="124.7" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="116.8" cy="124.7" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="118.0" cy="118.8" r="3.4" fill="#0f766e"/><circle cx="166.0" cy="73.3" r="3.4" fill="#0f766e"/><circle cx="296.8" cy="16.0" r="3.4" fill="#0f766e"/><circle cx="140.8" cy="101.0" r="3.4" fill="#0f766e"/><circle cx="88.0" cy="138.6" r="3.4" fill="#0f766e"/><circle cx="204.4" cy="57.5" r="3.4" fill="#0f766e"/><circle cx="101.2" cy="134.6" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="115.6" cy="95.1" r="3.4" fill="#0f766e"/><circle cx="152.8" cy="106.9" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="160.0" cy="71.3" r="3.4" fill="#0f766e"/><circle cx="257.2" cy="67.4" r="3.4" fill="#0f766e"/><circle cx="131.2" cy="130.7" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="208.0" cy="81.2" r="3.4" fill="#0f766e"/><circle cx="88.0" cy="148.5" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="180.4" cy="101.0" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="206.8" cy="91.1" r="3.4" fill="#0f766e"/><circle cx="71.2" cy="154.4" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="119.2" cy="114.8" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="88.0" cy="130.7" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="194.8" cy="59.5" r="3.4" fill="#0f766e"/><circle cx="161.2" cy="91.1" r="3.4" fill="#0f766e"/><circle cx="72.4" cy="148.5" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="155.2" cy="101.0" r="3.4" fill="#0f766e"/><circle cx="73.6" cy="160.3" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="193.6" cy="81.2" r="3.4" fill="#0f766e"/><circle cx="118.0" cy="130.7" r="3.4" fill="#0f766e"/><circle cx="158.8" cy="81.2" r="3.4" fill="#0f766e"/><circle cx="151.6" cy="61.4" r="3.4" fill="#0f766e"/><circle cx="228.4" cy="63.4" r="3.4" fill="#0f766e"/><circle cx="149.2" cy="106.9" r="3.4" fill="#0f766e"/><circle cx="92.8" cy="136.6" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="146.8" cy="103.0" r="3.4" fill="#0f766e"/><circle cx="160.0" cy="105.0" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="170.8" cy="83.2" r="3.4" fill="#0f766e"/><circle cx="120.4" cy="101.0" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="178.0" cy="103.0" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="209.2" cy="97.0" r="3.4" fill="#0f766e"/><circle cx="124.0" cy="91.1" r="3.4" fill="#0f766e"/><circle cx="58.0" cy="158.4" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="138.4" cy="126.7" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="187.6" cy="57.5" r="3.4" fill="#0f766e"/><circle cx="215.2" cy="75.3" r="3.4" fill="#0f766e"/><circle cx="58.0" cy="148.5" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="157.6" cy="116.8" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="82.0" cy="150.4" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="132.4" cy="126.7" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="61.6" cy="152.4" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="114.4" cy="140.6" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="192.4" cy="73.3" r="3.4" fill="#0f766e"/><circle cx="170.8" cy="91.1" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="174.4" cy="77.3" r="3.4" fill="#0f766e"/><circle cx="198.4" cy="89.1" r="3.4" fill="#0f766e"/><circle cx="162.4" cy="106.9" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="72.4" cy="162.3" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="133.6" cy="101.0" r="3.4" fill="#0f766e"/><circle cx="222.4" cy="77.3" r="3.4" fill="#0f766e"/><circle cx="232.0" cy="59.5" r="3.4" fill="#0f766e"/><circle cx="221.2" cy="59.5" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="180.4" cy="93.1" r="3.4" fill="#0f766e"/><circle cx="131.2" cy="126.7" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="196.0" cy="93.1" r="3.4" fill="#0f766e"/><circle cx="204.4" cy="69.4" r="3.4" fill="#0f766e"/><circle cx="130.0" cy="128.7" r="3.4" fill="#fff" stroke="#0f766e" stroke-width="1.6"/><circle cx="226.0" cy="59.5" r="3.4" fill="#0f766e"/><circle cx="88.0" cy="99.0" r="3.4" fill="#0f766e"/><line x1="58.0" y1="152.9" x2="296.8" y2="26.4" stroke="#9a3412" stroke-width="2.5"/></svg>
<p>النقاط الممتلئة جولات فيها 7 طرود أو أكثر، والدوائر المفرغة جولات فيها طرود أقل. والخط هو الانحدار البسيط على المسافة. وعند المسافة نفسها تقع النقاط الممتلئة أعلى في الغالب، فالمسافة وحدها لا تكفي.</p>

<h2 id="fit">الخطوة 2: ملاءمة النموذج</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>fit &lt;- lm(minutes ~ distance_km + parcels + traffic, data = d)
signif(coef(summary(fit)), 3)
round(confint(fit), 2)
round(c(residual_sd = sigma(fit), adj_r2 = summary(fit)$adj.r.squared), 3)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>            Estimate Std. Error t value Pr(&gt;|t|)
(Intercept)     8.27      1.460    5.65 2.81e-07
distance_km     2.15      0.177   12.10 2.70e-19
parcels         1.87      0.255    7.35 2.17e-10
trafficrush     6.74      1.170    5.75 1.87e-07
            2.5 % 97.5 %
(Intercept)  5.35  11.19
distance_km  1.80   2.51
parcels      1.36   2.38
trafficrush  4.40   9.07
residual_sd      adj_r2
      5.019       0.907</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>fit = smf.ols("minutes ~ distance_km + parcels + traffic", data=d).fit()
table = pd.DataFrame({"estimate": fit.params, "SE": fit.bse, "t": fit.tvalues})
print(table.round(3))
print(fit.pvalues.map("{:.2e}".format).to_string())
print(fit.conf_int().round(2).to_string(header=["low", "high"]))
print(f"residual SD {fit.mse_resid ** 0.5:.3f}, adjusted R2 {fit.rsquared_adj:.3f}")</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>                 estimate     SE       t
Intercept           8.269  1.463   5.651
traffic[T.rush]     6.739  1.172   5.751
distance_km         2.152  0.177  12.147
parcels             1.872  0.255   7.351
Intercept          2.81e-07
traffic[T.rush]    1.87e-07
distance_km        2.70e-19
parcels            2.17e-10
                  low   high
Intercept        5.35  11.19
traffic[T.rush]  4.40   9.07
distance_km      1.80   2.51
parcels          1.36   2.38
residual SD 5.019, adjusted R2 0.907</code></pre>
  </div>
</div>
<p>اقرأ كل معامل مع تثبيت المتنبئات الأخرى:</p>
<ul>
  <li><strong>المسافة:</strong> 2.15 دقيقة إضافية في المتوسط لكل كيلومتر (فترة الثقة 95% من 1.80 إلى 2.51)، لجولات لها عدد الطرود نفسه وحالة المرور نفسها.</li>
  <li><strong>الطرود:</strong> 1.87 دقيقة إضافية لكل طرد (من 1.36 إلى 2.38)، عند المسافة نفسها وحالة المرور نفسها.</li>
  <li><strong>المرور:</strong> 6.74 دقيقة إضافية في ساعة الازدحام مقارنةً بالمرور الهادئ (من 4.40 إلى 9.07). والفئة <code dir="ltr">calm</code> هي الفئة المرجعية لأنها الأولى أبجديًا.</li>
</ul>
<p>الحد الثابت 8.27 دقيقة يخص جولة طولها 0 كم وعدد طرودها 0 في مرور هادئ. ولا توجد جولة كهذه، فلا تفسّره. والانحراف المعياري للبواقي 5.019 دقيقة، وR² المعدَّل 0.907.</p>

<h2 id="compare">الخطوة 3: المقارنة بالانحدار البسيط</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>simple &lt;- lm(minutes ~ distance_km, data = d)
round(c(simple = coef(simple)[["distance_km"]],
        multiple = coef(fit)[["distance_km"]]), 2)
anova(simple, fit)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>  simple multiple
    3.21     2.15
Analysis of Variance Table

Model 1: minutes ~ distance_km
Model 2: minutes ~ distance_km + parcels + traffic
  Res.Df    RSS Df Sum of Sq     F    Pr(&gt;F)
1     76 4149.6
2     74 1863.7  2    2285.8 45.38 1.375e-13 ***
---
Signif. codes:  0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>simple = smf.ols("minutes ~ distance_km", data=d).fit()
print(f"simple {simple.params['distance_km']:.2f}, "
      f"multiple {fit.params['distance_km']:.2f}")
f = anova_lm(simple, fit).iloc[1]
print(f"F({f['df_diff']:.0f}, {f['df_resid']:.0f}) = {f['F']:.2f}, p = {f['Pr(&gt;F)']:.1e}")</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>simple 3.21, multiple 2.15
F(2, 74) = 45.38, p = 1.4e-13</code></pre>
  </div>
</div>
<p>مع المسافة وحدها يبلغ الميل 3.21 دقيقة لكل كيلومتر. ومع إدخال الطرود والمرور في النموذج يصبح 2.15. فالميل البسيط يتضمن أيضًا زمن الطرود الإضافية في الجولات الأطول:</p>
<ul>
  <li>من الطرود: <span dir="ltr" style="white-space:nowrap">1.87 × 0.487 = 0.91</span>، لأن كل كيلومتر إضافي يصاحبه في المتوسط 0.487 طرد إضافي؛</li>
  <li>من المرور: <span dir="ltr" style="white-space:nowrap">6.74 × 0.0223 = 0.15</span>، لأن الجولات الأطول كانت في ساعة الازدحام أكثر بقليل؛</li>
  <li>المجموع: <span dir="ltr">2.15 + 0.91 + 0.15 = 3.21</span>.</li>
</ul>
<p>ليس أي من الميلين خاطئًا، بل يجيبان عن سؤالين مختلفين. استخدم 3.21 للتنبؤ بالزمن عندما لا تُعرف إلا المسافة. واستخدم 2.15 لسؤال «ماذا يضيف كيلومتر آخر مع ثبات الطرود والمرور؟».</p>
<p>يقارن اختبار F بين النموذجين. والقيمة <span dir="ltr" style="white-space:nowrap">F = 45.38</span> بدرجتي حرية 2 و74 (<span dir="ltr" style="white-space:nowrap">p = 1.4 × 10⁻¹³</span>) دليل قوي على أن أحد المتنبئين المضافين على الأقل مرتبط بالزمن عند تثبيت المسافة. ويجب أن يستخدم النموذجان الصفوف نفسها، ولهذا حُذفت الصفوف الناقصة في الخطوة 1.</p>

<h2 id="check">الخطوة 4: فحص النموذج</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>plot(fitted(fit), resid(fit)); abline(h = 0)
round(tapply(resid(fit), d$traffic, sd), 1)
round(range(rstandard(fit)), 2)
others &lt;- lm(distance_km ~ parcels + traffic, data = d)
round(1 / (1 - summary(others)$r.squared), 2)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>calm rush
 4.9  5.1
[1] -2.28  2.47
[1] 2.01</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>plt.scatter(fit.fittedvalues, fit.resid)
plt.axhline(0)
plt.show()
print(fit.resid.groupby(d["traffic"]).std().round(1).to_dict())
standardized = fit.get_influence().resid_studentized_internal
print(round(standardized.min(), 2), round(standardized.max(), 2))
others = smf.ols("distance_km ~ parcels + traffic", data=d).fit()
print(round(1 / (1 - others.rsquared), 2))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>{'calm': 4.9, 'rush': 5.1}
-2.28 2.47
2.01</code></pre>
  </div>
</div>
<ul>
  <li><strong>الشكل والتشتت:</strong> ينبغي أن يُظهر الرسم شريطًا حول الصفر بلا نمط. والانحرافان المعياريان للبواقي في المرور الهادئ وفي الازدحام، 4.9 و5.1 دقيقة، متقاربان. ولا يضيف حد مربع المسافة إلا القليل (<span dir="ltr" style="white-space:nowrap">p = 0.73</span>).</li>
  <li><strong>جولات غير معتادة:</strong> تمتد البواقي المعيارية من <span dir="ltr" style="white-space:nowrap">−2.28</span> إلى 2.47. وهذا ليس لافتًا في 78 جولة.</li>
  <li><strong>التعددية الخطية:</strong> عامل تضخم التباين للمسافة 2.01. فتباين معاملها ضعف ما كان سيكون عليه لو لم ترتبط المسافة بالمتنبئين الآخرين، ويعادل خطؤه المعياري <span dir="ltr" style="white-space:nowrap">√2.01 = 1.42</span> مرة من قيمته في تلك الحالة.</li>
</ul>
<p>لا يمكن قراءة الاستقلال من هذه الأعداد. فقد تشترك جولات اليوم نفسه في الطقس وحالة المرور. ويعرض درس <a href="/ar/modeling/diagnostics/residual-plots/">مخططات البواقي</a> أنماطًا نموذجية.</p>

<h2 id="predict">الخطوة 5: التنبؤ</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>new &lt;- data.frame(distance_km = 10, parcels = 6, traffic = "rush")
round(predict(fit, new, interval = "confidence"), 1)
round(predict(fit, new, interval = "prediction"), 1)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>   fit  lwr  upr
1 47.8 45.9 49.6
   fit  lwr  upr
1 47.8 37.6 57.9</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>new = pd.DataFrame({"distance_km": [10], "parcels": [6], "traffic": ["rush"]})
p = fit.get_prediction(new).summary_frame(alpha=0.05).iloc[0]
print(f"mean {p['mean']:.1f}, 95% CI {p['mean_ci_lower']:.1f} to {p['mean_ci_upper']:.1f}")
print(f"one tour: {p['obs_ci_lower']:.1f} to {p['obs_ci_upper']:.1f}")</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>mean 47.8, 95% CI 45.9 to 49.6
one tour: 37.6 to 57.9</code></pre>
  </div>
</div>
<p>لجولات طولها 10 كم وفيها 6 طرود في ساعة الازدحام يبلغ متوسط الزمن المقدَّر 47.8 دقيقة (فترة الثقة 95% من 45.9 إلى 49.6). ولجولة واحدة كهذه تمتد فترة التنبؤ 95% من 37.6 إلى 57.9 دقيقة. استخدم الفترة الثانية لتخطيط جولة واحدة.</p>

<h2 id="report">الخطوة 6: التقرير</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>b &lt;- coef(fit)
ci &lt;- confint(fit)
sprintf("%s: %.2f (95%% CI %.2f to %.2f)", names(b)[-1], b[-1], ci[-1, 1], ci[-1, 2])</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>[1] "distance_km: 2.15 (95% CI 1.80 to 2.51)"
[2] "parcels: 1.87 (95% CI 1.36 to 2.38)"
[3] "trafficrush: 6.74 (95% CI 4.40 to 9.07)"</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>ci = fit.conf_int()
for name in fit.params.index[1:]:
    print(f"{name}: {fit.params[name]:.2f} "
          f"(95% CI {ci.loc[name, 0]:.2f} to {ci.loc[name, 1]:.2f})")</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>traffic[T.rush]: 6.74 (95% CI 4.40 to 9.07)
distance_km: 2.15 (95% CI 1.80 to 2.51)
parcels: 1.87 (95% CI 1.36 to 2.38)</code></pre>
  </div>
</div>
<div class="concept-box"><strong>فقرة للتقرير:</strong><p>سُجل الزمن لـ 78 من 80 جولة. وفي انحدار خطي متعدد يضم المسافة وعدد الطرود وحالة المرور ارتبط كل كيلومتر إضافي بزيادة قدرها 2.15 دقيقة (فترة الثقة 95% من 1.80 إلى 2.51)، وكل طرد إضافي بزيادة قدرها 1.87 دقيقة (من 1.36 إلى 2.38)، مع تثبيت المتنبئات الأخرى. واستغرقت جولات ساعة الازدحام 6.74 دقيقة أكثر في المتوسط (من 4.40 إلى 9.07). وبلغ الانحراف المعياري للبواقي 5.0 دقائق (<span dir="ltr" style="white-space:nowrap">R² = 0.91</span> المعدَّل).</p></div>
<p>عبارة «ارتبط بـ» مقصودة. فالجولات رُصدت ولم توزَّع عشوائيًا، وثمة أسباب أخرى كالطقس ليست في النموذج.</p>

<h2 id="differences">أين قد تفاجئك البرامج</h2>
<div style="max-width:100%;overflow-x:auto">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:anywhere">
<caption>الفروق والفخاخ في اللغتين</caption>
<thead><tr><th scope="col">الموضوع</th><th scope="col">R</th><th scope="col">Python</th></tr></thead>
<tbody>
<tr><th scope="row">اسم حد الفئة</th><td><code dir="ltr">trafficrush</code></td><td><code dir="ltr">traffic[T.rush]</code></td></tr>
<tr><th scope="row">ترتيب المعاملات</th><td>كما في الصيغة</td><td>الفئات أولًا</td></tr>
<tr><th scope="row">القيم المفقودة</th><td>تُحذف الصفوف من دون رسالة</td><td>تُحذف الصفوف من دون رسالة</td></tr>
<tr><th scope="row">فئات مرمَّزة بالعددين 1 و2</th><td>تُعامل كعدد من دون <code dir="ltr">factor()</code></td><td>تُعامل كعدد من دون <code dir="ltr">C()</code></td></tr>
<tr><th scope="row">واجهة المصفوفات</th><td>الحد الثابت مضمَّن</td><td>لا حد ثابتًا في <code dir="ltr">sm.OLS</code> ما لم تضفه</td></tr>
</tbody>
</table>
</div>
<p>تختلف الأسماء ويختلف الترتيب، لكن الأعداد واحدة. اقرأ المعامل دائمًا باسمه لا بموضعه.</p>

<h2 id="practice">اختبر نفسك</h2>
<details class="clab-answer">
  <summary>1. جعلت <code dir="ltr">rush</code> الفئة المرجعية. أي الأعداد تتغير؟</summary>
  <p>يغيّر معامل المرور إشارته: <span dir="ltr" style="white-space:nowrap">−6.74</span> للمرور الهادئ. ويصبح الحد الثابت <span dir="ltr" style="white-space:nowrap">8.27 + 6.74 = 15.01</span>. وتبقى المعاملات الأخرى والتنبؤات والبواقي وR² كما هي. فهو النموذج نفسه موصوفًا من الجهة الأخرى.</p>
</details>
<details class="clab-answer">
  <summary>2. معامل المسافة (2.15) أكبر من معامل الطرود (1.87). هل المسافة أهم؟</summary>
  <p>لا معنى لهذه المقارنة لأن الوحدتين مختلفتان: دقيقة لكل كيلومتر ودقيقة لكل طرد. فلو قيست المسافة بالمتر لكان معاملها 0.00215. قارن الأثرين عند تغيرات واقعية، مثل 5 كم إضافية (10.8 دقيقة) و5 طرود إضافية (9.4 دقيقة).</p>
</details>
<details class="clab-answer">
  <summary>3. يعطي النموذج 53.2 دقيقة لمسافة 20 كم مع طرد واحد في مرور هادئ. وتصل المسافات في البيانات إلى 21.4 كم. هل تستخدم هذا العدد؟</summary>
  <p>بحذر شديد فقط. فكل قيمة تقع ضمن مداها، لكن هذه التركيبة لا ترد في البيانات: أطول جولة بطرد واحد هي 4.4 كم. وهذا استقراء خارجي خفي، ولا تحذّرك منه أي من اللغتين. راجع درس <a href="/ar/modeling/diagnostics/leverage/">الرفع</a>.</p>
</details>

<h2 id="references">المراجع</h2>
<ul>
  <li>وثائق R: ‏<code dir="ltr">?lm</code> و<code dir="ltr">?anova.lm</code> و<code dir="ltr">?predict.lm</code>.</li>
  <li>وثائق statsmodels: ‏<code dir="ltr">statsmodels.formula.api.ols</code> و<code dir="ltr">anova_lm</code> و<code dir="ltr">get_prediction</code>.</li>
  <li>الدروس التي يعتمد عليها الدليل: <a href="/ar/modeling/multiple-regression/adjusted-effects/">الآثار المعدَّلة</a>، <a href="/ar/modeling/multiple-regression/dummy-variables/">المتغيرات الصورية</a>، <a href="/ar/modeling/multiple-regression/multicollinearity/">التعددية الخطية</a>.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/software/compare-several-groups/">→ الدليل 5: مقارنة عدة مجموعات</a>
    <a class="btn btn-outline" href="/ar/modeling/multiple-regression/">دروس الانحدار المتعدد</a>
    <a class="btn" href="/ar/software/logistic-regression/">الدليل 7: الانحدار اللوجستي ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
