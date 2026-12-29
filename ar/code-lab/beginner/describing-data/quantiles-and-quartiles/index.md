---
layout: default
title: "المئينات والربيعات: لماذا تختلف البرامج؟ — مختبر البرمجة، التمرين 4.2"
seo_title: "تمرين 4.2 في R وPython: المئينات والربيعات"
description: "تمرين للمبتدئين في R وPython: لمئين العيّنة تسعة تعريفات شائعة؛ تستعمل R وNumPy النوع 7 افتراضيًا، ويستعمل SPSS النوع 6. أعد إنتاج ربيعات كل أداة."
permalink: /ar/code-lab/beginner/describing-data/quantiles-and-quartiles/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-quantiles-and-quartiles
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المبتدئ</span>
      <span class="badge">المجموعة 4 · وصف البيانات</span>
      <span class="badge">التمرين 4.2</span>
    </div>
    <h1>التمرين 4.2 — المئينات والربيعات: لماذا تختلف البرامج؟</h1>
    <p><a href="/code-lab/beginner/describing-data/quantiles-and-quartiles/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">اسأل R وPython وSPSS عن الربيع الأول للأعداد <span dir="ltr" style="white-space:nowrap">1, 2, …, 10</span> وستحصل على إجابتين مختلفتين. وكلتاهما صحيحة، لأنهما تستعملان تعريفين مختلفين لمئين العيّنة.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="1 من 3" dir="ltr">★☆☆</span> · الزمن: 20 دقيقة · المتطلبات: التمرين 4.1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · pandas</li>
      <li>المئينات</li>
      <li>الربيعات</li>
      <li>قابلية إعادة الإنتاج</li>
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
  <li>شرح سبب وجود عدة تعريفات لمئينات العيّنة؛</li>
  <li>إعادة إنتاج ربيعات R وNumPy وSPSS؛</li>
  <li>ذكر التعريف الذي يستعمله التقرير.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">قبل أن تشغّل أي شيء: ماذا يعيد كل سطر؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>x &lt;- 1:10
quantile(x, c(0.25, 0.75))</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
x = np.arange(1, 11)
print(np.quantile(x, [0.25, 0.75]))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>تتفق R وNumPy، لأن لهما الإعداد الافتراضي نفسه (النوع 7 عند هايندمان وفان):</p>
<pre class="clab-output"><code> 25%  75% 
3.25 7.75 </code></pre>
<pre class="clab-output"><code>[3.25 7.75]</code></pre>
    <p>يعطي SPSS القيمتين 2.75 و8.25 للبيانات نفسها (النوع 6).</p>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>مع 10 قيم يقع المئين الخامس والعشرون <em>بين</em> مشاهدتين، وثمة عدة قواعد معقولة لتحديد موضعه بدقة. ويسرد هايندمان وفان (1996) تسعًا منها. يضع النوع 7 المئين ذا الاحتمال <span dir="ltr" style="white-space:nowrap"><em>p</em></span> في الموضع <span dir="ltr" style="white-space:nowrap">1 + <em>p</em>(<em>n</em> − 1) = 3.25</span> ثم يستكمل بين المشاهدتين (القيمة 3.25). ويستعمل النوع 6 الموضع <span dir="ltr" style="white-space:nowrap"><em>p</em>(<em>n</em> + 1) = 2.75</span> (القيمة 2.75).</p>
<p>تستعمل <code dir="ltr">quantile()</code> في R النوع 7 افتراضيًا، وتقبل القيم من <code dir="ltr">type = 1</code> إلى <code dir="ltr">9</code>. وتستعمل NumPy وpandas النوع 7 افتراضيًا أيضًا، والخيار <code dir="ltr">method="weibull"</code> في NumPy هو النوع 6. ويستعمل SPSS و<code dir="ltr">QUARTILE.EXC</code> في Excel النوع 6، وتستعمل <code dir="ltr">QUARTILE.INC</code> في Excel النوع 7. وتتلاشى الفروق في العيّنات الكبيرة، لكنها مهمة في العيّنات الصغيرة، وفي المخططات الصندوقية وقواعد القيم الشاذة المبنية على المدى الربيعي.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">أعد إنتاج ربيعات SPSS</p>
  <p>احسب الربيعين الأول والثالث للأعداد <span dir="ltr" style="white-space:nowrap">1, 2, …, 10</span> بطريقة SPSS (2.75 و8.25) في R وPython، واحسب المدى الربيعي وفق كل تعريف.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>x &lt;- 1:10

# Your code: ...</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import numpy as np
x = np.arange(1, 11)

# Your code: ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>R: للدالة <code dir="ltr">quantile()</code> وسيط اسمه <code dir="ltr">type</code>.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>NumPy: للدالة <code dir="ltr">np.quantile()</code> وسيط اسمه <code dir="ltr">method</code>، وتعريف SPSS اسمه فيها <code dir="ltr">"weibull"</code>.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>x &lt;- 1:10

quantile(x, c(0.25, 0.75), type = 6)   # SPSS definition
IQR(x)                                 # type 7: 7.75 - 3.25
IQR(x, type = 6)                       # type 6: 8.25 - 2.75</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code> 25%  75% 
2.75 8.25 
[1] 4.5
[1] 5.5</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
x = np.arange(1, 11)

q6 = np.quantile(x, [0.25, 0.75], method="weibull")   # SPSS definition
q7 = np.quantile(x, [0.25, 0.75])                     # default (type 7)
print(q6)
print(q7[1] - q7[0], q6[1] - q6[0])</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[2.75 8.25]
4.5 5.5</code></pre>
    </div>
  </div>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
    <li>كان الربيعان بطريقة SPSS هما 2.75 و8.25؛</li>
    <li>كان المدى الربيعي 4.5 وفق التعريف الافتراضي و5.5 وفق تعريف SPSS.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">بيانات واحدة ومخططان صندوقيان مختلفان</p>
  <p>يغيّر الفرق بين مدى ربيعي يساوي 4.5 وآخر يساوي 5.5 سياجي <span dir="ltr" style="white-space:nowrap">1.5 × IQR</span> المستعملين في تعليم القيم الشاذة، فقد تكون القيمة «شاذة» في برنامج وغير شاذة في آخر. وحين يجب إعادة إنتاج النتائج في برامج مختلفة، أو مقارنتها بجدول منشور، فاذكر تعريف المئين (مثل «النوع 7، هايندمان وفان 1996»).</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>R:</strong> احسب الوسيط بالأنواع التسعة كلها: <code dir="ltr">sapply(1:9, function(t) quantile(x, 0.5, type = t))</code>. هل تتفق؟ ولماذا؟</li>
  <li><strong>Python:</strong> تحقق من أن <code dir="ltr">pd.Series(x).quantile([0.25, 0.75])</code> تتفق مع الإعداد الافتراضي في R.</li>
  <li><strong>كلتاهما:</strong> أعد التمرين مع <code dir="ltr">x = 1:100</code>. كم يبلغ الفرق بين النوعين 6 و7 الآن؟</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">Hyndman, R. J., &amp; Fan, Y. (1996). Sample quantiles in statistical packages. <em>The American Statistician</em>, 50(4), 361–365.</li>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?quantile</code> (argument <code dir="ltr">type</code>).</li>
  <li lang="en" dir="ltr">NumPy documentation. <em>numpy.quantile</em> (argument <code dir="ltr">method</code>). https://numpy.org/doc/stable/reference/generated/numpy.quantile.html</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/beginner/describing-data/standard-deviation-divisor/">→ السابق: التمرين 4.1، الانحراف المعياري</a>
    <a class="btn" href="/ar/code-lab/beginner/describing-data/rounding-for-reports/">التالي: التمرين 4.3، تقريب الأعداد في التقارير ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
