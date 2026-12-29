---
layout: default
title: "عمود زائد: المتنبئات المكررة — مختبر البرمجة، التمرين 9.2"
seo_title: "تمرين 9.2 في R وPython: عمود زائد في الانحدار"
description: "تمرين متوسط في R وPython: مع حد ثابت ومتغير صوري لكل مجموعة تعطي R القيمة NA وتعطي NumPy أعدادًا. اكتشف ما تتفق عليه الاثنتان."
permalink: /ar/code-lab/intermediate/linear-algebra/redundant-columns/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-redundant-columns
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المتوسط</span>
      <span class="badge">المجموعة 9 · الجبر الخطي للانحدار</span>
      <span class="badge">التمرين 9.2</span>
    </div>
    <h1>التمرين 9.2 — عمود زائد: المتنبئات المكررة</h1>
    <p><a href="/code-lab/intermediate/linear-algebra/redundant-columns/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">حد ثابت مع مؤشر لكل مجموعة يعني عمودًا زائدًا. تُظهر R ذلك بقيمة NA، وتعيد NumPy ثلاثة أعداد تبدو عادية.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="2 من 3" dir="ltr">★★☆</span> · الزمن: 30 دقيقة · المتطلبات: التمرينان 2.1 و9.1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy</li>
      <li>الرتبة</li>
      <li>المتغيرات الصورية</li>
      <li>أصغر معيار</li>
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
  <li>التعرف على مصفوفة تصميم أعمدتها مرتبطة خطيًا؛</li>
  <li>تفسير سبب اختلاف معاملات R وNumPy للنموذج نفسه؛</li>
  <li>التمييز بين الكميات التي تحددها البيانات والكميات التي لا تحددها.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">مجموعتان في كل منهما ثلاث قيم، ومتوسطاهما 12 و22. وللنموذج حد ثابت ومؤشر لكل مجموعة. ما المعاملات التي تتوقعها؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>y &lt;- c(10, 12, 14, 20, 22, 24)
a &lt;- c(1, 1, 1, 0, 0, 0)         # 1 in group A
b &lt;- c(0, 0, 0, 1, 1, 1)         # 1 in group B
coef(lm(y ~ a + b))</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
y = np.array([10, 12, 14, 20, 22, 24.0])
a = np.array([1, 1, 1, 0, 0, 0.0])   # 1 in group A
b = np.array([0, 0, 0, 1, 1, 1.0])   # 1 in group B
X = np.column_stack([np.ones(6), a, b])
print(np.round(np.linalg.lstsq(X, y, rcond=None)[0], 3))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>تُسقط <strong>R</strong> العمود الأخير وتضع مكانه <code dir="ltr">NA</code>:</p>
<pre class="clab-output"><code>(Intercept)           a           b 
         22         -10          NA </code></pre>
    <p>وتعيد <strong>NumPy</strong> قيمة لكل عمود:</p>
<pre class="clab-output"><code>[11.333  0.667 10.667]</code></pre>
    <p>كلاهما حل بالمربعات الصغرى. ففي R متوسط المجموعة A هو <span dir="ltr" style="white-space:nowrap">22 − 10 = 12</span>، وفي NumPy هو <span dir="ltr" style="white-space:nowrap">11.333 + 0.667 = 12</span>.</p>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>مجموع المؤشرين هو عمود الآحاد، لأن كل شخص ينتمي إلى مجموعة واحدة بالضبط. فالأعمدة الثلاثة لا تحمل إلا معلومتين: <strong>رتبة</strong> المصفوفة 2 لا 3. وإذا أضفت 5 إلى الحد الثابت وطرحت 5 من معاملَي المجموعتين بقيت كل قيمة ملائَمة كما هي. ولذلك توجد مجموعات لا نهائية من المعاملات متساوية في جودة الملاءمة.</p>
<p>وعلى البرنامج أن يختار واحدة منها. تمرّ <code dir="ltr">lm()</code> على الأعمدة من اليسار إلى اليمين، وتنحّي العمود الذي يكرر ما قبله، ويكون معامله <code dir="ltr">NA</code>. أما <code dir="ltr">np.linalg.lstsq()</code> فتعيد الحل ذا أصغر مجموع لمربعات المعاملات. وليس أي معامل خاطئًا حسابيًا، لكن المعامل المنفرد لا معنى له حتى تعرف القاعدة المستعملة.</p>
<p>وبعض الكميات واحدة في كل الحلول: القيم الملائَمة والبواقي والفرق بين المجموعتين. وتسمى كميات <strong>قابلة للتقدير</strong>.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">علامَ يتفق الحلان؟</p>
  <p>أظهر رتبة X والقيم الملائَمة. ثم احذف أحد الأعمدة بنفسك ولائم مرة أخرى، وتحقق من أن القيم الملائَمة لم تتغير. ما الفرق بين متوسطَي المجموعتين؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>y &lt;- c(10, 12, 14, 20, 22, 24)
a &lt;- c(1, 1, 1, 0, 0, 0)         # 1 in group A
b &lt;- c(0, 0, 0, 1, 1, 1)         # 1 in group B

# Your code: rank, fitted values, then a model with one indicator only</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import numpy as np
y = np.array([10, 12, 14, 20, 22, 24.0])
a = np.array([1, 1, 1, 0, 0, 0.0])   # 1 in group A
b = np.array([0, 0, 0, 1, 1, 1.0])   # 1 in group B
X = np.column_stack([np.ones(6), a, b])

# Your code: rank, fitted values, then a model with one indicator only</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>الرتبة: <code dir="ltr">qr(X)$rank</code> في R. وفي Python هي القيمة الثالثة التي تعيدها <code dir="ltr">np.linalg.lstsq()</code>.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>أبقِ الحد الثابت ومؤشر المجموعة B. يصبح الحد الثابت متوسط المجموعة A، ويصبح معامل B هو الفرق <span dir="ltr" style="white-space:nowrap">B − A</span>.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>y &lt;- c(10, 12, 14, 20, 22, 24)
a &lt;- c(1, 1, 1, 0, 0, 0)
b &lt;- c(0, 0, 0, 1, 1, 1)

X &lt;- cbind(1, a, b)
qr(X)$rank
fit &lt;- lm(y ~ a + b)
coef(fit)
unname(fitted(fit))

fit2 &lt;- lm(y ~ b)                          # drop one column yourself
coef(fit2)
all.equal(fitted(fit), fitted(fit2))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 2
(Intercept)           a           b 
         22         -10          NA 
[1] 12 12 12 22 22 22
(Intercept)           b 
         12          10 
[1] TRUE</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
y = np.array([10, 12, 14, 20, 22, 24.0])
a = np.array([1, 1, 1, 0, 0, 0.0])
b = np.array([0, 0, 0, 1, 1, 1.0])

X = np.column_stack([np.ones(6), a, b])
coef, _, rank, _ = np.linalg.lstsq(X, y, rcond=None)
print(rank)
print(np.round(coef, 3))
print(np.round(X @ coef, 3))

X2 = np.column_stack([np.ones(6), b])      # drop one column yourself
coef2 = np.linalg.lstsq(X2, y, rcond=None)[0]
print(np.round(coef2, 3))
print(np.allclose(X @ coef, X2 @ coef2), round(coef[2] - coef[1], 3))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>2
[11.333  0.667 10.667]
[12. 12. 12. 22. 22. 22.]
[12. 10.]
True 10.0</code></pre>
    </div>
  </div>
  <p>مع مؤشر واحد يكون للمعاملات معنى واضح: 12 متوسط المجموعة A، و10 الفرق بين المجموعتين. والعدد 10 نفسه مخبأ في الحلين الآخرين: <span dir="ltr" style="white-space:nowrap">0 − (−10)</span> في R، حيث يُحسب العمود المنحّى 0، و<span dir="ltr" style="white-space:nowrap">10.667 − 0.667</span> في NumPy.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
<ul>
  <li>كانت الرتبة 2 مع أن للمصفوفة X عددًا من الأعمدة قدره 3؛</li>
  <li>كانت القيم الملائَمة 12 للمجموعة A و22 للمجموعة B في كل نسخة؛</li>
  <li>كان الفرق بين المجموعتين 10 في كل نسخة.</li>
</ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">ظهور عدد لا يعني أن النموذج سليم</p>
  <p>يحدث الشيء نفسه حين تضم مجموعة البيانات مجموعًا وكل أجزائه، أو نسبًا مئوية مجموعها 100، أو درجة الحرارة بالوحدتين <span dir="ltr" style="white-space:nowrap">°C</span> و<span dir="ltr" style="white-space:nowrap">°F</span>. تنبّهك R بقيمة <code dir="ltr">NA</code> يسهل إغفالها في جدول طويل. أما NumPy فلا تعطي أي علامة سوى الرتبة. فقارن الرتبة بعدد الأعمدة قبل أن تفسر أي معامل.</p>
  <p>ولا تبقى التنبؤات لحالات جديدة صالحة إلا إذا اتبعت الحالات الجديدة القاعدة نفسها، كأن ينتمي كل شخص من جديد إلى مجموعة واحدة بالضبط.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> احذف الحد الثابت وأبقِ المؤشرين. ماذا تعني المعاملات الآن؟</li>
  <li><strong>R:</strong> شغّل <code dir="ltr">lm(y ~ b + a)</code>. أي عمود يُنحّى، وما الذي يتغير؟</li>
  <li><strong>Python:</strong> جرّب <code dir="ltr">np.linalg.solve(X.T @ X, X.T @ y)</code>. ماذا تقول NumPy هذه المرة، ولماذا لم تقل شيئًا في التمرين 9.1؟</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?lm</code> and <code dir="ltr">?qr</code>.</li>
  <li lang="en" dir="ltr">NumPy documentation. <em>numpy.linalg.lstsq</em>. https://numpy.org/doc/stable/reference/generated/numpy.linalg.lstsq.html</li>
  <li lang="en" dir="ltr">Higham, N. J. (2002). <em>Accuracy and Stability of Numerical Algorithms</em> (2nd ed.), Chapter 20. SIAM.</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/intermediate/linear-algebra/normal-equations-or-qr/">→ السابق: التمرين 9.1، المعادلات الطبيعية أم QR</a>
    <a class="btn" href="/ar/code-lab/intermediate/linear-algebra/centring-and-scaling/">التالي: التمرين 9.3، التمركز وتغيير المقياس ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
