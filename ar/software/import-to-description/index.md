---
layout: default
title: "الدليل 1: من ملف CSV إلى الوصف في R وPython"
description: "استيراد ملف CSV صغير في R وPython، واكتشاف مشكلاته الخمس، وتنظيفه بنص برمجي ثم وصفه، مع مخرجات اللغتين كما هي."
permalink: /ar/software/import-to-description/
lang: ar
sidebar: false
learning_resource: true
translation_pair: software-import-to-description
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">البرمجيات</span>
      <span class="badge">الدليل 1</span>
      <span class="badge">R وPython</span>
    </div>
    <h1>من ملف CSV إلى الوصف في R وPython</h1>
      <p><a href="/software/import-to-description/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">استورد ملفًا وافحصه ونظّفه بنص برمجي ثم صِفه. تتبع اللغتان الخطوات الست نفسها وتعطيان الأعداد نفسها.</p>
    <p class="muted-mini">البيانات مبتكرة لهذا الدليل: 20 طالبًا، مع نمط الدراسة وساعات الدراسة الأسبوعية ودرجة الامتحان.</p>
    <noscript><p class="muted-mini">من دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/software/" hreflang="en" lang="en" dir="ltr">Software overview (English)</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="في هذه الصفحة"><details><summary>في هذه الصفحة</summary><ol>
  <li><a href="#start">قبل أن تبدأ</a></li>
  <li><a href="#import">الخطوة 1: الاستيراد</a></li>
  <li><a href="#check">الخطوة 2: الفحص</a></li>
  <li><a href="#clean">الخطوة 3: التنظيف</a></li>
  <li><a href="#describe">الخطوة 4: وصف متغير واحد</a></li>
  <li><a href="#groups">الخطوة 5: وصف المجموعات</a></li>
  <li><a href="#save">الخطوة 6: الحفظ</a></li>
  <li><a href="#differences">أين تختلف R عن Python</a></li>
  <li><a href="#practice">اختبر نفسك</a></li>
  <li><a href="#references">المراجع</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="start">قبل أن تبدأ</h2>
<p>تحتاج إلى <span dir="ltr" style="white-space:nowrap">R 4.0</span> أو أحدث، أو إلى <span dir="ltr" style="white-space:nowrap">Python 3</span> مع pandas. لا تُستخدم أي حزمة أخرى. المخرجات أدناه من <span dir="ltr" style="white-space:nowrap">R 4.3.3</span> و<span dir="ltr" style="white-space:nowrap">pandas 3.0.5</span>.</p>
<ul>
  <li><a href="/software/import-to-description/study-habits.csv" download>البيانات: study-habits.csv</a></li>
  <li><a href="/software/import-to-description/import-to-description.R" download>نص R: import-to-description.R</a></li>
  <li><a href="/software/import-to-description/import-to-description.py" download>نص Python: import-to-description.py</a></li>
</ul>
<p>افتح الملف أولًا في محرر نصوص. هذا سطر العناوين وأول ستة صفوف:</p>
<pre class="clab-output" tabindex="0"><code>id,mode,hours,score
1,Online,6,71
2,Campus,9,78
3,Online,4,62
4,Campus,7,74
5,online,5,66
6,Campus,-99,81</code></pre>
<p>وقت الدراسة في الصف الأخير هو <span dir="ltr" style="white-space:nowrap">−99</span>. فقد استخدم من أدخل البيانات القيمة <span dir="ltr" style="white-space:nowrap">−99</span> بمعنى «غير مسجَّل»، ولا يمكن للغتين معرفة ذلك.</p>

<h2 id="import">الخطوة 1: الاستيراد</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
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
<p>للعمل على ملف في حاسوبك ضع اسم الملف مكان العنوان. لا تعدّل الملف الأصلي، فمكان كل التغييرات هو النص البرمجي.</p>

<h2 id="check">الخطوة 2: الفحص</h2>
<p>اطرح خمسة أسئلة قبل أي حساب: كم عدد الصفوف والأعمدة؟ ما نوع كل عمود؟ كم قيمة مفقودة؟ هل أصغر القيم وأكبرها ممكنة؟ ما الفئات الموجودة؟</p>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>dim(raw)
str(raw)
colSums(is.na(raw))
summary(raw$hours)
table(raw$mode)
sum(duplicated(raw$id))</code></pre>
<p class="clab-output-label">المخرجات</p>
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
<p class="clab-output-label">المخرجات</p>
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
<p>تكشف المخرجات خمس مشكلات:</p>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="خمس مشكلات في الملف الخام وكيف يعالجها النص البرمجي">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">المشكلة</th><th scope="col">أين تظهر</th><th scope="col">المعالجة</th></tr></thead>
<tbody>
<tr><th scope="row">الرمز <span dir="ltr" style="white-space:nowrap">−99</span></th><td>أصغر قيمة في hours</td><td>يُجعل قيمة مفقودة</td></tr>
<tr><th scope="row">خلايا فارغة</th><td>واحدة في hours وواحدة في score</td><td>تبقى مفقودة</td></tr>
<tr><th scope="row">كتابتان مختلفتان</th><td>Online وonline</td><td>حروف صغيرة</td></tr>
<tr><th scope="row">مسافة خفية</th><td>يظهر Online مرتين</td><td>حذف المسافات الطرفية</td></tr>
<tr><th scope="row">صف مكرر</th><td>21 صفًا وقيمة id واحدة مكررة</td><td>الإبقاء على نسخة واحدة</td></tr>
</tbody>
</table>
</div>
<p>متوسط الساعات في البيانات الخام 1.55. وبعد جعل <span dir="ltr" style="white-space:nowrap">−99</span> قيمة مفقودة يصبح 6.84، وبعد حذف الصف المكرر يصبح 6.56. ولا تعطي أي من اللغتين تحذيرًا.</p>

<h2 id="clean">الخطوة 3: التنظيف</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>d &lt;- raw
d$hours[d$hours == -99] &lt;- NA
d$mode &lt;- tolower(trimws(d$mode))
d &lt;- d[!duplicated(d), ]
stopifnot(!anyDuplicated(d$id), all(d$mode %in% c("campus", "online")))
dim(d)
colSums(is.na(d))</code></pre>
<p class="clab-output-label">المخرجات</p>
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
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>(20, 4)
id       0
mode     0
hours    2
score    1
dtype: int64</code></pre>
  </div>
</div>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">قاعدتان للتنظيف</p>
  <ul>
    <li>لا تحذف صفًا مكررًا إلا بعد التحقق من أنه الوحدة نفسها وقد أُدخلت مرتين. القيم الأربع هنا متساوية كلها، ويجب أن تظهر كل قيمة id مرة واحدة.</li>
    <li>اجعل النص البرمجي يتوقف عند ظهور شيء غير متوقع. تؤدي <code dir="ltr">stopifnot()</code> و<code dir="ltr">assert</code> هذه المهمة: فكتابة جديدة مثل <span dir="ltr" style="white-space:nowrap">on-line</span> ستسبب خطأ ظاهرًا لا مجموعة ثالثة صامتة.</li>
  </ul>
</div>
<p>لم نملأ القيم المفقودة. تبقى مفقودة، ويُذكر عدد القيم المستخدمة مع كل نتيجة.</p>

<h2 id="describe">الخطوة 4: وصف متغير واحد</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>x &lt;- d$score[!is.na(d$score)]
c(n = length(x), mean = mean(x), sd = sd(x))
quantile(x, c(0, .25, .5, .75, 1))</code></pre>
<p class="clab-output-label">المخرجات</p>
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
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>19 72.36842105263158 9.411638931048143
0.00    55.0
0.25    65.5
0.50    72.0
0.75    79.5
1.00    90.0
Name: score, dtype: float64</code></pre>
  </div>
</div>
<p>جملة لتقرير: <em>توفرت درجات الامتحان لـ 19 من 20 طالبًا (المتوسط 72.4، والانحراف المعياري 9.4، والوسيط 72، والمدى من 55 إلى 90).</em></p>

<h2 id="groups">الخطوة 5: وصف المجموعات</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>describe &lt;- function(v) {
  v &lt;- v[!is.na(v)]
  c(n = length(v), mean = mean(v), sd = sd(v), median = median(v))
}
round(t(sapply(split(d$score, d$mode), describe)), 2)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>        n mean   sd median
campus  9 77.0 7.87     78
online 10 68.2 9.02     68</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>print(d.groupby("mode")["score"].agg(["count", "mean", "std", "median"]).round(2))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>        count  mean   std  median
mode                             
campus      9  77.0  7.87    78.0
online     10  68.2  9.02    68.0</code></pre>
  </div>
</div>
<p>متوسط مجموعة campus أعلى بمقدار 8.8 نقطة. هذا وصف لهؤلاء الطلاب، ولا يثبت أن نمط الدراسة هو سبب الفرق، لأن الطلاب لم يُوزَّعوا على النمطين عشوائيًا. انظر <a href="/ar/descriptive/reporting/association-not-causation/">الارتباط ليس سببية</a>.</p>

<h2 id="save">الخطوة 6: الحفظ</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>write.csv(d, "study-habits-clean.csv", row.names = FALSE)</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>d.to_csv("study-habits-clean.csv", index=False)</code></pre>
  </div>
</div>
<p>احفظ البيانات المنظَّفة باسم جديد وأبقِ النص البرمجي إلى جانبها. فالملف الأصلي والنص البرمجي معًا يكفيان لتكرار كل خطوة.</p>

<h2 id="differences">أين تختلف R عن Python</h2>
<div style="max-width:100%;overflow-x:auto" tabindex="0" role="region" aria-label="الفروق بين R الأساسية وpandas في هذا الدليل">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<thead><tr><th scope="col">الموضوع</th><th scope="col">R</th><th scope="col">pandas</th></tr></thead>
<tbody>
<tr><th scope="row">المتوسط مع قيم مفقودة</th><td>تعطي <code dir="ltr">mean(x)</code> القيمة <code dir="ltr">NA</code></td><td>تتجاوزها <code dir="ltr">x.mean()</code></td></tr>
<tr><th scope="row">الانحراف المعياري</th><td>تقسم <code dir="ltr">sd()</code> على <span dir="ltr" style="white-space:nowrap">n − 1</span></td><td>تقسم <code dir="ltr">std()</code> على <span dir="ltr" style="white-space:nowrap">n − 1</span></td></tr>
<tr><th scope="row">NumPy</th><td>—</td><td>تقسم <code dir="ltr">np.std()</code> على <span dir="ltr" style="white-space:nowrap">n</span> افتراضيًا</td></tr>
<tr><th scope="row">خلية نصية فارغة</th><td><code dir="ltr">""</code> في العمود النصي</td><td>مفقودة</td></tr>
<tr><th scope="row">المئين الافتراضي</th><td>النوع 7، خطي</td><td>خطي، القيم نفسها</td></tr>
<tr><th scope="row">نوع النص</th><td><code dir="ltr">chr</code></td><td><code dir="ltr">str</code>، و<code dir="ltr">object</code> قبل <span dir="ltr" style="white-space:nowrap">pandas 3</span></td></tr>
</tbody>
</table>
</div>

<h2 id="practice">اختبر نفسك</h2>
<details class="clab-answer">
  <summary>1. تجاوزت السطر الذي يستبدل <span dir="ltr" style="white-space:nowrap">−99</span>. أي نتائج الخطوتين 4 و5 تتغير؟</summary>
  <p>لا شيء منها، فالخطوتان تستخدمان الدرجات فقط. أما وصف الساعات فسيكون خاطئًا: إذ يصبح المتوسط للطلاب المختلفين وعددهم 20 مساويًا 1.00 لا 6.56.</p>
</details>
<details class="clab-answer">
  <summary>2. أبقيت الصف المكرر. كم يصبح متوسط الدرجات؟</summary>
  <p>73.25 من 20 درجة، لا 72.37 من 19. فالطالب صاحب أعلى درجة يُحسب مرتين.</p>
</details>
<details class="clab-answer">
  <summary>3. لماذا يستخدم النص البرمجي <code dir="ltr">trimws()</code> أو <code dir="ltr">str.strip()</code>؟</summary>
  <p>يحتوي أحد الصفوف على Online وبعدها مسافة. تبدو الكلمة نفسها على الشاشة، لكنها فئة مختلفة بالنسبة إلى الحاسوب.</p>
</details>

<h2 id="references">المراجع</h2>
<ul>
  <li>وثائق R: ‏<code dir="ltr">?read.csv</code> و<code dir="ltr">?quantile</code> و<code dir="ltr">?duplicated</code>.</li>
  <li>وثائق pandas: ‏<code dir="ltr">pandas.read_csv</code> و<code dir="ltr">DataFrame.drop_duplicates</code> و<code dir="ltr">Series.std</code>.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/software/" hreflang="en" lang="en" dir="ltr">→ Software overview (English)</a>
    <a class="btn btn-outline" href="/code-lab/beginner/" hreflang="en" lang="en" dir="ltr">Practice: Code Lab, Beginner (English)</a>
    <a class="btn" href="/ar/software/compare-two-groups/">التالي: الدليل 2، مقارنة مجموعتين ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
