---
layout: default
title: "البرنامج يعمل، لكن هل هو صحيح؟ — مختبر البرمجة, التمرين 10.2"
seo_title: "تمرين 10.2 في R وPython: الأخطاء الصامتة"
description: "تمرين متوسط في R وPython: اكتشف خطأين صامتين في دالة تحسب d لكوهين بطباعة قيمة وسيطة واحدة وبفحص ما يجب أن يصح دائمًا."
permalink: /ar/code-lab/intermediate/debugging/silent-errors/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-silent-errors
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المتوسط</span>
      <span class="badge">المجموعة 10 · تصحيح الأخطاء</span>
      <span class="badge">التمرين 10.2</span>
    </div>
    <h1>التمرين 10.2 — البرنامج يعمل، لكن هل هو صحيح؟</h1>
    <p><a href="/code-lab/intermediate/debugging/silent-errors/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">ترث دالة من دون اختبارات. تعطي الدالة عددًا، ويبدو العدد معقولًا. وفيها خطآن خفيان، ولا يكشف أول اختبار جيد سوى أحدهما.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="3 من 3" dir="ltr">★★★</span> · الزمن: 35 دقيقة · المتطلبات: التمارين 1.2 و8.1 و10.1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy</li>
      <li>تصحيح الأخطاء</li>
      <li>القيم الوسيطة</li>
      <li>ما لا يتغير</li>
    </ul>
    <noscript><p class="muted-mini">من دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/ar/code-lab/intermediate/">تمارين المستوى المتوسط</a>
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
  <li>فحص قيمة وسيطة بحدّ لا يمكن أن تتجاوزه؛</li>
  <li>اختيار بيانات اختبار تستطيع كشف خطأ معيّن؛</li>
  <li>استعمال تغيير يجب ألا يؤثر اختبارًا.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">يساوي d لكوهين الفرق بين المتوسطين مقسومًا على الانحراف المعياري المشترك. تباين كل من المجموعتين 4، والمتوسطان 14 و11. ماذا ينبغي أن تعيد الدالة، وماذا تطبع؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>cohens_d &lt;- function(x, y) {
  n1 &lt;- length(x)
  n2 &lt;- length(y)
  v1 &lt;- var(x, na.rm = TRUE)
  v2 &lt;- var(y, na.rm = TRUE)
  s2 &lt;- (n1 - 1) * v1 + (n2 - 1) * v2 / (n1 + n2 - 2)
  (mean(x, na.rm = TRUE) - mean(y, na.rm = TRUE)) / sqrt(s2)
}

round(cohens_d(c(12, 14, 16, NA), c(9, 11, 13)), 3)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np

def cohens_d(x, y):
    n1 = len(x)
    n2 = len(y)
    v1 = np.nanvar(x, ddof=1)
    v2 = np.nanvar(y, ddof=1)
    s2 = (n1 - 1) * v1 + (n2 - 1) * v2 / (n1 + n2 - 2)
    return (np.nanmean(x) - np.nanmean(y)) / np.sqrt(s2)

print(round(float(cohens_d([12, 14, 16, np.nan], [9, 11, 13])), 3))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>التباين المشترك لمجموعتين تباين كل منهما 4 هو 4، إذن <span dir="ltr" style="white-space:nowrap">d = 3 / 2 = 1.5</span>. لكن البرنامج يطبع 0.813. لا خطأ ولا تحذير، والقيمة 0.813 حجم أثر مألوف تمامًا.</p>
    <p><strong>R:</strong></p>
<pre class="clab-output"><code>[1] 0.813</code></pre>
    <p><strong>Python:</strong></p>
<pre class="clab-output"><code>0.813</code></pre>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>لا تقرأ البرنامج كله آملًا أن ترى الخطأ. <strong>اطبع قيمة وسيطة</strong> تستطيع الحكم عليها. وهي هنا <code dir="ltr">s2</code> وقيمتها 13.6. فالتباين المشترك متوسط مرجّح للتباينين، ولا يمكن أن يخرج عن المدى بينهما. إذن يقع الخطأ في هذا السطر أو قبله.</p>
<p>ثم اسأل ما الذي يستطيع كل اختبار أن يراه. فمع تباينين متساويين يعطي كل ترجيح صحيح القيمة 4، فلا يستطيع هذا الاختبار كشف خطأ في <strong>الأوزان</strong>. ويستطيع ذلك اختبار بتباينين مختلفين.</p>
<p>والأداة الثالثة هي <strong>ما لا يتغير</strong>: تغيير يجب ألا يؤثر. فإذا كان ينبغي تجاهل القيم المفقودة، وجب ألا تتغير النتيجة عند إضافة قيمة مفقودة أخرى.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">اكتشف الخطأين</p>
  <p>صحّح <code dir="ltr">cohens_d()</code>. وأضف فحصًا يوقف البرنامج إذا وقع التباين المشترك خارج التباينين. ثم اكتب ثلاثة اختبارات حيث قيم y هي 9 و11 و13: يجب أن تعطي القيم 12 و14 و16 للمتغير x النتيجة 1.5؛ وأن تعطي القيم 10 و14 و18 النتيجة <span dir="ltr" style="white-space:nowrap">3/√10</span>؛ وأن تعطي القيم 10 و14 و18 مع قيمة مفقودة إضافية النتيجة نفسها.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code># Start with the function above. Print s2 first.
# Your code: pooled &lt;- function(x, y) { ... }</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code># Start with the function above. Print s2 first.
# Your code: def pooled(x, y): ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>تسبق القسمةُ الجمعَ. أي جزء من البسط يُقسم على <span dir="ltr" style="white-space:nowrap">n1 + n2 − 2</span>؟</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>ما قيمة n1 للمجموعة 12 و14 و16 مع قيمة مفقودة؟ وما القيمة الصحيحة؟</p>
</details>
<details class="clab-hint">
  <summary>التلميح 3</summary>
  <p>صحّح الأقواس وحدها وشغّل الاختبارات الثلاثة. ينجح الأول. فأيها يفشل؟</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>pooled &lt;- function(x, y) {
  x &lt;- x[!is.na(x)]
  y &lt;- y[!is.na(y)]
  n1 &lt;- length(x)
  n2 &lt;- length(y)
  s2 &lt;- ((n1 - 1) * var(x) + (n2 - 1) * var(y)) / (n1 + n2 - 2)
  between &lt;- s2 &gt;= min(var(x), var(y)) - 1e-12 &amp;&amp; s2 &lt;= max(var(x), var(y)) + 1e-12
  if (!between) stop("pooled variance outside the two variances")
  s2
}
cohens_d &lt;- function(x, y) (mean(x, na.rm = TRUE) - mean(y, na.rm = TRUE)) / sqrt(pooled(x, y))

y &lt;- c(9, 11, 13)
all.equal(cohens_d(c(12, 14, 16), y), 1.5)
all.equal(cohens_d(c(10, 14, 18), y), 3 / sqrt(10))
all.equal(cohens_d(c(10, 14, 18, NA), y), cohens_d(c(10, 14, 18), y))
round(cohens_d(c(10, 14, 18, NA), y), 3)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] TRUE
[1] TRUE
[1] TRUE
[1] 0.949</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import math
import numpy as np

def pooled(x, y):
    n1, n2 = len(x), len(y)
    v1, v2 = np.var(x, ddof=1), np.var(y, ddof=1)
    s2 = ((n1 - 1) * v1 + (n2 - 1) * v2) / (n1 + n2 - 2)
    assert min(v1, v2) - 1e-12 &lt;= s2 &lt;= max(v1, v2) + 1e-12, "pooled variance outside the two variances"
    return s2

def cohens_d(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    x, y = x[~np.isnan(x)], y[~np.isnan(y)]
    return float((x.mean() - y.mean()) / np.sqrt(pooled(x, y)))

y = [9, 11, 13]
print(math.isclose(cohens_d([12, 14, 16], y), 1.5))
print(math.isclose(cohens_d([10, 14, 18], y), 3 / math.sqrt(10)))
print(math.isclose(cohens_d([10, 14, 18, np.nan], y), cohens_d([10, 14, 18], y)))
print(round(cohens_d([10, 14, 18, np.nan], y), 3))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>True
True
True
0.949</code></pre>
    </div>
  </div>
  <p>الخطأ الأول زوج أقواس ناقص: قُسم حاصل الضرب الثاني وحده. والثاني أن القيمة المفقودة حُسبت في n1. فإذا صُحّحت الأقواس وبقي الخطأ الثاني أعطى الاختبار الأول 1.5 ونجح، لكن القيم 10 و14 و18 مع قيمة مفقودة تعطي 0.896 بدلًا من 0.949.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
  <li>أعطت الاختبارات الثلاثة <span dir="ltr" style="white-space:nowrap">TRUE</span> في R أو <span dir="ltr" style="white-space:nowrap">True</span> في Python؛</li>
  <li>كانت قيمة d للقيم 10 و14 و18 مع قيمة مفقودة 0.949؛</li>
  <li>أوقف فحصك الصيغة الأصلية.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">شيفرة من مساعد أو من زميل</p>
  <p>تعمل الشيفرة المولَّدة أو الموروثة في العادة، ولذلك تكون أخطاؤها صامتة. ولا يلزمك أن تفهم كل سطر قبل أن تختبرها: اسأل عن الحدود التي لا يمكن أن تتجاوزها النتيجة، وعن التغييرات التي يجب ألا تؤثر.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> بدّل بين x وy. ماذا يجب أن يحدث للقيمة d؟ أضف ذلك اختبارًا رابعًا.</li>
  <li><strong>كلتاهما:</strong> اضرب جميع القيم في 10. ماذا يجب أن يحدث للقيمة d الآن؟</li>
  <li><strong>كلتاهما:</strong> يشرح درس <a href="/ar/inference/interpretation-reporting/interpreting-effect-sizes/">تفسير أحجام الأثر</a> القيمة d وتحيزها في العيّنات الصغيرة.</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?browser</code> and <code dir="ltr">?stopifnot</code>.</li>
  <li lang="en" dir="ltr">Python documentation: the debugger <code dir="ltr">pdb</code> and the <code dir="ltr">assert</code> statement.</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/intermediate/debugging/reading-errors/">→ السابق: التمرين 10.1، اقرأ رسالة الخطأ أولًا</a>
    <a class="btn" href="/ar/code-lab/intermediate/debugging/minimal-example/">التالي: التمرين 10.3، من 1000 صف إلى صفين: المثال الأصغر ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
