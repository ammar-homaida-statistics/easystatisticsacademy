---
layout: default
title: "التمركز والقياس: النموذج نفسه بأعداد أفضل — مختبر البرمجة، التمرين 9.3"
seo_title: "تمرين 9.3 في R وPython: التمركز وتغيير المقياس"
description: "تمرين متوسط في R وPython: قِس السنوات بالعقود منذ عام 2000، وشاهد عدد الشرط ينخفض من 1.28e11 إلى 3.3، ثم أعد المعاملات إلى وحداتها الأصلية."
permalink: /ar/code-lab/intermediate/linear-algebra/centring-and-scaling/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-centring-and-scaling
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المتوسط</span>
      <span class="badge">المجموعة 9 · الجبر الخطي للانحدار</span>
      <span class="badge">التمرين 9.3</span>
    </div>
    <h1>التمرين 9.3 — التمركز وتغيير المقياس: النموذج نفسه بأعداد أفضل</h1>
    <p><a href="/code-lab/intermediate/linear-algebra/centring-and-scaling/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">قِس الزمن بالعقود منذ عام 2000 بدلًا من السنوات منذ السنة 0. لا يتغير المنحنى الملائَم، وتختفي المشكلة العددية في التمرين 9.1.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="2 من 3" dir="ltr">★★☆</span> · الزمن: 30 دقيقة · المتطلبات: التمرينان 9.1 و9.2</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy</li>
      <li>التمركز</li>
      <li>تغيير المقياس</li>
      <li>كثيرات الحدود</li>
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
  <li>خفض عدد الشرط في انحدار كثير الحدود بالتمركز وتغيير المقياس؛</li>
  <li>إعادة المعاملات إلى الوحدات الأصلية؛</li>
  <li>بيان ما يغيّره التمركز وما لا يغيّره.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">ما قوة الارتباط بين السنة ومربعها، قبل طرح 2000 وبعده؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>x &lt;- 1980:2020
round(cor(x, x^2), 6)
round(cor(x - 2000, (x - 2000)^2), 6)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
x = np.arange(1980.0, 2021.0)
print(round(np.corrcoef(x, x**2)[0, 1], 6))
print(round(abs(np.corrcoef(x - 2000, (x - 2000)**2)[0, 1]), 6))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>قبل التمركز يكاد الارتباط يساوي 1، وبعده يساوي 0:</p>
<pre class="clab-output"><code>[1] 0.999997
[1] 0</code></pre>
    <p>يساوي 0 تمامًا هنا لأن السنوات متماثلة حول 2000. وفي غير هذه الحالة يكون عادة أصغر بكثير مما كان، لكنه لا يساوي الصفر. (تطبع Python القيمتين <code dir="ltr">0.999997</code> و<code dir="ltr">0.0</code>.)</p>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>كثير الحدود التربيعي في السنة وكثير الحدود التربيعي في <span dir="ltr" style="white-space:nowrap">z = (year − 2000) / 10</span> يصفان مجموعة المنحنيات نفسها. لا يتغير إلا أسماء النقاط على المحور. ولذلك يبقى أفضل منحنى وقيمه الملائَمة وبواقيه كما هي.</p>
<p>أما الأعداد فتسلك سلوكًا مختلفًا تمامًا. بين 1980 و2020 تبدو السنة ومربعها خطين مستقيمين، وعلى المربعات الصغرى أن تجد الفرق الصغير بينهما. وبعد <strong>التمركز</strong> يصبح المربع منحنيًا حقًا. ثم يقرّب <strong>تغيير المقياس</strong> بين أحجام الأعمدة: تمتد z من <span dir="ltr" style="white-space:nowrap">−2</span> إلى 2، ويمتد <span dir="ltr" style="white-space:nowrap">z²</span> من 0 إلى 4.</p>
<p>للعودة إلى الوحدات الأصلية اكتب <span dir="ltr" style="white-space:nowrap">g₀ + g₁z + g₂z²</span> حيث <span dir="ltr" style="white-space:nowrap">z = (x − m) / 10</span>، واجمع قوى x:</p>
<ul>
  <li><span dir="ltr" style="white-space:nowrap">b₂ = g₂ / 100</span></li>
  <li><span dir="ltr" style="white-space:nowrap">b₁ = g₁ / 10 − 2 m b₂</span></li>
  <li><span dir="ltr" style="white-space:nowrap">b₀ = g₀ − m g₁ / 10 + m² b₂</span></li>
</ul>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">أنقذ المعادلات الطبيعية</p>
  <p>قارن بين ثلاثة أعداد للشرط: السنوات الخام، والسنوات بعد التمركز، والعقود منذ عام 2000. ثم لائم النموذج بالعقود باستعمال المعادلات الطبيعية، وهي الطريقة التي فشلت في التمرين 9.1، وأعد المعاملات إلى السنوات. ينبغي أن تساوي 1 و1 و1.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>x &lt;- 1980:2020
y &lt;- 1 + x + x^2
m &lt;- 2000
z &lt;- (x - m) / 10                          # decades since 2000

# Your code: three condition numbers, the fit in z, then b2, b1 and b0</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import numpy as np
x = np.arange(1980.0, 2021.0)
y = 1 + x + x**2
m = 2000
z = (x - m) / 10                           # decades since 2000

# Your code: three condition numbers, the fit in z, then b2, b1 and b0</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>أنشئ لكل نسخة مصفوفة واحدة بـ <code dir="ltr">cbind(1, z, z^2)</code> في R أو <code dir="ltr">np.column_stack()</code> في Python، واستعمل دالة عدد الشرط من التمرين 9.1.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>احسب b₂ أولًا، فالصيغتان الأخريان تحتاجان إليه.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>x &lt;- 1980:2020
y &lt;- 1 + x + x^2
m &lt;- 2000
z &lt;- (x - m) / 10                          # decades since 2000

Z &lt;- cbind(1, z, z^2)
signif(kappa(cbind(1, x, x^2), exact = TRUE), 3)
signif(kappa(cbind(1, x - m, (x - m)^2), exact = TRUE), 3)
signif(kappa(Z, exact = TRUE), 3)

g &lt;- drop(solve(t(Z) %*% Z, t(Z) %*% y))   # normal equations, now safe
round(unname(g), 6)

b2 &lt;- g[[3]] / 100                         # back to years
b1 &lt;- g[[2]] / 10 - 2 * m * b2
b0 &lt;- g[[1]] - m * g[[2]] / 10 + m^2 * b2
round(c(b0, b1, b2), 3)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 1.28e+11
[1] 282
[1] 3.32
[1] 4002001   40010     100
[1] 1 1 1</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
x = np.arange(1980.0, 2021.0)
y = 1 + x + x**2
m = 2000
z = (x - m) / 10                           # decades since 2000

one = np.ones(41)
Z = np.column_stack([one, z, z**2])
for M in ([one, x, x**2], [one, x - m, (x - m)**2], [one, z, z**2]):
    print(f"{np.linalg.cond(np.column_stack(M)):.3g}")

g = np.linalg.solve(Z.T @ Z, Z.T @ y)      # normal equations, now safe
print(g.round(6).tolist())

b2 = g[2] / 100                            # back to years
b1 = g[1] / 10 - 2 * m * b2
b0 = g[0] - m * g[1] / 10 + m**2 * b2
print([round(float(v), 3) for v in (b0, b1, b2)])</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>1.28e+11
282
3.32
[4002001.0, 40010.0, 100.0]
[1.0, 1.0, 1.0]</code></pre>
    </div>
  </div>
  <p>ينخفض عدد الشرط من <span dir="ltr" style="white-space:nowrap">1.28 × 10<sup>11</sup></span> إلى 282 بالتمركز، وإلى 3.32 بتغيير المقياس أيضًا. ومربعه الآن نحو 11، فلا تفقد المعادلات الطبيعية إلا نحو رقم واحد.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
<ul>
  <li>كانت أعداد الشرط نحو <span dir="ltr" style="white-space:nowrap">1.28 × 10<sup>11</sup></span> و282 و3.32؛</li>
  <li>كانت المعاملات بالعقود 4002001 و40010 و100؛</li>
  <li>وكانت بعد إعادتها إلى السنوات 1 و1 و1.</li>
</ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">ما يصلحه التمركز وما لا يصلحه</p>
  <p>يجعل التمركز المعاملات ذات القوى الدنيا أسهل قراءة. فبالسنوات يكون الحد الثابت هو القيمة في السنة 0، أي قبل البيانات بنحو ألفي عام. وبعد التمركز يصبح القيمة في عام 2000، ويصبح المعامل الخطي ميل المنحنى في عام 2000.</p>
  <p>لكنه لا يضيف أي معلومات. فتقدير الانحناء وخطؤه المعياري وقيمته الاحتمالية تبقى كما كانت، باستثناء تغيّر الوحدات، وكذلك التنبؤات. وإذا كان الارتباط قويًا بين متنبئين <em>مختلفين</em> فلا يحل التمركز المشكلة، لأنه لا يغيّر الارتباط بينهما.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> اجعل المركز 1990 بدلًا من 2000. أي المعاملات يتغير، وأيها يبقى كما هو؟</li>
  <li><strong>R:</strong> قارن <code dir="ltr">lm(y ~ poly(x, 2))</code> بملاءمتك. أعمدة <code dir="ltr">poly()</code> متعامدة. فما عدد شرطها؟</li>
  <li><strong>كلتاهما:</strong> أضف أخطاء عشوائية إلى y، وقارن الخطأ المعياري للحد التربيعي قبل التمركز وبعده.</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">Higham, N. J. (2002). <em>Accuracy and Stability of Numerical Algorithms</em> (2nd ed.), Chapter 20. SIAM.</li>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?poly</code> and <code dir="ltr">?kappa</code>.</li>
  <li lang="en" dir="ltr">NumPy documentation. <em>numpy.linalg.cond</em>. https://numpy.org/doc/stable/reference/generated/numpy.linalg.cond.html</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/intermediate/linear-algebra/redundant-columns/">→ السابق: التمرين 9.2، الأعمدة الزائدة</a>
    <a class="btn" href="/ar/code-lab/intermediate/debugging/reading-errors/">التالي: التمرين 10.1، اقرأ رسالة الخطأ أولًا ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
