---
layout: default
title: "نص كان ينبغي أن يكون أعدادًا: تنظيف عمود بأمان — مختبر البرمجة، التمرين 2.2"
seo_title: "تمرين 2.2 في R وPython: تحويل النص إلى أعداد"
description: "تمرين للمبتدئين في R وPython: قيمة نصية واحدة تحوّل عمودًا عدديًا كاملًا إلى نص. حوّله إلى أعداد في R وpandas، وعُدّ القيم التي ضاعت في التحويل."
permalink: /ar/code-lab/beginner/data-types/text-to-numbers/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-text-to-numbers
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المبتدئ</span>
      <span class="badge">المجموعة 2 · أنواع البيانات</span>
      <span class="badge">التمرين 2.2</span>
    </div>
    <h1>التمرين 2.2 — نص كان ينبغي أن يكون أعدادًا: تنظيف عمود بأمان</h1>
    <p><a href="/code-lab/beginner/data-types/text-to-numbers/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">يكفي إدخال واحد مثل <span dir="ltr" style="white-space:nowrap">"n/a"</span> ليتحول عمود أعداد كامل إلى نص. وإعادته إلى أعداد سهلة، أما المهم فهو أن تعرف كم قيمة فقدت.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="1 من 3" dir="ltr">★☆☆</span> · الزمن: 20 دقيقة · المتطلبات: التمرينان 1.2 و2.1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · pandas</li>
      <li>تحويل النوع الضمني</li>
      <li>تنظيف البيانات</li>
      <li>القيمة NA</li>
    </ul>
    <noscript><p class="muted-mini">من دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/ar/code-lab/#exercises">التمارين العربية</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="في هذه الصفحة"><details><summary>في هذه الصفحة</summary><ol>
  <li><a href="#goal">الهدف</a></li>
  <li><a href="#predict">توقّع أولًا</a></li>
  <li><a href="#idea">الفكرة</a></li>
  <li><a href="#task">مهمتك</a></li>
  <li><a href="#hints">تلميحات</a></li>
  <li><a href="#solution">الحل</a></li>
  <li><a href="#check">تحقق بنفسك</a></li>
  <li><a href="#why">لماذا يهمّ ذلك؟</a></li>
  <li><a href="#further">للتوسع</a></li>
  <li><a href="#references">المراجع</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">
{% raw %}

<h2 id="goal">1 الهدف</h2>
<p>بعد هذا التمرين ستكون قادرًا على:</p>
<ol>
  <li>شرح كيف تغيّر قيمة نصية واحدة نوع عمود كامل؛</li>
  <li>تحويل عمود نصي إلى أعداد في R وpandas؛</li>
  <li>عدّ القيم التي تعذّر تحويلها وذكرها في التقرير.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">قبل أن تشغّل أي شيء: ماذا يعيد كل سطر؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>x &lt;- c("12", "15", "n/a", "9", "14")
class(x)
mean(x)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import pandas as pd
s = pd.Series(["12", "15", "n/a", "9", "14"])
print(s.mean())</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p><strong>R</strong> تخزّن العمود نصًا وترفض حساب متوسطه:</p>
<pre class="clab-output"><code>[1] "character"
[1] NA
Warning message:
In mean.default(x) : argument is not numeric or logical: returning NA</code></pre>
    <p><strong>pandas</strong> تعطي خطأ (ويختلف نص الرسالة باختلاف إصدار pandas):</p>
<pre class="clab-output"><code>TypeError: Cannot perform reduction 'mean' with string dtype</code></pre>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>يحمل المتجه في R والعمود في pandas نوعًا <em>واحدًا</em>. وحين تُجمع قيم من أنواع مختلفة تُحوَّل إلى النوع الأعم: منطقي ثم عدد صحيح ثم عدد عشري ثم نص. ولذلك تحوّل قيمة واحدة مثل <span dir="ltr" style="white-space:nowrap">"n/a"</span> أو <span dir="ltr" style="white-space:nowrap">"–"</span> أو <span dir="ltr" style="white-space:nowrap">"3,5"</span> العمودَ كله إلى نص.</p>
<p>تتم الإعادة إلى أعداد بالدالة <code dir="ltr">as.numeric()</code> في R وبالدالة <code dir="ltr">pd.to_numeric(..., errors="coerce")</code> في pandas. وتصبح الإدخالات التي ليست أعدادًا قيمًا مفقودة. تحذّر R من ذلك (<span dir="ltr" style="white-space:nowrap">"NAs introduced by coercion"</span>)، ولا تحذّر pandas مع <code dir="ltr">errors="coerce"</code>. وفي الحالتين <strong>عُدّ</strong> القيم المفقودة الجديدة.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">حوّل العمود وفسّر مصير كل قيمة</p>
  <p>حوّل العمود إلى أعداد، ثم اذكر (أ) عدد القيم التي تعذّر تحويلها و(ب) متوسط القيم الباقية مع عدد القيم المستعملة فيه.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>x &lt;- c("12", "15", "n/a", "9", "14")

# Your code: x_num &lt;- ...</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import pandas as pd
s = pd.Series(["12", "15", "n/a", "9", "14"])

# Your code: x_num = ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>قارن عدد القيم المفقودة <em>قبل</em> التحويل <em>وبعده</em>. فالفرق هو ما أحدثه التحويل.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>في pandas: من دون <code dir="ltr">errors="coerce"</code> تتوقف <code dir="ltr">pd.to_numeric()</code> عند أول قيمة لا تستطيع قراءتها. جرّب الطريقتين.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>x &lt;- c("12", "15", "n/a", "9", "14")

x_num &lt;- as.numeric(x)          # warning: NAs introduced by coercion
x_num
sum(is.na(x_num)) - sum(is.na(x))   # (a) values lost
mean(x_num, na.rm = TRUE)            # (b) mean
sum(!is.na(x_num))                   #     n used</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>Warning message:
NAs introduced by coercion 
[1] 12 15 NA  9 14
[1] 1
[1] 12.5
[1] 4</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import pandas as pd
s = pd.Series(["12", "15", "n/a", "9", "14"])

x_num = pd.to_numeric(s, errors="coerce")
print(x_num.tolist())
print(x_num.isna().sum() - s.isna().sum())   # (a) values lost
print(x_num.mean(), x_num.count())           # (b) mean and n used</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[12.0, 15.0, nan, 9.0, 14.0]
1
12.5 4</code></pre>
    </div>
  </div>
  <p>والأفضل أن تمنع المشكلة عند قراءة الملف: <code dir="ltr">read.csv(..., na.strings = c("", "NA", "n/a"))</code> في R أو <code dir="ltr">pd.read_csv(..., na_values=["n/a"])</code> في pandas.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
    <li>تعذّر تحويل قيمة واحدة بالضبط (هي <span dir="ltr" style="white-space:nowrap">"n/a"</span>)؛</li>
    <li>كان متوسط القيم الباقية 12.5، محسوبًا من 4 قيم.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">فقدان صامت للبيانات</p>
  <p>إذا ظهرت في العمود القيمة <span dir="ltr" style="white-space:nowrap">"3,5"</span> (بفاصلة عشرية)، حوّلها <code dir="ltr">errors="coerce"</code> إلى قيمة مفقودة من دون أي رسالة، واستمر التحليل بمشاهدات أقل. لذلك ينبغي أن يتبع كلَّ تحويل سطرٌ واحد يعدّ ما فُقد، وأن يُذكر هذا العدد في تقريرك.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> أضف القيمة <code dir="ltr">"3,5"</code> إلى العمود. كم قيمة تُفقد الآن؟ عالج ذلك باستبدال نقطة بالفاصلة قبل التحويل (<code dir="ltr">sub()</code> في R و<code dir="ltr">.str.replace()</code> في pandas).</li>
  <li><strong>R:</strong> ماذا يعيد <code dir="ltr">c(1, TRUE, "a")</code>، ولماذا؟</li>
  <li><strong>Python:</strong> جرّب <code dir="ltr">pd.to_numeric(s)</code> من دون <code dir="ltr">errors=</code>. أيهما أكثر أمانًا وأنت ما زلت تستكشف البيانات؟</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R Core Team. <em>An Introduction to R</em>, Section 3.2 (changing the mode of an object). https://cran.r-project.org/manuals.html</li>
  <li lang="en" dir="ltr">pandas documentation. <em>pandas.to_numeric</em>. https://pandas.pydata.org/docs/reference/api/pandas.to_numeric.html</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/beginner/data-types/factors-and-categories/">→ السابق: التمرين 2.1، العوامل والفئات</a>
    <a class="btn" href="/ar/code-lab/beginner/data-types/logical-values/">التالي: التمرين 2.3، القيم المنطقية ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
