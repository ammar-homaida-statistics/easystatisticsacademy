---
layout: default
title: "العوامل والفئات: حين تُخزَّن الأعداد تسميات — مختبر البرمجة، التمرين 2.1"
seo_title: "تمرين 2.1 في R وPython: العوامل والفئات"
description: "تمرين للمبتدئين في R وPython: لماذا يعيد تحويل العامل إلى أعداد رموز الفئات لا القيم الأصلية، وكيف تستعيد الأعداد استعادة آمنة في R وpandas."
permalink: /ar/code-lab/beginner/data-types/factors-and-categories/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-factors-and-categories
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المبتدئ</span>
      <span class="badge">المجموعة 2 · أنواع البيانات</span>
      <span class="badge">التمرين 2.1</span>
    </div>
    <h1>التمرين 2.1 — العوامل والفئات: حين تُخزَّن الأعداد تسميات</h1>
    <p><a href="/code-lab/beginner/data-types/factors-and-categories/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">يبدو عمود الأعداد الذي قُرئ على أنه فئات سليمًا على الشاشة. فإذا حوّلته بالطريقة البديهية حصلت على رموز الفئات بدلًا من القيم، ومن دون أي تحذير.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="1 من 3" dir="ltr">★☆☆</span> · الزمن: 20 دقيقة · المتطلبات: المجموعة 1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · pandas</li>
      <li>العوامل</li>
      <li>البيانات الفئوية</li>
      <li>تحويل الأنواع</li>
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
  <li>شرح كيف تخزّن R العامل (factor) وكيف تخزّن pandas المتغير الفئوي (categorical)؛</li>
  <li>توقّع ما يعيده تحويل العامل إلى أعداد؛</li>
  <li>استعادة الأعداد الأصلية بأمان في اللغتين.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">قبل أن تشغّل أي شيء: ماذا يعيد كل سطر؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>f &lt;- factor(c("10", "5", "20"))
levels(f)
as.numeric(f)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import pandas as pd
c = pd.Categorical(["10", "5", "20"])
print(list(c.categories))
print(c.codes)</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p><strong>R</strong> ترتّب المستويات ترتيبًا نصيًا (<span dir="ltr" style="white-space:nowrap">"10" &lt; "20" &lt; "5"</span>)، وتعيد <code dir="ltr">as.numeric()</code> موضع كل قيمة بين المستويات:</p>
<pre class="clab-output"><code>[1] "10" "20" "5" 
[1] 1 3 2</code></pre>
    <p><strong>pandas</strong> تفعل الشيء نفسه، لكنها تبدأ العد من 0:</p>
<pre class="clab-output"><code>['10', '20', '5']
[0 2 1]</code></pre>
    <p>وليست أي من النتيجتين 10 ثم 5 ثم 20.</p>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>يخزّن <strong>العامل</strong> (في R) أو <strong>المتغير الفئوي</strong> (في pandas) شيئين: قائمة بالتسميات المختلفة (تُسمى <em>المستويات</em> أو <em>الفئات</em>)، ورمزًا صحيحًا لكل مشاهدة يشير إلى موضع في تلك القائمة. وهذا يوفر الذاكرة، ويناسب المجموعات مثل «ذكر/أنثى» أو «العلاج أ/العلاج ب».</p>
<p>يظهر الفخ حين تُخزَّن الأعداد تسميات، كما يحدث بعد قراءة ملف احتوى فيه عمود عددي على قيمة نصية. فعندئذ يعيد تحويل العامل إلى أعداد الرموزَ الصحيحة. ولأن التسميات مرتبة ترتيبًا نصيًا، فإن الرموز لا تتبع حتى الترتيب العددي.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">استعد الجرعات الأصلية</p>
  <p>قُرئ عمود الجرعة على أنه عامل (R) أو متغير فئوي (pandas). أعد تحويله إلى الجرعات العددية 10 و5 و20، واحسب متوسطها، ويجب أن يكون 11.6667 (أي <span dir="ltr" style="white-space:nowrap">35 / 3</span>).</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>dose &lt;- factor(c("10", "5", "20"))

# Your code: dose_num &lt;- ...
# mean(dose_num)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import pandas as pd
dose = pd.Series(["10", "5", "20"], dtype="category")

# Your code: dose_num = ...
# print(dose_num.mean())</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>حوّل التسميات لا الرموز. ماذا يعيد <code dir="ltr">as.character(dose)</code> في R؟</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>في pandas: يعطي <code dir="ltr">dose.astype(str)</code> التسميات، وتحوّلها <code dir="ltr">pd.to_numeric()</code> إلى أعداد.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>dose &lt;- factor(c("10", "5", "20"))

as.numeric(dose)                    # wrong: codes
dose_num &lt;- as.numeric(as.character(dose))
dose_num
mean(dose_num)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 1 3 2
[1] 10  5 20
[1] 11.66667</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import pandas as pd
dose = pd.Series(["10", "5", "20"], dtype="category")

print(dose.cat.codes.tolist())      # wrong: codes
dose_num = pd.to_numeric(dose.astype(str))
print(dose_num.tolist())
print(round(dose_num.mean(), 5))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[0, 2, 1]
[10, 5, 20]
11.66667</code></pre>
    </div>
  </div>
  <p>وفي R صيغة مكافئة أسرع قليلًا: <code dir="ltr">as.numeric(levels(dose))[dose]</code>، تحوّل كل مستوى مرة واحدة، ثم تستعمل الرموز أدلةً.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
    <li>كان متجهك العددي <code dir="ltr">10, 5, 20</code> بالترتيب الأصلي؛</li>
    <li>كان متوسطه 11.6667. أما المتوسط 2 (رموز R) أو 1 (رموز pandas) فيعني أنك حوّلت الرموز.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">نموذج لوئم على الأعداد الخطأ</p>
  <p>إذا كان متغير عددي عاملًا من دون أن تنتبه، عاملته <code dir="ltr">lm()</code> على أنه مجموعة من الفئات، وأعطى التحويل اليدوي بالدالة <code dir="ltr">as.numeric()</code> رموزًا اعتباطية. وكلاهما ينتج نتائج تبدو معقولة وهي خاطئة. لذلك افحص نوع كل عمود بعد قراءة أي ملف بيانات (<code dir="ltr">str(df)</code> في R و<code dir="ltr">df.dtypes</code> في pandas) قبل تحليله.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>R:</strong> أنشئ <code dir="ltr">factor(c("low", "high", "medium"))</code> وأعطه الترتيب الطبيعي بالوسيط <code dir="ltr">levels =</code>. ماذا تعيد <code dir="ltr">as.numeric()</code> الآن؟</li>
  <li><strong>Python:</strong> اقرأ عن <code dir="ltr">pd.Categorical(..., ordered=True)</code>، وقارن بين فئتين مرتبتين بعملية المقارنة <code dir="ltr">&lt;</code>.</li>
  <li><strong>كلتاهما:</strong> منذ الإصدار R 4.0 لم تعد <code dir="ltr">read.csv()</code> تحوّل النص إلى عوامل افتراضيًا (<code dir="ltr">stringsAsFactors = FALSE</code>). ابحث عن سبب تغيير هذا الإعداد الافتراضي.</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R Core Team. <em>An Introduction to R</em>, Chapter 4 (ordered and unordered factors). https://cran.r-project.org/manuals.html</li>
  <li lang="en" dir="ltr">R FAQ 7.10: How do I convert factors to numeric? https://cran.r-project.org/doc/FAQ/R-FAQ.html</li>
  <li lang="en" dir="ltr">pandas documentation. <em>Categorical data</em>. https://pandas.pydata.org/docs/user_guide/categorical.html</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/beginner/vectors-and-arrays/comparing-decimals/">→ السابق: التمرين 1.3، مقارنة الأعداد العشرية</a>
    <a class="btn" href="/ar/code-lab/beginner/data-types/text-to-numbers/">التالي: التمرين 2.2، نص كان ينبغي أن يكون أعدادًا ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
