---
layout: default
title: "الانحراف المعياري: القسمة على n أم n − 1؟ — مختبر البرمجة، التمرين 4.1"
seo_title: "تمرين 4.1 في R وPython: الانحراف المعياري"
description: "تمرين للمبتدئين في R وPython: تقسم sd() في R وكذلك pandas على n − 1، وتقسم np.std() في NumPy على n. احصل على النتيجة نفسها في كل أداة، واعرف أيهما تذكر."
permalink: /ar/code-lab/beginner/describing-data/standard-deviation-divisor/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-standard-deviation-divisor
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المبتدئ</span>
      <span class="badge">المجموعة 4 · وصف البيانات</span>
      <span class="badge">التمرين 4.1</span>
    </div>
    <h1>التمرين 4.1 — الانحراف المعياري: القسمة على <span dir="ltr" style="white-space:nowrap">n</span> أم <span dir="ltr" style="white-space:nowrap">n − 1</span>؟</h1>
    <p><a href="/code-lab/beginner/describing-data/standard-deviation-divisor/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">ثلاث أدوات، والأعداد الثمانية نفسها، وانحرافان معياريان مختلفان. وليس أيٌّ منهما خطأً برمجيًا: فكلٌّ منهما يجيب عن سؤال مختلف، وعليك أن تعرف أيهما اختار برنامجك.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="1 من 3" dir="ltr">★☆☆</span> · الزمن: 20 دقيقة · المتطلبات: المجموعة 1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · pandas</li>
      <li>الانحراف المعياري</li>
      <li>ddof</li>
      <li>الإحصاء الوصفي</li>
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
  <li>توقّع الانحراف المعياري الذي تعيده R وNumPy وpandas؛</li>
  <li>شرح الفرق بين القسمة على <span dir="ltr" style="white-space:nowrap"><em>n</em></span> والقسمة على <span dir="ltr" style="white-space:nowrap"><em>n</em> − 1</span>؛</li>
  <li>جعل الأدوات الثلاث تعطي القيمة نفسها مع تسمية صحيحة.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">قبل أن تشغّل أي شيء: ماذا يعيد كل سطر؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>x &lt;- c(2, 4, 4, 4, 5, 5, 7, 9)
sd(x)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
import pandas as pd
x = np.array([2, 4, 4, 4, 5, 5, 7, 9])
print(np.std(x))
print(pd.Series(x).std())</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>تقسم <strong>R</strong> على <span dir="ltr" style="white-space:nowrap"><em>n</em> − 1</span>:</p>
<pre class="clab-output"><code>[1] 2.13809</code></pre>
    <p>تقسم <strong>NumPy</strong> على <span dir="ltr" style="white-space:nowrap"><em>n</em></span>، وتقسم <strong>pandas</strong> على <span dir="ltr" style="white-space:nowrap"><em>n</em> − 1</span> مثل R:</p>
<pre class="clab-output"><code>2.0
2.138089935299395</code></pre>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>متوسط هذه البيانات 5، ومجموع مربعات الانحرافات 32. وبالقسمة على <span dir="ltr" style="white-space:nowrap"><em>n</em> = 8</span> يكون التباين 4 والانحراف المعياري 2: وهو الانحراف المعياري لهذه الأعداد الثمانية <em>بوصفها مجتمعًا كاملًا</em>. وبالقسمة على <span dir="ltr" style="white-space:nowrap"><em>n</em> − 1 = 7</span> نحصل على <span dir="ltr" style="white-space:nowrap">32/7 ≈ 4.571</span> وانحراف معياري يساوي 2.138 تقريبًا: وهو التقدير المعتاد حين تكون الأعداد الثمانية <em>عيّنة</em> (فالقسمة على <span dir="ltr" style="white-space:nowrap"><em>n</em> − 1</span> تجعل مقدِّر التباين غير متحيز).</p>
<p>تستعمل <code dir="ltr">sd()</code> في R و<code dir="ltr">.std()</code> في pandas وبرنامج SPSS و<code dir="ltr">STDEV.S</code> في Excel المقام <span dir="ltr" style="white-space:nowrap"><em>n</em> − 1</span>. أما <code dir="ltr">np.std()</code> في NumPy فتستعمل <span dir="ltr" style="white-space:nowrap"><em>n</em></span> ما لم تضع <code dir="ltr">ddof=1</code> (اختصار <span dir="ltr" style="white-space:nowrap">delta degrees of freedom</span>). ويتقلص الفرق كلما كبر <span dir="ltr" style="white-space:nowrap"><em>n</em></span>، لكنه ملحوظ في العيّنات الصغيرة.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">انحراف معياري واحد في ثلاث أدوات</p>
  <p>اجعل R وNumPy وpandas تعطي كلها الانحراف المعياري للعيّنة (المقام <span dir="ltr" style="white-space:nowrap"><em>n</em> − 1</span>) مقرّبًا إلى 5 منازل عشرية. ثم احسب نسخة المجتمع (المقام <span dir="ltr" style="white-space:nowrap"><em>n</em></span>) في R، إذ لا توجد فيها دالة جاهزة لذلك.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>x &lt;- c(2, 4, 4, 4, 5, 5, 7, 9)

# Your code: ...</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import numpy as np
import pandas as pd
x = np.array([2, 4, 4, 4, 5, 5, 7, 9])

# Your code: ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>NumPy: انظر إلى الوسيط <code dir="ltr">ddof</code> في <code dir="ltr">np.std()</code>.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>R: الانحراف المعياري للمجتمع هو الجذر التربيعي لمتوسط مربعات الانحرافات، <code dir="ltr">sqrt(mean((x - mean(x))^2))</code>.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>x &lt;- c(2, 4, 4, 4, 5, 5, 7, 9)

round(sd(x), 5)                        # sample SD (n - 1)
sqrt(mean((x - mean(x))^2))            # population SD (n)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 2.13809
[1] 2</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
import pandas as pd
x = np.array([2, 4, 4, 4, 5, 5, 7, 9])

print(round(np.std(x, ddof=1), 5),     # sample SD (n - 1)
      round(pd.Series(x).std(), 5),
      round(np.std(x), 5))             # population SD (n)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>2.13809 2.13809 2.0</code></pre>
    </div>
  </div>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
    <li>كان الانحراف المعياري للعيّنة 2.13809 في الأدوات الثلاث؛</li>
    <li>كان الانحراف المعياري للمجتمع 2 بالضبط، واستطعت أن تحدد أيهما يستعمل تقريرك.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">عيّنات صغيرة وفروق ظاهرة</p>
  <p>حين تكون <span dir="ltr" style="white-space:nowrap">n = 8</span> تختلف النسختان بنحو 7%. فإذا نسخت نتيجة من NumPy إلى جدول بجانب نتائج R أو SPSS فلن تتطابق الأعداد، وقد لا يعرف المحكِّم السبب. وفي دراسات المحاكاة، حيث تُقارَن التباينات عبر آلاف التكرارات، يؤدي الخلط بين المقامين إلى تحيز كل مقارنة.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> احسب نسبة الانحرافين المعياريين عندما تكون <span dir="ltr" style="white-space:nowrap">n</span> مساوية 8 و30 و1000. وبيّن أنها تساوي <span dir="ltr" style="white-space:nowrap">√(n/(n − 1))</span>.</li>
  <li><strong>Python:</strong> ماذا تعيد <code dir="ltr">pd.Series(x).std(ddof=0)</code>؟</li>
  <li><strong>R:</strong> اكتب دالة <code dir="ltr">sd_pop(x)</code> واختبرها على هذه البيانات (الجواب 2).</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?sd</code> ("uses denominator n − 1").</li>
  <li lang="en" dir="ltr">NumPy documentation. <em>numpy.std</em> (argument <code dir="ltr">ddof</code>). https://numpy.org/doc/stable/reference/generated/numpy.std.html</li>
  <li lang="en" dir="ltr">pandas documentation. <em>pandas.Series.std</em>. https://pandas.pydata.org/docs/reference/api/pandas.Series.std.html</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/beginner/data-frames/joining-tables/">→ السابق: التمرين 3.3، دمج الجداول</a>
    <a class="btn" href="/ar/code-lab/beginner/describing-data/quantiles-and-quartiles/">التالي: التمرين 4.2، المئينات والربيعات ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
