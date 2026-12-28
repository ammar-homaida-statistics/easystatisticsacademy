---
layout: default
title: "إعادة التدوير والبث: تمركز مصفوفة بيانات — مختبر البرمجة، التمرين 1.1"
seo_title: "تمرين 1.1 في R وPython: إعادة التدوير والبث"
description: "تمرين للمبتدئين في R وPython: كيف تعيد R تدوير المتجهات وكيف تبث NumPy المصفوفات، ولماذا يعطي طرح متوسطات الأعمدة في R نتيجة خاطئة بلا تحذير."
permalink: /ar/code-lab/beginner/vectors-and-arrays/recycling-and-broadcasting/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-recycling-and-broadcasting
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المبتدئ</span>
      <span class="badge">المجموعة 1 · المتجهات والمصفوفات</span>
      <span class="badge">التمرين 1.1</span>
    </div>
    <h1>التمرين 1.1 — إعادة التدوير والبث: تمركز مصفوفة بيانات</h1>
    <p><a href="/code-lab/beginner/vectors-and-arrays/recycling-and-broadcasting/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">يبدو طرح متوسطات الأعمدة من مصفوفة البيانات سطرًا واحدًا من الشيفرة. لكن السطر البديهي في R خاطئ، ويعمل من دون أي تحذير.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="1 من 3" dir="ltr">★☆☆</span> · الزمن: 20 دقيقة · المتطلبات: إنشاء المتجهات والمصفوفات</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy</li>
      <li>إعادة التدوير</li>
      <li>البث</li>
      <li>التمركز</li>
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
  <li>توقّع ما يحدث حين تجمع R متجهات مختلفة الأطوال (<strong>إعادة التدوير</strong>، <span dir="ltr">recycling</span>)؛</li>
  <li>توقّع متى تجمع NumPy مصفوفات مختلفة الأشكال (<strong>البث</strong>، <span dir="ltr">broadcasting</span>) ومتى ترفض ذلك؛</li>
  <li>تمركز أعمدة مصفوفة بيانات تمركزًا صحيحًا في اللغتين، والتحقق من النتيجة.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">قبل أن تشغّل أي شيء: ماذا يعيد كل سطر؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>1:6 + c(10, 20)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
np.arange(1, 7) + np.array([10, 20])</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>تكرر <strong>R</strong> المتجه الأقصر حتى يساوي الأطول، فيصبح <code dir="ltr">c(10, 20)</code> مساويًا <code dir="ltr">10, 20, 10, 20, 10, 20</code>:</p>
<pre class="clab-output"><code>[1] 11 22 13 24 15 26</code></pre>
    <p>أما <strong>NumPy</strong> فترفض، لأن الشكلين <code dir="ltr">(6,)</code> و<code dir="ltr">(2,)</code> غير متوافقين:</p>
<pre class="clab-output"><code>ValueError: operands could not be broadcast together with shapes (6,) (2,)</code></pre>
    <p>R متساهلة وNumPy صارمة. وليس أحد السلوكين «أفضل»، لكن عليك أن تعرف أيهما تستعمل.</p>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p><strong>إعادة التدوير (R).</strong> حين يختلف طولا متجهين تكرر R الأقصر منهما. وإذا كان الطول الأكبر من مضاعفات الأصغر فلا يظهر <em>أي تحذير</em>. والمصفوفة متجه مخزَّن عمودًا بعد عمود، ولذلك تجري إعادة التدوير أيضًا <em>نزولًا مع الأعمدة</em>.</p>
<p><strong>البث (NumPy).</strong> تقارن NumPy الأشكال بدءًا من البعد <em>الأخير</em> رجوعًا إلى الأول. ويتوافق بُعدان إذا تساويا أو كان أحدهما 1. ولذلك يطابق صف متوسطات الأعمدة ذو الشكل <code dir="ltr">(p,)</code> كل صف في مصفوفة شكلها <code dir="ltr">(n, p)</code>.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">مركِز أعمدة هذه المصفوفة</p>
  <p>كل عمود متغير (مثل الطول والوزن)، وكل صف مشاهدة. أنشئ مصفوفة <code dir="ltr">Xc</code> يكون متوسط كل عمود فيها صفرًا. ثم تأكد من أن متوسطات أعمدة <code dir="ltr">Xc</code> تساوي صفرًا.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>X &lt;- matrix(c(1, 2, 3,
              10, 20, 30), ncol = 2)
X
colMeans(X)

# Your code: Xc &lt;- ...</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import numpy as np
X = np.array([[1, 10],
              [2, 20],
              [3, 30]])
print(X)
print(X.mean(axis=0))

# Your code: Xc = ...</code></pre>
    </div>
  </div>
  <p>جرّب أولًا سطر R «البديهي» <code dir="ltr">X - colMeans(X)</code> وانظر إلى النتيجة بعناية.</p>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>اكتب الأعداد الستة في <code dir="ltr">X</code> بالترتيب الذي تخزنها به R (عمودًا بعد عمود)، واكتب تحتها <code dir="ltr">colMeans(X)</code> مكررًا. أي متوسط يُطرح من أي عدد؟</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>تحتاج في R إلى دالة تطبّق إحصاءة ملخِّصة <em>على بُعد تختاره</em> من المصفوفة. انظر صفحة المساعدة للدالة <code dir="ltr">sweep()</code>؛ و<code dir="ltr">MARGIN = 2</code> يعني الأعمدة.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 3 (Python)</summary>
  <p>شكل <code dir="ltr">X.mean(axis=0)</code> هو <code dir="ltr">(2,)</code>. قارنه بشكل <code dir="ltr">X</code> بدءًا من البعد الأخير.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>X &lt;- matrix(c(1, 2, 3,
              10, 20, 30), ncol = 2)

# Wrong: colMeans(X) = (2, 20) is recycled DOWN the columns
X - colMeans(X)

# Right: subtract the mean of each column from that column
Xc &lt;- sweep(X, MARGIN = 2, STATS = colMeans(X))
Xc
colMeans(Xc)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>     [,1] [,2]
[1,]   -1  -10
[2,]  -18   18
[3,]    1   10

     [,1] [,2]
[1,]   -1  -10
[2,]    0    0
[3,]    1   10

[1] 0 0</code></pre>
      <p>تطرح النسخة الخاطئة القيم 2 ثم 20 ثم 2 من العمود الأول، و20 ثم 2 ثم 20 من الثاني. ولأن 6 من مضاعفات 2 لا تعطي R أي تحذير. والأمر <code dir="ltr">scale(X, scale = FALSE)</code> يمركز تمركزًا صحيحًا أيضًا (ويضيف الخاصية <code dir="ltr">"scaled:center"</code>).</p>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
X = np.array([[1, 10],
              [2, 20],
              [3, 30]])

Xc = X - X.mean(axis=0)   # (3, 2) and (2,) broadcast row by row
print(Xc)
print(Xc.mean(axis=0))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[[ -1. -10.]
 [  0.   0.]
 [  1.  10.]]
[0. 0.]</code></pre>
      <p>السطر البديهي صحيح هنا، لأن البث يحاذي البعد الأخير (عمودان) مع المتوسطين.</p>
    </div>
  </div>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
    <li>كان العمود الأول في المصفوفة المتمركزة <code dir="ltr">(-1, 0, 1)</code> والثاني <code dir="ltr">(-10, 0, 10)</code>؛</li>
    <li>كانت متوسطات أعمدة <code dir="ltr">Xc</code> تساوي <code dir="ltr">0 0</code> (وفي البيانات الأكبر صفرًا تقريبًا في حدود <code dir="ltr">1e-15</code>: استعمل <code dir="ltr">all.equal()</code> في R أو <code dir="ltr">np.allclose()</code> في Python، لا <code dir="ltr">==</code>).</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">خطأ إحصائي صامت</p>
  <p>التمركز هو الخطوة الأولى في مصفوفات التغاير والمركّبات الرئيسة وانحدار ريدج وكثير من عمليات المحاكاة. ومع <code dir="ltr">X - colMeans(X)</code> تعمل الشيفرة وتبدو الأعداد معقولة، لكن كل نتيجة تُبنى عليها خاطئة. ويظهر هذا السطر أيضًا في شيفرات تكتبها أدوات الذكاء الاصطناعي، فمن المفيد أن تتعرف عليه بنظرة واحدة. والعادة التي تحميك: <strong>بعد كل تحويل تحقق من خاصية تعرف أنها يجب أن تتحقق</strong>، وهي هنا أن متوسطات الأعمدة تساوي صفرًا.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>R:</strong> شغّل <code dir="ltr">1:5 + c(10, 20)</code>. ما الذي يتغير، ولماذا تكون هذه الحالة <em>أكثر أمانًا</em> من الحالة السابقة؟</li>
  <li><strong>Python:</strong> جرّب تمركز <em>الصفوف</em> بالأمر <code dir="ltr">X - X.mean(axis=1)</code>. فسّر الخطأ، ثم أصلحه باستعمال <code dir="ltr">keepdims=True</code>.</li>
  <li><strong>كلتاهما:</strong> مركِز الأعمدة ووحّد مقياسها (الدرجات المعيارية)، وتحقق من أن متوسط كل عمود 0 وانحرافه المعياري 1. ولاحظ أن <code dir="ltr">sd()</code> في R تقسم على <span dir="ltr" style="white-space:nowrap"><em>n</em> − 1</span>، بينما تقسم <code dir="ltr">std()</code> في NumPy على <em>n</em> ما لم تحدد <code dir="ltr">ddof=1</code>.</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R Core Team. <em>An Introduction to R</em>, Section 2.2 (vector arithmetic and the recycling rule). https://cran.r-project.org/manuals.html</li>
  <li lang="en" dir="ltr">NumPy documentation. <em>Broadcasting</em>. https://numpy.org/doc/stable/user/basics.broadcasting.html</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/#exercises">→ التمارين العربية</a>
    <a class="btn" href="/ar/code-lab/beginner/vectors-and-arrays/missing-values/">التالي: التمرين 1.2، القيم المفقودة ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
