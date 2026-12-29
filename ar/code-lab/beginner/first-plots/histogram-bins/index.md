---
layout: default
title: "فترات المدرّج التكراري: بيانات واحدة وأشكال مختلفة — مختبر البرمجة، التمرين 5.1"
seo_title: "تمرين 5.1 في R وPython: فترات المدرّج التكراري"
description: "تمرين للمبتدئين في R وPython: تختار hist() وmatplotlib فترات مختلفة افتراضيًا، وتُغلق R الفترات من اليمين وNumPy من اليسار. احصل على تكرارات متطابقة."
permalink: /ar/code-lab/beginner/first-plots/histogram-bins/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-histogram-bins
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المبتدئ</span>
      <span class="badge">المجموعة 5 · الرسوم الأولى</span>
      <span class="badge">التمرين 5.1</span>
    </div>
    <h1>التمرين 5.1 — فترات المدرّج التكراري: بيانات واحدة وأشكال مختلفة</h1>
    <p><a href="/code-lab/beginner/first-plots/histogram-bins/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">يبدو المدرّج التكراري صورة للبيانات، لكن شكله يتوقف على اختيارات يتخذها البرنامج نيابة عنك: كم فترة، وأين تبدأ، وأي فترة تأخذ القيمة الواقعة على الحد تمامًا.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="1 من 3" dir="ltr">★☆☆</span> · الزمن: 20 دقيقة · المتطلبات: المجموعة 4</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy · pandas · matplotlib</li>
      <li>المدرّجات التكرارية</li>
      <li>الفترات</li>
      <li>matplotlib</li>
    </ul>
    <noscript><p class="muted-mini">من دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/ar/code-lab/beginner/">تمارين المستوى المبتدئ</a>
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
  <li>قراءة التكرارات التي يقوم عليها المدرّج بدلًا من النظر إلى شكله وحده؛</li>
  <li>شرح الفترات الافتراضية وقواعد الحدود في R وNumPy؛</li>
  <li>جعل R وPython تنتجان المدرّج نفسه تمامًا.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">قبل أن تشغّل أي شيء: ماذا يعيد كل سطر؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>x &lt;- c(1, 2, 2, 3, 3, 3, 4, 4, 5, 9)
h &lt;- hist(x, plot = FALSE)
h$breaks
h$counts</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
x = np.array([1, 2, 2, 3, 3, 3, 4, 4, 5, 9])
counts, edges = np.histogram(x)     # what plt.hist(x) uses
print(counts)
print(edges)</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>تختار <strong>R</strong> نحو 5 فترات (قاعدة ستيرجس) بحدود «مستديرة»:</p>
<pre class="clab-output"><code>[1]  0  2  4  6  8 10
[1] 3 5 1 0 1</code></pre>
    <p>وتستعمل <strong>NumPy</strong> و<code dir="ltr">plt.hist()</code> عشر فترات متساوية من أصغر قيمة إلى أكبر قيمة:</p>
<pre class="clab-output"><code>[1 2 3 2 0 1 0 0 0 1]
[1.  1.8 2.6 3.4 4.2 5.  5.8 6.6 7.4 8.2 9. ]</code></pre>
    <p>صورتان مختلفتان للأعداد العشرة نفسها.</p>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>تحدد المدرّجَ ثلاثة اختيارات. <strong>عدد الفترات:</strong> تستعمل <code dir="ltr">hist()</code> في R قاعدة ستيرجس (<span dir="ltr" style="white-space:nowrap">⌈log₂ n + 1⌉ = 5</span> هنا) وتجعل الحدود مستديرة بالدالة <code dir="ltr">pretty()</code>، وتستعمل NumPy وmatplotlib عشر فترات افتراضيًا. <strong>الحدود:</strong> تختار R أعدادًا مستديرة، وتقسم NumPy المدى من أصغر قيمة إلى أكبرها بالتساوي. <strong>قاعدة الحد:</strong> فترات R مغلقة من <em>اليمين</em>، مثل <span dir="ltr" style="white-space:nowrap">(0, 2]</span>، فتدخل القيمة 2 في الفترة الأولى، وفترات NumPy مغلقة من <em>اليسار</em>، مثل <span dir="ltr" style="white-space:nowrap">[2, 4)</span>، فتدخل القيمة 2 في الثانية.</p>
<p>وحين تكون المشاهدات قليلة، أو تكون البيانات مقرَّبة (كالأعمار والدرجات وبنود ليكرت)، تقع قيم كثيرة على الحدود تمامًا، وقد تغيّر قاعدة الحد الشكل الذي تراه.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">مدرّج واحد في اللغتين</p>
  <p>استعمل الحدود <span dir="ltr" style="white-space:nowrap">0, 2, 4, 6, 8, 10</span> في اللغتين. قارن أولًا التكرارات بقاعدة الحد الافتراضية في كل لغة، ثم اجعل R تعطي تكرارات NumPy نفسها تمامًا.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>x &lt;- c(1, 2, 2, 3, 3, 3, 4, 4, 5, 9)

# Your code: hist(x, breaks = ..., plot = FALSE)$counts</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import numpy as np
x = np.array([1, 2, 2, 3, 3, 3, 4, 4, 5, 9])

# Your code: np.histogram(x, bins=...)</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>تقبل الدالتان الحدود مباشرة: <code dir="ltr">breaks = seq(0, 10, by = 2)</code> في R، و<code dir="ltr">bins=[0, 2, 4, 6, 8, 10]</code> في NumPy.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>للدالة <code dir="ltr">hist()</code> في R وسيط اسمه <code dir="ltr">right</code>. أي قيمة له تجعل الفترات مغلقة من اليسار كما في NumPy؟</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>x &lt;- c(1, 2, 2, 3, 3, 3, 4, 4, 5, 9)
b &lt;- seq(0, 10, by = 2)

hist(x, breaks = b, plot = FALSE)$counts                 # (0,2], (2,4], ...
hist(x, breaks = b, right = FALSE, plot = FALSE)$counts  # [0,2), [2,4), ...
hist(x, breaks = b, right = FALSE)                       # draw it</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 3 5 1 0 1
[1] 1 5 3 0 1</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
x = np.array([1, 2, 2, 3, 3, 3, 4, 4, 5, 9])

print(np.histogram(x, bins=[0, 2, 4, 6, 8, 10])[0])   # [0,2), [2,4), ..., [8,10]
# import matplotlib.pyplot as plt
# plt.hist(x, bins=[0, 2, 4, 6, 8, 10]); plt.show()</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1 5 3 0 1]</code></pre>
    </div>
  </div>
  <p>تظل القاعدتان الافتراضيتان مختلفتين حتى مع الحدود نفسها: تضع R القيمتين المساويتين 2 والقيمتين المساويتين 4 في الفترة الدنيا، وتضعها NumPy في الفترة العليا. ويجعل <code dir="ltr">right = FALSE</code> نتيجة R مطابقة لنتيجة NumPy.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
    <li>أعطت اللغتان التكرارات <code dir="ltr">1 5 3 0 1</code> بالحدود <span dir="ltr" style="white-space:nowrap">0, 2, …, 10</span>؛</li>
    <li>استطعت أن تشرح لماذا يعطي الإعداد الافتراضي في R بدلًا من ذلك <code dir="ltr">3 5 1 0 1</code>.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">الفترات جزء من النتيجة</p>
  <p>قد يجعل تغيير الفترات التوزيع يبدو ملتويًا أو ثنائي المنوال أو مستويًا. وحين يدعم المدرّج ادعاءً («الدرجات ملتوية نحو اليمين») فحدد الحدود بنفسك، واذكرها في التعليق، وتحقق من أن الاستنتاج لا يتوقف عليها.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>R:</strong> جرّب <code dir="ltr">breaks = "Scott"</code> و<code dir="ltr">breaks = "FD"</code>. كم فترة يعطي كل منهما لهذه البيانات؟</li>
  <li><strong>Python:</strong> جرّب <code dir="ltr">np.histogram(x, bins="sturges")</code>. هل يعيد إنتاج الحدود الافتراضية في R؟ ولماذا لا يطابقها تمامًا؟</li>
  <li><strong>كلتاهما:</strong> ارسم المدرّج بفترتين ثم بخمس ثم بعشر. أيها ستنشر؟</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?hist</code> (arguments <code dir="ltr">breaks</code>, <code dir="ltr">right</code>) and <code dir="ltr">?nclass.Sturges</code>.</li>
  <li lang="en" dir="ltr">NumPy documentation. <em>numpy.histogram</em>. https://numpy.org/doc/stable/reference/generated/numpy.histogram.html</li>
  <li lang="en" dir="ltr">Sturges, H. A. (1926). The choice of a class interval. <em>Journal of the American Statistical Association</em>, 21(153), 65–66.</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/beginner/describing-data/rounding-for-reports/">→ السابق: التمرين 4.3، تقريب الأعداد في التقارير</a>
    <a class="btn" href="/ar/code-lab/beginner/first-plots/boxplot-outliers/">التالي: التمرين 5.2، القيم الشاذة في المخطط الصندوقي ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
