---
layout: default
title: "حلقات تفشل مع المدخلات الفارغة: 1:length(x) — مختبر البرمجة، التمرين 6.2"
seo_title: "تمرين 6.2 في R وPython: الحلقات والمدخلات الفارغة"
description: "تمرين للمبتدئين في R وPython: يعدّ 1:length(x) القيمتين 1 ثم 0 حين يكون x فارغًا. استعمل seq_along() في R، واكتب المتوسط الجاري بحلقة في اللغتين."
permalink: /ar/code-lab/beginner/functions-and-loops/loops-and-empty-input/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-loops-and-empty-input
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المبتدئ</span>
      <span class="badge">المجموعة 6 · الدوال والحلقات</span>
      <span class="badge">التمرين 6.2</span>
    </div>
    <h1>التمرين 6.2 — حلقات تفشل مع المدخلات الفارغة: <span dir="ltr" style="white-space:nowrap">1:length(x)</span></h1>
    <p><a href="/code-lab/beginner/functions-and-loops/loops-and-empty-input/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">تعمل الحلقة على <code dir="ltr">1:length(x)</code> في كل مثال، إلى أن تصادف مجموعة فارغة في بياناتك. عندها تدور مرتين وتقرأ قيمًا غير موجودة.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="2 من 3" dir="ltr">★★☆</span> · الزمن: 25 دقيقة · المتطلبات: التمرين 6.1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy</li>
      <li>حلقات for</li>
      <li>المتجهات الفارغة</li>
      <li>المتوسط الجاري</li>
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
  <li>كتابة حلقة <code dir="ltr">for</code> تخزّن نتيجة واحدة في كل خطوة؛</li>
  <li>شرح لماذا لا يكون <code dir="ltr">1:length(x)</code> آمنًا في R؛</li>
  <li>اختبار دالة بمدخل فارغ.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">قبل أن تشغّل أي شيء: ماذا يعيد كل سطر؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>x &lt;- c()
for (i in 1:length(x)) print(i)
for (i in seq_along(x)) print(i)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>x = []
for i in range(len(x)):
    print(i)
print("done")</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p><strong>R:</strong> الطول 0، ويعدّ <code dir="ltr">1:0</code> تنازليًا: 1 ثم 0. فتدور الحلقة الأولى مرتين، ولا تدور الحلقة الثانية أبدًا:</p>
<pre class="clab-output"><code>[1] 1
[1] 0</code></pre>
    <p><strong>Python:</strong> المدى <code dir="ltr">range(0)</code> فارغ، فلا تدور الحلقة:</p>
<pre class="clab-output"><code>done</code></pre>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>تكرر الحلقة الأسطر نفسها لكل عنصر. وللاحتفاظ بالنتائج أنشئ متجهًا بالطول المناسب <strong>قبل</strong> الحلقة، ثم املأ موضعًا واحدًا في كل خطوة.</p>
<p>في R يعدّ <code dir="ltr">a:b</code> تصاعديًا أو تنازليًا بحسب ما يوصل من <span dir="ltr" style="white-space:nowrap">a</span> إلى <span dir="ltr" style="white-space:nowrap">b</span>. ولذلك يكون <code dir="ltr">1:length(x)</code> خاطئًا حين يكون <span dir="ltr" style="white-space:nowrap">x</span> فارغًا. أما <code dir="ltr">seq_along(x)</code> فيعطي مواضع عناصر <span dir="ltr" style="white-space:nowrap">x</span>، ولا يعطي شيئًا حين يكون فارغًا.</p>
<p>تعدّ R المواضع من 1، وتعدّها Python من 0. وفي Python يحوي <code dir="ltr">x[:i + 1]</code> أول <span dir="ltr" style="white-space:nowrap">i + 1</span> من العناصر.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">المتوسط الجاري</p>
  <p>اكتب دالة <code dir="ltr">running_mean(x)</code> تعيد لكل موضع <span dir="ltr" style="white-space:nowrap">i</span> متوسط أول <span dir="ltr" style="white-space:nowrap">i</span> من القيم. استعمل حلقة. ومع المدخل الفارغ يجب أن تعيد متجهًا فارغًا.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>x &lt;- c(2, 4, 9, 1)

# Your code: ...</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import numpy as np
x = [2, 4, 9, 1]

# Your code: ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>احتفظ بمجموع جارٍ. في الخطوة <span dir="ltr" style="white-space:nowrap">i</span> أضف <code dir="ltr">x[i]</code> واقسم على عدد القيم حتى الآن.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>أنشئ النتيجة أولًا: <code dir="ltr">numeric(length(x))</code> في R، و<code dir="ltr">np.empty(len(x))</code> في NumPy.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 3</summary>
  <p>Python: تعطي <code dir="ltr">enumerate(x)</code> الموضع والقيمة معًا. وعدد القيم حتى الآن هو <code dir="ltr">i + 1</code>.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>running_mean &lt;- function(x) {
  out &lt;- numeric(length(x))
  total &lt;- 0
  for (i in seq_along(x)) {
    total &lt;- total + x[i]
    out[i] &lt;- total / i
  }
  out
}

running_mean(c(2, 4, 9, 1))
running_mean(numeric(0))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 2 3 5 4
numeric(0)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np

def running_mean(x):
    out = np.empty(len(x))
    total = 0.0
    for i, value in enumerate(x):
        total += value
        out[i] = total / (i + 1)
    return out

print(running_mean([2, 4, 9, 1]))
print(running_mean([]))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[2. 3. 5. 4.]
[]</code></pre>
    </div>
  </div>
  <p>المجاميع هي 2 و6 و15 و16. وبقسمتها على 1 و2 و3 و4 نحصل على 2 و3 و5 و4.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
  <li>كانت نتيجة <span dir="ltr" style="white-space:nowrap">2, 4, 9, 1</span> هي <span dir="ltr" style="white-space:nowrap">2, 3, 5, 4</span>؛</li>
  <li>كانت القيمة الأخيرة تساوي <code dir="ltr">mean(x)</code>؛</li>
  <li>أعطى المدخل الفارغ نتيجة فارغة من دون خطأ.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">المجموعات الفارغة شائعة</p>
  <p>تظهر المدخلات الفارغة حين ترشّح البيانات بحسب المجموعة: عيادة بلا نساء، أو شهر بلا مبيعات. ومع <code dir="ltr">1:length(x)</code> تقرأ الحلقة عندئذ <code dir="ltr">x[1]</code>، وهو <code dir="ltr">NA</code> في متجه عددي فارغ، فتدخل قيمة مفقودة إلى النتائج من دون خطأ. فاختبر كل دالة بمدخل فارغ وبقيمة واحدة.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> ضع مكان الحلقة سطرًا واحدًا: <code dir="ltr">cumsum(x) / seq_along(x)</code> في R، و<code dir="ltr">np.cumsum(x) / np.arange(1, len(x) + 1)</code> في NumPy. وتحقق من تطابق النتائج.</li>
  <li><strong>R:</strong> اكتب الدالة باستعمال <code dir="ltr">1:length(x)</code> واستدعها مع <code dir="ltr">numeric(0)</code>. ماذا تحصل؟</li>
  <li><strong>كلتاهما:</strong> طبّق الدالة على 1,000 رمية نقد محاكاة وارسم النتيجة. ويشرح درس <a href="/ar/probability/lln-clt/law-of-large-numbers/">قانون الأعداد الكبيرة</a> هذا الرسم.</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?seq_along</code> and <code dir="ltr">?Colon</code>.</li>
  <li lang="en" dir="ltr">Python documentation. <em>The range() Function</em>. https://docs.python.org/3/tutorial/controlflow.html#the-range-function</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/beginner/functions-and-loops/first-function/">→ السابق: التمرين 6.1، دالتك الأولى</a>
    <a class="btn" href="/ar/code-lab/beginner/functions-and-loops/loop-or-vectorised/">التالي: التمرين 6.3، حلقة أم شيفرة متجهية ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
