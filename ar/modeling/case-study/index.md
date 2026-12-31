---
layout: default
title: "دراسة حالة: التنبؤ بجنس البطاريق بالانحدار اللوجستي"
description: "انحدار لوجستي كامل ببيانات بطاريق حقيقية: السؤال والنموذج والفحص والتحقق المتقاطع حسب الأعشاش وتحليل الحساسية والتقرير، بلغتي R وPython."
permalink: /ar/modeling/case-study/
lang: ar
sidebar: false
learning_resource: true
translation_pair: modeling-case-study
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">النمذجة</span>
      <span class="badge">دراسة حالة</span>
      <span class="badge">R وPython</span>
    </div>
    <h1>دراسة حالة: التنبؤ بجنس البطاريق بالانحدار اللوجستي</h1>
    <p><a href="/modeling/case-study/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">من سؤال جوابه نعم أو لا إلى نموذج يُختبر على طيور لم يرها قط: البيانات والملاءمة والفحص والتقييم المنصف والتقرير.</p>
    <p class="muted-mini">البيانات حقيقية: 146 من بطاريق أديلي قرب محطة بالمر في القارة القطبية الجنوبية، قيست من 2007 إلى 2009.</p>
    <noscript><p class="muted-mini">دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/ar/modeling/">قسم النمذجة</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="في هذه الصفحة"><details><summary>في هذه الصفحة</summary><ol>
  <li><a href="#question">الخطوة 1: السؤال</a></li>
  <li><a href="#data">الخطوة 2: البيانات والتصميم</a></li>
  <li><a href="#look">الخطوة 3: انظر إلى القياسات</a></li>
  <li><a href="#method">الخطوة 4: الطريقة</a></li>
  <li><a href="#fit">الخطوة 5: لائم النموذج</a></li>
  <li><a href="#check">الخطوة 6: افحص النموذج</a></li>
  <li><a href="#new">الخطوة 7: ما مدى نجاحه مع أعشاش جديدة؟</a></li>
  <li><a href="#choices">الخطوة 8: هل تعتمد الإجابة على اختياراتنا؟</a></li>
  <li><a href="#report">الخطوة 9: التقرير</a></li>
  <li><a href="#limits">الخطوة 10: ما الذي لا تبيّنه النتيجة؟</a></li>
  <li><a href="#practice">اختبر نفسك</a></li>
  <li><a href="#references">المراجع</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="question">الخطوة 1: السؤال</h2>
<p>يتشابه ذكور بطريق أديلي وإناثه في المظهر. وأضمن طريقة للتمييز بينهما فحص الدم. أما قياس الطائر فأسهل. ولذلك نسأل:</p>
<p><strong>ما مدى جودة التنبؤ بجنس بطريق أديلي البالغ من طول منقاره وعمقه ومن كتلة جسمه، لطيور من أعشاش جديدة؟</strong></p>
<p>هذا سؤال عن <strong>التنبؤ</strong>، ولا نسأل لماذا يختلف الجنسان. وعبارة «من أعشاش جديدة» هي التي تحدد كيف يجب اختبار النموذج. انظر <a href="/ar/modeling/foundations/prediction-vs-explanation/">التنبؤ مقابل التفسير</a>.</p>

<h2 id="data">الخطوة 2: البيانات والتصميم</h2>
<p>هذه هي بطاريق <a href="/ar/applied-statistics/case-study/">دراسة الحالة الأولى</a>، ومعها الآن قياسات المنقار والجناح. يحتوي الملف على صف لكل طائر، وعدد الصفوف 152.</p>
  <ul>
    <li><a href="/modeling/case-study/adelie-sex.csv" download>البيانات: <span dir="ltr">adelie-sex.csv</span></a></li>
    <li><a href="/modeling/case-study/case-study.R" download>نص R البرمجي: <span dir="ltr">case-study.R</span></a></li>
    <li><a href="/modeling/case-study/case-study.py" download>نص Python البرمجي: <span dir="ltr">case-study.py</span></a></li>
  </ul>
<div class="clab-tabs" data-label="لغة البرمجة">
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
<p class="clab-output-label">المخرجات</p>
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
<p class="clab-output-label">المخرجات</p>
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
<p>جنس 6 طيور غير معروف، فلا يمكن استخدامها. وللطيور الباقية وعددها 146 جميع القياسات: 73 أنثى و73 ذكرًا من 74 عشًّا. وفي 72 عشًّا يدخل الشريكان معًا، وفي عشّين يدخل طائر واحد فقط.</p>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">ماذا يخبرنا التصميم؟</p>
  <ul>
    <li><strong>نصف الطيور ذكور بحكم التصميم</strong>، لأن العيّنة أُخذت من أزواج. فالتخمين يصيب في 50% من الحالات.</li>
    <li><strong>الشريكان غير مستقلين.</strong> فإذا كان أحد طائري العش ذكرًا كان الآخر أنثى. وعند اختبار النموذج يجب أن يبقيا معًا.</li>
  </ul>
</div>

<h2 id="look">الخطوة 3: انظر إلى القياسات</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>x &lt;- c("length_mm", "depth_mm", "mass_g")
round(sapply(split(d[x], d$sex), colMeans), 1)
round(sapply(split(d[x], d$sex), function(g) sapply(g, sd)), 1)</code></pre>
<p class="clab-output-label">المخرجات</p>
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
<p class="clab-output-label">المخرجات</p>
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
<p>الذكور أكبر في المتوسط في القياسات الثلاثة. ويبلغ الفرق بين المجموعتين نحو 1.5 انحراف معياري في طول المنقار وعمقه، وأكثر قليلًا من انحرافين في كتلة الجسم.</p>
<svg viewBox="0 0 360 262" role="img" aria-labelledby="cs2-t cs2-d" direction="ltr" style="display:block;width:100%;max-width:560px;height:auto;margin:1rem auto" font-size="12" fill="#102a43"><title id="cs2-t">عمق المنقار وكتلة الجسم لدى 146 بطريقًا</title><desc id="cs2-d">مخطط انتشار. يقع الذكور غالبًا في أعلى اليمين والإناث في أسفل اليسار مع تداخل في الوسط. ولإحدى الإناث منقار عميق على نحو غير معتاد.</desc><line x1="46" x2="342" y1="174.6" y2="174.6" stroke="#dce7ec"/><text x="40" y="178.6" text-anchor="end">16</text><line x1="46" x2="342" y1="123.7" y2="123.7" stroke="#dce7ec"/><text x="40" y="127.7" text-anchor="end">18</text><line x1="46" x2="342" y1="72.9" y2="72.9" stroke="#dce7ec"/><text x="40" y="76.9" text-anchor="end">20</text><line x1="46" x2="342" y1="22.0" y2="22.0" stroke="#dce7ec"/><text x="40" y="26.0" text-anchor="end">22</text><text x="75.6" y="218" text-anchor="middle">3000</text><text x="149.6" y="218" text-anchor="middle">3500</text><text x="223.6" y="218" text-anchor="middle">4000</text><text x="297.6" y="218" text-anchor="middle">4500</text><line x1="46" x2="342" y1="200" y2="200" stroke="#102a43"/><circle cx="186.6" cy="105.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="191.2" y="136.2" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><rect x="109.8" y="120.9" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><rect x="139.4" y="87.9" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="171.8" cy="57.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="165.3" y="126.0" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="323.5" cy="83.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="102.4" y="131.1" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="194.0" cy="42.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="282.8" cy="44.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="176.4" y="126.0" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><rect x="139.4" y="95.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="297.6" cy="55.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="120.9" y="110.7" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="253.2" cy="34.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="132.0" y="113.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="164.4" cy="105.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="191.2" y="90.4" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="216.2" cy="121.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="194.0" cy="144.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="191.2" y="98.0" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="157.0" cy="108.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="102.4" y="123.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><rect x="95.0" y="105.7" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="216.2" cy="100.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="109.8" y="154.0" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="208.8" cy="121.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="117.2" y="126.0" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="208.8" cy="100.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="120.9" y="146.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="245.8" cy="44.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="216.2" cy="72.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="154.2" y="108.2" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><rect x="117.2" y="87.9" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="319.8" cy="95.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="95.0" y="120.9" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="208.8" cy="113.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="87.6" y="108.2" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="282.8" cy="80.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="72.8" y="148.9" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="312.4" cy="103.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="138.5" cy="98.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="139.4" y="123.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="245.8" cy="42.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="146.8" y="128.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="268.0" cy="100.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="139.4" y="123.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="231.0" cy="85.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="58.0" y="118.4" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="179.2" cy="108.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="154.2" y="133.6" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="194.0" cy="103.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="50.6" y="156.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="186.6" cy="95.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="95.0" y="148.9" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="282.8" cy="44.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="161.6" y="146.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="231.0" cy="118.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="50.6" y="143.8" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="216.2" cy="123.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="124.6" y="166.7" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="238.4" cy="95.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="80.2" y="156.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="290.2" cy="88.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="161.6" y="95.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="208.8" cy="113.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="154.2" y="141.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="245.8" cy="100.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="176.4" y="133.6" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="260.6" cy="111.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="176.4" y="151.4" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="208.8" cy="88.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="154.2" y="169.2" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="223.6" cy="95.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="102.4" y="141.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="327.2" cy="133.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="191.2" y="100.6" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="253.2" cy="88.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="124.6" y="126.0" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="157.0" cy="65.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="194.0" cy="85.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="146.8" y="105.7" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="216.2" cy="93.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="161.6" y="100.6" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><rect x="154.2" y="120.9" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="268.0" cy="121.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="132.0" y="143.8" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="290.2" cy="121.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="117.2" y="138.7" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="268.0" cy="100.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="176.4" y="105.7" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="275.4" cy="111.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="58.0" y="169.2" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="238.4" cy="111.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="180.1" y="123.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="330.9" cy="72.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="83.9" y="171.8" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="260.6" cy="72.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="61.7" y="105.7" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="157.0" cy="100.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="183.8" y="141.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="208.8" cy="72.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="98.7" y="146.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="338.3" cy="98.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="194.9" y="159.1" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="312.4" cy="65.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="102.4" y="128.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="264.3" cy="85.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="206.0" y="52.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="234.7" cy="116.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="58.0" y="146.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="190.3" cy="60.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="124.6" y="146.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="123.7" cy="108.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="95.0" y="141.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="149.6" cy="77.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="139.4" y="146.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="205.1" cy="111.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="80.2" y="174.3" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="223.6" cy="98.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="113.5" y="131.1" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="268.0" cy="116.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="80.2" y="143.8" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="223.6" cy="123.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="120.9" y="123.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="149.6" cy="93.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="146.8" y="108.2" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="293.9" cy="111.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="135.7" y="131.1" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="208.8" cy="136.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="98.7" y="133.6" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="219.9" cy="70.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="132.0" y="159.1" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="260.6" cy="126.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="132.0" y="143.8" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="145.9" cy="144.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="80.2" y="184.5" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="182.9" cy="149.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="72.8" y="151.4" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="171.8" cy="105.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="260.6" cy="108.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="143.1" y="110.7" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><rect x="139.4" y="126.0" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="186.6" cy="121.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><rect x="176.4" y="143.8" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><circle cx="223.6" cy="111.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="208.8" cy="55.1" r="8" fill="none" stroke="#b42318" stroke-width="1.6"/><text x="194" y="236" text-anchor="middle">كتلة الجسم (غرام)</text><text x="12" y="111" text-anchor="middle" transform="rotate(-90 12 111)">عمق المنقار (مم)</text><circle cx="130" cy="250" r="3.2" fill="#0f766e"/><text x="140" y="254">ذكر</text><rect x="207" y="247.2" width="5.6" height="5.6" fill="#fff" stroke="#b45309" stroke-width="1.4"/><text x="220" y="254">أنثى</text></svg>
<p>لا يفصل أي خط بين المجموعتين فصلًا تامًا، لكن قياسين معًا أفضل من قياس واحد. وتشير الدائرة الحمراء إلى أنثى سنعود إليها في الخطوة 6.</p>

<h2 id="method">الخطوة 4: الطريقة</h2>
<p>لمتغير النتيجة فئتان، ولذلك نستخدم <a href="/ar/modeling/extensions/logistic-regression/">الانحدار اللوجستي</a>. وهو يعطي كل طائر احتمال أن يكون ذكرًا، لا مجرد إجابة بنعم أو لا. ونُدخل الكتلة بوحدة 100 غرام، لأن الغرام الواحد خطوة أصغر من أن تُفسَّر.</p>
<p>في النموذج ثلاثة ميول، وفي المجموعة الأصغر 73 طائرًا. وهذا يكفي لنموذج بسيط، لكنه لا يكفي لبحث طويل بين نماذج كثيرة. وفي دراستك الخاصة دوّن اختيار المتنبئات قبل أن ترى أي نتيجة.</p>

<h2 id="fit">الخطوة 5: لائم النموذج</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>fit &lt;- glm(male ~ length_mm + depth_mm + mass_100g, family = binomial, data = d)
round(coef(summary(fit)), 3)
round(exp(cbind(OR = coef(fit), confint.default(fit)))[-1, ], 2)</code></pre>
<p class="clab-output-label">المخرجات</p>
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
<p class="clab-output-label">المخرجات</p>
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
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="نسب الأرجحية مع فترات 95%">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>نسب الأرجحية مع فترات الثقة</caption>
      <thead><tr><th scope="col">زيادة خطوة واحدة</th><th scope="col">نسبة الأرجحية</th><th scope="col">فترة 95%</th></tr></thead>
      <tbody>
        <tr><th scope="row">طول المنقار، 1 مم</th><td>2.32</td><td>1.45 إلى 3.69</td></tr>
        <tr><th scope="row">عمق المنقار، 1 مم</th><td>3.69</td><td>1.61 إلى 8.47</td></tr>
        <tr><th scope="row">كتلة الجسم، 100 غرام</th><td>2.18</td><td>1.48 إلى 3.21</td></tr>
      </tbody>
    </table>
  </div>
  <ul>
    <li><strong>التفسير.</strong> قارن بين طائرين لهما عمق المنقار نفسه والكتلة نفسها. إذا كان منقار أحدهما أطول بمقدار 1 مم، فإن أرجحية كونه ذكرًا تعادل 2.32 مرة أرجحية الآخر. انظر <a href="/ar/modeling/extensions/interpreting-logistic-coefficients/">تفسير معاملات الانحدار اللوجستي</a>.</li>
    <li><strong>لا ترتّب المتنبئات بحسب هذه الأعداد.</strong> فعمق المنقار يتفاوت داخل الجنس الواحد بنحو 1 مم فقط، أما طوله فبنحو 2 مم. فالمليمتر الواحد خطوة كبيرة في الأول وصغيرة في الثاني.</li>
    <li><strong>طائر واحد.</strong> لمنقار طوله 39 مم وعمقه 18.5 مم ولكتلة 3,700 غرام يعطي النموذج احتمالًا قدره 0.66 أن يكون الطائر ذكرًا.</li>
  </ul>
<p>تعامل هذه الفترات جميع الطيور كأنها مستقلة. وهذا ليس دقيقًا تمامًا في حالة الشريكين، فاقرأها على أنها تقريبية.</p>

<h2 id="check">الخطوة 6: افحص النموذج</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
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
<p class="clab-output-label">المخرجات</p>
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
<p class="clab-output-label">المخرجات</p>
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
    <li><strong>الانحناء.</strong> يفترض النموذج أن لوغاريتم الأرجحية يتغير على خط مستقيم. وإضافة مربعات القياسات الثلاثة لا تحسّن الملاءمة إلا بقدر ما تفعله المصادفة (<span dir="ltr" style="white-space:nowrap">χ² = 2.74</span> بعدد 3 درجات حرية، و<span dir="ltr" style="white-space:nowrap">p = 0.43</span>).</li>
    <li><strong>الاحتمالات.</strong> بين الطيور التي لا يزيد احتمالها على 0.2 وعددها 62 يتوقع النموذج 2.1 ذكرًا، والموجود 1. وفي الوسط يتوقع 11.2 من 23 والموجود 13، وفي الأعلى 59.7 من 61 والموجود 59. وهذا توافق جيد، لكن هذه هي الطيور التي لوئم النموذج عليها.</li>
    <li><strong>طائر غريب.</strong> لأنثى من العش <span dir="ltr" style="white-space:nowrap">N61</span> في عام 2009 منقار عمقه 20.7 مم، ووزنها 3,900 غرام. ويعطيها النموذج احتمالًا قدره 0.996 أن تكون ذكرًا. ولا تستطيع البيانات أن تخبرنا هل هي أنثى غير معتادة أم أن قيمةً سُجّلت خطأً. ولذلك نُبقيها ونفحص في الخطوة 8 ما الذي تغيّره.</li>
  </ul>

<h2 id="new">الخطوة 7: ما مدى نجاحه مع أعشاش جديدة؟</h2>
<p>نترك عشًّا واحدًا في كل مرة، ونلائم النموذج على جميع الأعشاش الأخرى، ثم نتنبأ بطيور هذا العش. وهذا هو <a href="/ar/machine-learning/cross-validation/repeated-and-grouped-cross-validation/">التحقق المتقاطع حسب المجموعات</a>. فلا يُتنبأ بأي طائر بنموذج سبق أن رآه أو رأى شريكه.</p>
<div class="clab-tabs" data-label="لغة البرمجة">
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
<p class="clab-output-label">المخرجات</p>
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
<p class="clab-output-label">المخرجات</p>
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
  <div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="الأداء على الطيور نفسها وعلى أعشاش جديدة">
    <table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
      <caption>الأداء على الطيور نفسها وعلى أعشاش جديدة</caption>
      <thead><tr><th scope="col">الطيور</th><th scope="col">الدقة</th><th scope="col">AUC</th><th scope="col">مقياس براير</th></tr></thead>
      <tbody>
        <tr><th scope="row">التخمين</th><td>0.500</td><td>0.500</td><td>0.250</td></tr>
        <tr><th scope="row">الطيور نفسها</th><td>0.918</td><td>0.980</td><td>0.052</td></tr>
        <tr><th scope="row">أعشاش جديدة</th><td>0.911</td><td>0.973</td><td>0.060</td></tr>
      </tbody>
    </table>
  </div>
  <ul>
    <li><strong>الدقة.</strong> صُنّف 133 طائرًا من 146 تصنيفًا صحيحًا، أي 91.1%. وفترة ويلسون من 85.4% إلى 94.7% دليل تقريبي على عدم اليقين.</li>
    <li><strong>العدد المنصف وغير المنصف متقاربان هنا</strong>، لأن النموذج بسيط ولم يُختر شيء. ومع متنبئات كثيرة كانت الفجوة ستكبر.</li>
    <li><strong>الاحتمالات أنفع من التسميات.</strong> ففي 113 طائرًا يقل الاحتمال عن 0.1 أو يزيد على 0.9، والخطأ في 2 منها فقط. أما الطيور الباقية وعددها 33 ففيها 11 خطأ من 13. وهي التي يستحق فحص الدم من أجلها العناء.</li>
    <li><strong>الأزواج أسهل.</strong> إذا قيس الشريكان معًا فاعتبر صاحب الاحتمال الأعلى ذكرًا. وقد صحّ ذلك في الأزواج كلها وعددها 72. وهو يستخدم معرفة إضافية: في كل زوج ذكر واحد وأنثى واحدة.</li>
  </ul>
<p>المقاييس مشروحة في درس <a href="/ar/machine-learning/evaluation-metrics/roc-auc-and-thresholds/">منحنى ROC والمساحة AUC واختيار العتبة</a>.</p>

<h2 id="choices">الخطوة 8: هل تعتمد الإجابة على اختياراتنا؟</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>odd &lt;- which.max(abs(residuals(fit, "pearson")))
round(exp(coef(update(fit, data = d[-odd, ])))[-1], 2)
early &lt;- update(fit, data = d[d$year &lt; 2009, ])
late &lt;- d[d$year == 2009, ]
result(predict(early, late, type = "response"), late$male)
round(coef(summary(update(fit, . ~ . + flipper_mm)))["flipper_mm", ], 3)</code></pre>
<p class="clab-output-label">المخرجات</p>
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
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>length_mm    3.20
depth_mm     7.65
mass_100g    2.77
dtype: float64
[0.865, 0.972, 0.092]
-0.036 0.061 0.558</code></pre>
  </div>
</div>
  <ul>
    <li><strong>دون الأنثى الغريبة</strong> ترتفع نسبة الأرجحية لعمق المنقار من 3.69 إلى 7.65، ولطول المنقار من 2.32 إلى 3.20، وللكتلة من 2.18 إلى 2.77. فطائر واحد من 146 يؤثر في المعاملات تأثيرًا كبيرًا. أما اتجاه الثلاثة فيبقى كما هو. ونحن نعرض النتيجة معها ونذكر ذلك.</li>
    <li><strong>سنة أخرى.</strong> نموذج لوئم على عامي 2007 و2008 يصنّف 45 من طيور عام 2009 وعددها 52 تصنيفًا صحيحًا (86.5%). وهو يرتّب الطيور بالجودة نفسها تقريبًا (<span dir="ltr" style="white-space:nowrap">AUC 0.972</span>)، لكن احتمالاته أقل دقة: فمقياس براير 0.092.</li>
    <li><strong>طول الجناح</strong> لا يضيف شيئًا ظاهرًا بعد وجود القياسات الثلاثة الأخرى في النموذج (المعامل <span dir="ltr" style="white-space:nowrap">−0.036</span>، والخطأ المعياري 0.061، و<span dir="ltr" style="white-space:nowrap">p = 0.56</span>).</li>
  </ul>

<h2 id="report">الخطوة 9: التقرير</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">الطريقة والنتيجة في فقرة واحدة</p>
  <p>لاءمنا نموذج انحدار لوجستي لجنس 146 بطريق أديلي بالغًا (73 ذكرًا) من 74 عشًّا قرب محطة بالمر في القارة القطبية الجنوبية <span dir="ltr" style="white-space:nowrap">(2007–2009)</span>، بمتنبئات هي طول المنقار وعمقه وكتلة الجسم. واستُبعدت ستة طيور مجهولة الجنس. وكانت نسبة الأرجحية لكون الطائر ذكرًا 2.32 لكل مم إضافي من طول المنقار (فترة ثقة 95% من 1.45 إلى 3.69)، و3.69 لكل مم إضافي من عمقه (من 1.61 إلى 8.47)، و2.18 لكل 100 غرام إضافية من الكتلة (من 1.48 إلى 3.21). وفي تحقق متقاطع يترك عشًّا واحدًا في كل مرة صُنّف 133 طائرًا من 146 (91.1%) تصنيفًا صحيحًا، وبلغت المساحة AUC مقدار 0.973 ومقياس براير 0.060. ونموذج لوئم على عامي 2007 و2008 صنّف 45 من 52 طائرًا من عام 2009 تصنيفًا صحيحًا. وأُبقيت أنثى قياساتها أقرب إلى الذكور على نحو غير معتاد، ومن دونها كانت نسب الأرجحية الثلاث أكبر.</p>
</div>

<h2 id="limits">الخطوة 10: ما الذي لا تبيّنه النتيجة؟</h2>
  <ul>
    <li><strong>أماكن أخرى.</strong> جميع الأعشاش من ثلاث جزر وثلاثة مواسم، ولم توصف بأنها عيّنة عشوائية. وأي نموذج لمستعمرات أخرى يجب اختباره هناك.</li>
    <li><strong>أوقات وأعمار أخرى.</strong> تتغير كتلة الجسم خلال موسم التكاثر، وكانت الطيور بالغة في مرحلة البيضة الواحدة. فالنموذج ليس للفراخ ولا لوقت آخر من السنة.</li>
    <li><strong>نسبة أخرى من الذكور.</strong> نصف هذه الطيور ذكور. وفي مجموعة نسبتها مختلفة يجب إعادة حساب الاحتمالات.</li>
    <li><strong>الأسباب.</strong> المتنبئ المفيد ليس سببًا. فالوجبة الثقيلة لا تحوّل الأنثى إلى ذكر، لكنها ترفع الاحتمال المتنبأ به لها.</li>
  </ul>

<h2 id="practice">اختبر نفسك</h2>
<details class="clab-answer">
  <summary>1. زميل يستخدم 10 طيات عشوائية من الطيور بدلًا من ترك أعشاش كاملة. ما الذي قد يسوء؟</summary>
  <p>غالبًا ما يكون شريك طائر الاختبار في جزء التدريب. والاثنان مترابطان، فلا يعود الاختبار محاكيًا لعشٍّ جديد. وقد يكون الفرق صغيرًا هنا، لكن لا يمكن معرفة ذلك مسبقًا.</p>
</details>
<details class="clab-answer">
  <summary>2. هل يجوز أن نقول إن احتمال كون الطائر ذكرًا يعادل 2.32 مرة إذا كان المنقار أطول بمقدار 1 مم؟</summary>
  <p>لا. الأرجحية هي التي تعادل 2.32 مرة. فالاحتمال 0.50 يعني أرجحية قدرها 1. والأرجحية الجديدة 2.32 تقابل احتمالًا قدره <span dir="ltr" style="white-space:nowrap">2.32/3.32 = 0.70</span>، أي ما يعادل 1.4 مرة.</p>
</details>
<details class="clab-answer">
  <summary>3. فريق آخر يقارن 30 نموذجًا على هذه الطيور ويعرض أفضل دقة في التحقق المتقاطع، وهي 95%. هل نموذجهم أفضل؟</summary>
  <p>لا يمكننا الجزم. فأفضل نتيجة من 30 نتيجة تكون أفضل من الحقيقة في المتوسط. وهم يحتاجون إلى <a href="/ar/machine-learning/cross-validation/nested-cross-validation/">تحقق متقاطع متداخل</a> أو إلى طيور جديدة.</p>
</details>

<h2 id="references">المراجع</h2>
<ul>
  <li><span lang="en" dir="ltr">Gorman KB, Williams TD, Fraser WR (2014). Ecological sexual dimorphism and environmental variability within a community of Antarctic penguins (genus <em>Pygoscelis</em>). <em>PLoS ONE</em> 9(3), e90081. doi:10.1371/journal.pone.0090081</span></li>
  <li><span lang="en" dir="ltr">Horst AM, Hill AP, Gorman KB (2022). Palmer Archipelago penguins data in the palmerpenguins R package: an alternative to Anderson’s irises. <em>The R Journal</em> 14(1), 244–254. doi:10.32614/RJ-2022-020</span></li>
  <li>البيانات: حزمة <span dir="ltr">palmerpenguins</span>، الملف <span dir="ltr">penguins_raw</span>، بترخيص <span dir="ltr">CC0</span>. جمعتها كريستن غورمان مع برنامج البحوث البيئية طويلة الأمد في محطة بالمر. أبقينا صفوف بطريق أديلي وثمانية أعمدة. ويسمي الملف الأصلي المنقار <span dir="ltr">culmen</span>.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/modeling/extensions/">→ توسيعات النمذجة</a>
    <a class="btn" href="/ar/machine-learning/cross-validation/">التحقق المتقاطع ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
