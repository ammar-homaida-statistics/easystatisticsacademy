---
layout: default
title: "مقارنة الأعداد العشرية مقارنة آمنة — مختبر البرمجة، التمرين 1.3"
seo_title: "تمرين 1.3 في R وPython: مقارنة الأعداد العشرية"
description: "تمرين للمبتدئين في R وPython: لماذا لا يساوي مجموع 0.1 و0.2 العدد 0.3 تمامًا في الحاسوب، وكيف تقارن الأعداد العشرية بهامش سماح في اللغتين."
permalink: /ar/code-lab/beginner/vectors-and-arrays/comparing-decimals/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-comparing-decimals
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المبتدئ</span>
      <span class="badge">المجموعة 1 · المتجهات والمصفوفات</span>
      <span class="badge">التمرين 1.3</span>
    </div>
    <h1>التمرين 1.3 — مقارنة الأعداد العشرية مقارنة آمنة</h1>
    <p><a href="/code-lab/beginner/vectors-and-arrays/comparing-decimals/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">يخزّن الحاسوب معظم الأعداد العشرية تخزينًا تقريبيًا. وقد لا تساوي القيمة التي تُطبع 0.3 العدد 0.3، فتفشل المقارنة التامة حتى حين تكون الرياضيات صحيحة.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="1 من 3" dir="ltr">★☆☆</span> · الزمن: 20 دقيقة · المتطلبات: التمرين 1.1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy</li>
      <li>الفاصلة العائمة</li>
      <li>هامش السماح</li>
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
  <li>تفسير لماذا لا تتحقق المساواة <code dir="ltr">0.1 + 0.2 == 0.3</code> في R ولا في Python؛</li>
  <li>مقارنة الأعداد العشرية بهامش سماح؛</li>
  <li>العثور على قيمة في شبكة من الأعداد العشرية من دون أن تفوتك.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">قبل أن تشغّل أي شيء: ماذا يعيد كل سطر؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>0.1 + 0.2 == 0.3
isTRUE(all.equal(0.1 + 0.2, 0.3))</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import math
print(0.1 + 0.2 == 0.3)
print(math.isclose(0.1 + 0.2, 0.3))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>تعطي اللغتان النتيجة نفسها، لأن كلتيهما تستعمل أعداد الفاصلة العائمة نفسها ذات 64 بتًا:</p>
<pre class="clab-output"><code>FALSE
TRUE</code></pre>
    <p>(تطبع R <code dir="ltr">[1] FALSE</code> و<code dir="ltr">[1] TRUE</code>، وتطبع Python <code dir="ltr">False</code> و<code dir="ltr">True</code>.) وإذا طُبع <code dir="ltr">0.1 + 0.2</code> بعدد 17 رقمًا معنويًا ظهر <code dir="ltr">0.30000000000000004</code>.</p>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>يخزّن الحاسوب الأعداد بالأساس 2. وكما أن <span dir="ltr" style="white-space:nowrap">1/3</span> ليس له تمثيل عشري منتهٍ، فإن 0.1 ليس له تمثيل ثنائي منتهٍ، فيُخزَّن أقرب عدد يمكن تمثيله. وقد تتراكم أخطاء التمثيل الصغيرة، فتختلف نتيجة الحساب عن القيمة «الحقيقية» في الرقم المعنوي 16 أو 17.</p>
<p>والحل أن نسأل هل العددان <em>متقاربان بما يكفي</em> بدلًا من التساوي التام. توفر R الدالة <code dir="ltr">all.equal()</code> (هامشها النسبي الافتراضي نحو <span dir="ltr" style="white-space:nowrap">1.5 × 10<sup>−8</sup></span>)؛ ضعها دائمًا داخل <code dir="ltr">isTRUE()</code> في جملة <code dir="ltr">if</code>، لأنها تعيد وصفًا نصيًا بدلًا من <code dir="ltr">FALSE</code> حين تختلف القيمتان. وتوفر Python الدالة <code dir="ltr">math.isclose()</code>، وللمصفوفات <code dir="ltr">np.isclose()</code>.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">ابحث عن 0.3 في شبكة</p>
  <p>كثيرًا ما تُستعمل في المحاكاة شبكة قيم من 0 إلى 1 بخطوة 0.1 (مثل شبكة من قيم الارتباط أو معلمات الضبط). جد موضع القيمة 0.3 في الشبكة. جرّب أولًا المقارنة التامة، ثم اكتب نسخة تعمل.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>grid &lt;- seq(0, 1, by = 0.1)
grid
which(grid == 0.3)

# Your version: ...</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import numpy as np
grid = np.linspace(0, 1, 11)
print(grid)
print(np.where(grid == 0.3)[0])

# Your version: ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>اطبع العنصر الرابع في الشبكة بكل أرقامه: <code dir="ltr">print(grid[4], digits = 17)</code> في R، و<code dir="ltr">repr(grid[3])</code> في Python.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>استبدل بعبارة «يساوي» عبارة «الفرق المطلق أصغر من عدد صغير جدًا»، أو استعمل <code dir="ltr">np.isclose()</code>.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>grid &lt;- seq(0, 1, by = 0.1)
which(grid == 0.3)                     # exact: finds nothing
print(grid[4], digits = 17)            # why
which(abs(grid - 0.3) &lt; 1e-9)          # with a tolerance</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>integer(0)
[1] 0.30000000000000004
[1] 4</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
grid = np.linspace(0, 1, 11)
print(np.where(grid == 0.3)[0])            # exact: finds nothing
print(repr(grid[3]))                       # why
print(np.where(np.isclose(grid, 0.3))[0])  # with a tolerance</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[]
np.float64(0.30000000000000004)
[3]</code></pre>
    </div>
  </div>
  <p>الموضع هو 4 في R و3 في Python: تبدأ R العد من 1، وتبدأ Python من 0. وهو العنصر نفسه.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
    <li>لم تجد المقارنة التامة شيئًا، ووجدت نسختك العنصر الرابع في الشبكة (الدليل 4 في R و3 في Python)؛</li>
    <li>استعملت مقارنتك هامش سماح، لا <code dir="ltr">==</code>.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">إخفاقات صامتة في المحاكاة والفحوص</p>
  <p>تُفسد المقارنة التامة للأعداد العشرية عمليات الترشيح (فاختيار الصفوف التي فيها <span dir="ltr" style="white-space:nowrap">ρ = 0.3</span> من نتائج محاكاة لا يعيد شيئًا)، والفحوص (كاحتمالات «يجب» أن يكون مجموعها 1)، واختبارات دوالك أنت. وتعمل الشيفرة، لكنها تعطي جوابًا فارغًا أو خاطئًا. وتمنع قاعدتان معظم هذه المشكلات: قارن الأعداد العشرية المحسوبة بهامش سماح، واستعمل حيث أمكن أدلة صحيحة للشبكة (القيمة الرابعة) بدلًا من القيم العشرية.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> تختلف هوامش السماح الافتراضية. تستعمل <code dir="ltr">all.equal()</code> هامشًا نسبيًا نحو <span dir="ltr" style="white-space:nowrap">1.5 × 10<sup>−8</sup></span>، وتستعمل <code dir="ltr">np.isclose()</code> القيمتين <code dir="ltr">rtol = 1e-5</code> و<code dir="ltr">atol = 1e-8</code>. جد عددين تعدّهما إحدى الدالتين متساويين ولا تعدّهما الأخرى كذلك.</li>
  <li><strong>R:</strong> شغّل <code dir="ltr">all.equal(1, 1.1)</code>. لماذا يجب وضعها داخل <code dir="ltr">isTRUE()</code> في <code dir="ltr">if ()</code>؟</li>
  <li><strong>Python:</strong> لماذا قد تكون <code dir="ltr">np.isclose(a, 0)</code> مضللة للأعداد الصغيرة جدًا؟ (انظر إلى <code dir="ltr">atol</code>.)</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">Goldberg, D. (1991). What every computer scientist should know about floating-point arithmetic. <em>ACM Computing Surveys</em>, 23(1), 5–48.</li>
  <li lang="en" dir="ltr">R FAQ 7.31: Why doesn't R think these numbers are equal? https://cran.r-project.org/doc/FAQ/R-FAQ.html</li>
  <li lang="en" dir="ltr">NumPy documentation. <em>numpy.isclose</em>. https://numpy.org/doc/stable/reference/generated/numpy.isclose.html</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/beginner/vectors-and-arrays/missing-values/">→ السابق: التمرين 1.2، القيم المفقودة</a>
    <a class="btn" href="/code-lab/beginner/data-types/factors-and-categories/" hreflang="en" lang="en" dir="ltr">Exercise 2.1: Factors and categories (English) →</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
