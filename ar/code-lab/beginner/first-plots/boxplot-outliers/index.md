---
layout: default
title: "القيم الشاذة في المخطط الصندوقي: المفصلات أم الربيعات؟ — مختبر البرمجة، التمرين 5.2"
seo_title: "تمرين 5.2 في R وPython: القيم الشاذة في المخطط الصندوقي"
description: "تمرين للمبتدئين في R وPython: تستعمل boxplot() في R مفصلات توكي، وتستعمل matplotlib ربيعات النوع 7، فقد تكون النقطة نفسها شاذة في أحدهما دون الآخر."
permalink: /ar/code-lab/beginner/first-plots/boxplot-outliers/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-boxplot-outliers
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المبتدئ</span>
      <span class="badge">المجموعة 5 · الرسوم الأولى</span>
      <span class="badge">التمرين 5.2</span>
    </div>
    <h1>التمرين 5.2 — القيم الشاذة في المخطط الصندوقي: المفصلات أم الربيعات؟</h1>
    <p><a href="/code-lab/beginner/first-plots/boxplot-outliers/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">يعلّم المخطط الصندوقي النقاط الأبعد من <span dir="ltr" style="white-space:nowrap">1.5 × IQR</span> بوصفها قيمًا شاذة. لكن R وmatplotlib تحسبان الصندوق بطريقتين مختلفتين، فقد تُرسم القيمة نفسها شاذة في Python وعادية في R.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="1 من 3" dir="ltr">★☆☆</span> · الزمن: 20 دقيقة · المتطلبات: التمرين 4.2</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy · pandas · matplotlib</li>
      <li>المخططات الصندوقية</li>
      <li>القيم الشاذة</li>
      <li>المدى الربيعي</li>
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
  <li>حساب الصندوق والشاربين والقيم الشاذة التي يقوم عليها المخطط الصندوقي؛</li>
  <li>شرح مفصلات توكي واختلافها عن ربيعات النوع 7؛</li>
  <li>ذكر القيم الشاذة مع القاعدة التي تحددها.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">قبل أن تشغّل أي شيء: ماذا يعيد كل سطر؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>y &lt;- c(1, 2, 3, 4, 5, 6, 7, 8, 9, 15)
boxplot.stats(y)$stats   # lower whisker, hinge, median, hinge, upper whisker
boxplot.stats(y)$out     # outliers</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
from matplotlib import cbook
y = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 15])
s = cbook.boxplot_stats(y)[0]    # what plt.boxplot(y) draws
print(s["q1"], s["q3"], s["whishi"], s["fliers"])</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p><strong>R</strong>: لا قيم شاذة، ويصل الشارب العلوي إلى 15:</p>
<pre class="clab-output"><code>[1]  1.0  3.0  5.5  8.0 15.0
numeric(0)</code></pre>
    <p><strong>matplotlib</strong>: صندوق أضيق، وتُرسم 15 قيمةً شاذة:</p>
<pre class="clab-output"><code>3.25 7.75 9 [15]</code></pre>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>تستعمل <code dir="ltr">boxplot()</code> في R <strong>مفصلات توكي</strong> (<code dir="ltr">fivenum()</code>): وهي وسيطا النصفين الأدنى والأعلى من البيانات، وهما هنا 3 و8. والسياجان هما <span dir="ltr" style="white-space:nowrap">8 + 1.5 × 5 = 15.5</span> و<span dir="ltr" style="white-space:nowrap">3 − 7.5 = −4.5</span>، فتقع 15 داخلهما.</p>
<p>وتستعمل matplotlib <strong>ربيعات النوع 7</strong> من التمرين 4.2، وهي هنا 3.25 و7.75. والسياج العلوي <span dir="ltr" style="white-space:nowrap">7.75 + 1.5 × 4.5 = 14.5</span>، فتقع 15 خارجه. والطريقتان معياريتان، وتتقاربان كثيرًا في العيّنات الكبيرة، لكن النقطة الحدّية في العيّنات الصغيرة قد تنتقل من جانب إلى آخر.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">القيم الشاذة وفق القاعدتين</p>
  <p>احسب للبيانات السابقة السياج العلوي، واذكر القيم الشاذة وفق القاعدتين (مفصلات توكي وربيعات النوع 7) في اللغتين.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>y &lt;- c(1, 2, 3, 4, 5, 6, 7, 8, 9, 15)

# Your code: ...</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import numpy as np
y = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 15])

# Your code: ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>R: تعطي <code dir="ltr">fivenum(y)[c(2, 4)]</code> المفصلات، وتعطي <code dir="ltr">quantile(y, c(0.25, 0.75))</code> ربيعات النوع 7.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>Python: حين يكون عدد القيم زوجيًا تكون المفصلات وسيطي النصفين الأول والثاني بعد الترتيب: <code dir="ltr">np.median(np.sort(y)[:5])</code> و<code dir="ltr">np.median(np.sort(y)[5:])</code>.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>y &lt;- c(1, 2, 3, 4, 5, 6, 7, 8, 9, 15)

h &lt;- fivenum(y)[c(2, 4)]                   # Tukey hinges (R boxplot)
q &lt;- quantile(y, c(0.25, 0.75), names = FALSE)   # type 7 (matplotlib)
c(h[2] + 1.5 * diff(h), q[2] + 1.5 * diff(q))   # upper fences
y[y &gt; h[2] + 1.5 * diff(h)]                # outliers, hinges
y[y &gt; q[2] + 1.5 * diff(q)]                # outliers, type 7</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 15.5 14.5
numeric(0)
[1] 15</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
y = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 15])

ys = np.sort(y)
h1, h3 = np.median(ys[:5]), np.median(ys[5:])   # Tukey hinges (R boxplot)
q1, q3 = np.quantile(y, [0.25, 0.75])           # type 7 (matplotlib)
print(h3 + 1.5 * (h3 - h1), q3 + 1.5 * (q3 - q1))
print(y[y &gt; h3 + 1.5 * (h3 - h1)])
print(y[y &gt; q3 + 1.5 * (q3 - q1)])</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>15.5 14.5
[]
[15]</code></pre>
    </div>
  </div>
  <p>يظهر الجانب العلوي وحده لأنه لا توجد قيمة قريبة من السياجين السفليين (<span dir="ltr" style="white-space:nowrap">−4.5</span> و<span dir="ltr" style="white-space:nowrap">−3.5</span>).</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
    <li>كان السياج العلوي 15.5 بمفصلات توكي و14.5 بربيعات النوع 7؛</li>
    <li>كانت 15 قيمةً شاذة وفق قاعدة النوع 7 وحدها.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">«الشاذة» قاعدة لا صفة</p>
  <p>حذف القيم «الشاذة» أو تقليل وزنها لأن المخطط الصندوقي علّمها يجعل التحليل متوقفًا على البرنامج الذي رسم المخطط. فاذكر القاعدة («أبعد من <span dir="ltr" style="white-space:nowrap">1.5 × IQR</span>، بربيعات النوع 7»)، وعامل النقاط المعلَّمة بوصفها قيمًا ينبغي التحقيق فيها، لا قيمًا تُحذف تلقائيًا.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>R:</strong> شغّل <code dir="ltr">boxplot(y, range = 3)</code>. ماذا يغيّر <code dir="ltr">range</code>؟</li>
  <li><strong>Python:</strong> ارسم <code dir="ltr">plt.boxplot(y, whis=(0, 100))</code>. ماذا يُظهر الشاربان الآن؟</li>
  <li><strong>كلتاهما:</strong> أضف قيمة أخرى هي 10 فتصير <span dir="ltr" style="white-space:nowrap">n = 11</span>. هل تتفق القاعدتان الآن؟</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">Tukey, J. W. (1977). <em>Exploratory Data Analysis</em>. Addison-Wesley.</li>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?boxplot.stats</code> and <code dir="ltr">?fivenum</code>.</li>
  <li lang="en" dir="ltr">matplotlib documentation. <em>matplotlib.pyplot.boxplot</em> (argument <code dir="ltr">whis</code>). https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.boxplot.html</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/beginner/first-plots/histogram-bins/">→ السابق: التمرين 5.1، فترات المدرّج التكراري</a>
    <a class="btn" href="/ar/code-lab/beginner/first-plots/bar-chart-order/">التالي: التمرين 5.3، ترتيب مخطط الأعمدة ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
