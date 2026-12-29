---
layout: default
title: "هل يمكن أن يفشل اختبارك؟ الإجابات المعروفة — مختبر البرمجة، التمرين 8.1"
seo_title: "تمرين 8.1 في R وPython: الاختبار بإجابات معروفة"
description: "تمرين متوسط في R وPython: اختبر دالة للتباين بإجابات تحسبها يدويًا، واعرف لماذا لا يثبت الاختبار الذي لا يمكن أن يفشل أي شيء."
permalink: /ar/code-lab/intermediate/testing/known-answers/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-known-answers
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المتوسط</span>
      <span class="badge">المجموعة 8 · اختبار الدوال</span>
      <span class="badge">التمرين 8.1</span>
    </div>
    <h1>التمرين 8.1 — هل يمكن أن يفشل اختبارك؟ الإجابات المعروفة</h1>
    <p><a href="/code-lab/intermediate/testing/known-answers/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">يقارن الاختبار دالة بإجابة تعرفها مسبقًا. ولا يفيد إلا إذا كانت الدالة الخاطئة ستفشل فيه.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="2 من 3" dir="ltr">★★☆</span> · الزمن: 30 دقيقة · المتطلبات: التمارين 1.3 و4.1 و6.1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy</li>
      <li>الاختبار</li>
      <li>الإجابات المعروفة</li>
      <li>تباين العيّنة</li>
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
  <li>اختيار حالات اختبار تستطيع حساب إجاباتها يدويًا؛</li>
  <li>مقارنة النتائج العشرية بهامش سماح؛</li>
  <li>التحقق من أن الاختبار يرفض فعلًا دالة خاطئة.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">ينبغي أن تعيد هذه الدالة تباين العيّنة بالقاسم <span dir="ltr" style="white-space:nowrap">n − 1</span>. وقد اختُبرت بثلاث قيم متساوية. هل ينجح الاختبار؟ وهل الدالة صحيحة؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>my_var &lt;- function(x) mean((x - mean(x))^2)

my_var(c(5, 5, 5)) == 0</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np

def my_var(x):
    x = np.asarray(x, dtype=float)
    return float(np.mean((x - x.mean())**2))

print(my_var([5, 5, 5]) == 0)</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>ينجح الاختبار والدالة خاطئة: فهي تقسم على n. وحين تتساوى القيم يكون مجموع المربعات 0، وقسمة 0 على أي عدد تعطي 0. فلا يستطيع هذا الاختبار التمييز بين القاسمين.</p>
    <p><strong>R:</strong></p>
<pre class="clab-output"><code>[1] TRUE</code></pre>
    <p><strong>Python:</strong></p>
<pre class="clab-output"><code>True</code></pre>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p><strong>الإجابة المعروفة</strong> نتيجة تستطيع الوصول إليها من دون الدالة: يدويًا، أو من كتاب، أو من النظرية. اختر بيانات صغيرة. للقيمتين 1 و3 يكون المتوسط 2، ومربعا الانحرافين 1 و1، وتباين العيّنة <span dir="ltr" style="white-space:nowrap">2/1 = 2</span>.</p>
<p>ونادرًا ما تكفي حالة واحدة. فكّر في الأخطاء المحتملة، وأضف حالة يفشل فيها كل خطأ منها. ثم جرّب الاختبارات على دالة تعرف أنها خاطئة. فإذا نجحت كلها فالاختبارات أضعف من اللازم.</p>
<p>قارن الأعداد العشرية بهامش سماح لا بـ <code dir="ltr">==</code> (<a href="/ar/code-lab/beginner/vectors-and-arrays/comparing-decimals/">التمرين 1.3</a>). استعمل <code dir="ltr">isTRUE(all.equal(a, b))</code> في R، و<code dir="ltr">math.isclose(a, b)</code> في Python. وحين تكون القيمة المتوقعة 0 تحتاج <code dir="ltr">math.isclose()</code> أيضًا إلى <code dir="ltr">abs_tol</code>.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">أربعة اختبارات ودالتان</p>
  <p>اكتب <code dir="ltr">check_var(f)</code> التي تطبق أربعة اختبارات على دالة تباين <code dir="ltr">f</code> وتعيد <code dir="ltr">TRUE</code> أو <code dir="ltr">FALSE</code> لكل اختبار: ثلاث قيم متساوية (0)، والقيمتان 1 و3 (2)، والقيم <span dir="ltr" style="white-space:nowrap">2, 4, 4, 4, 5, 5, 7, 9</span> (<span dir="ltr" style="white-space:nowrap">32/7</span>)، والقيمتان 1001 و1003 (2). وطبّقها على دالة تقسم على n وأخرى تقسم على <span dir="ltr" style="white-space:nowrap">n − 1</span>.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>wrong &lt;- function(x) mean((x - mean(x))^2)
right &lt;- function(x) sum((x - mean(x))^2) / (length(x) - 1)

# Your code: check_var &lt;- function(f) { ... }</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import math
import numpy as np

# Your code: def check_var(f): ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>في اللغتين يمكن تمرير دالة وسيطًا: فداخل <code dir="ltr">check_var</code> تكتب ببساطة <code dir="ltr">f(...)</code>.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>أعطِ النتائج أسماء: <code dir="ltr">c(constant = ..., two = ...)</code> في R، وقاموسًا في Python. وعندئذ ترى أي اختبار فشل.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 3</summary>
  <p>لا تفعل <code dir="ltr">stopifnot()</code> في R و<code dir="ltr">assert</code> في Python شيئًا حين يكون كل شيء سليمًا، وتوقفان البرنامج في غير ذلك.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>check_var &lt;- function(f) {
  close &lt;- function(a, b) isTRUE(all.equal(a, b))
  c(constant = close(f(c(5, 5, 5)), 0),
    two      = close(f(c(1, 3)), 2),
    eight    = close(f(c(2, 4, 4, 4, 5, 5, 7, 9)), 32 / 7),
    shifted  = close(f(c(1001, 1003)), 2))
}

wrong &lt;- function(x) mean((x - mean(x))^2)
right &lt;- function(x) sum((x - mean(x))^2) / (length(x) - 1)

check_var(wrong)
check_var(right)
stopifnot(all(check_var(right)))   # silent when every test passes</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>constant      two    eight  shifted
    TRUE    FALSE    FALSE    FALSE
constant      two    eight  shifted
    TRUE     TRUE     TRUE     TRUE</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import math
import numpy as np

def check_var(f):
    close = lambda a, b: math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12)
    return {"constant": close(f([5, 5, 5]), 0),
            "two": close(f([1, 3]), 2),
            "eight": close(f([2, 4, 4, 4, 5, 5, 7, 9]), 32 / 7),
            "shifted": close(f([1001, 1003]), 2)}

def wrong(x):
    x = np.asarray(x, dtype=float)
    return float(np.mean((x - x.mean())**2))

def right(x):
    x = np.asarray(x, dtype=float)
    return float(np.sum((x - x.mean())**2) / (len(x) - 1))

print(check_var(wrong))
print(check_var(right))
assert all(check_var(right).values())   # silent when every test passes</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>{'constant': True, 'two': False, 'eight': False, 'shifted': False}
{'constant': True, 'two': True, 'eight': True, 'shifted': True}</code></pre>
    </div>
  </div>
  <p>تكشف ثلاثة من الاختبارات الأربعة القاسم الخاطئ. وتضيف الحالة الأخيرة 1000 إلى القيمتين 1 و3. ولا يتغير التباين حين تتحرك كل القيم بالمقدار نفسه، فتبقى الإجابة 2.</p>
  <p>تتجاهل Python العبارة <code dir="ltr">assert</code> حين تُشغَّل بالخيار <code dir="ltr">-O</code>. فاستعملها للاختبارات، لا لفحص مدخلات المستخدمين.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
  <li>نجحت الدالة ذات القاسم n في اختبار القيم المتساوية فقط؛</li>
  <li>نجحت الدالة ذات القاسم <span dir="ltr" style="white-space:nowrap">n − 1</span> في الاختبارات الأربعة؛</li>
  <li>استعملت مقارناتك هامش سماح.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">نجاح الاختبارات ليس برهانًا</p>
  <p>كثيرًا ما تأتي شيفرة زميل أو أداة ذكاء اصطناعي مع اختبارات ناجحة. فاسأل ما الذي يكشفه كل اختبار. غيّر سطرًا واحدًا من الدالة عمدًا، كالقاسم مثلًا، وشغّل الاختبارات مرة أخرى. فإذا لم يفشل شيء فالاختبارات لا تحميك.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> ماذا ينبغي أن يعيد تباين العيّنة لقيمة واحدة؟ أضف هذه الحالة، واختر بين قيمة مفقودة وخطأ.</li>
  <li><strong>R:</strong> تنظّم حزمة testthat الاختبارات في ملفات. <strong>Python:</strong> تفعل pytest الشيء نفسه.</li>
  <li><strong>كلتاهما:</strong> اكتب ثلاثة اختبارات بإجابات معروفة للوسيط. أي خطأ لن تكشفه أبدًا بيانات عدد قيمها فردي؟</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?all.equal</code> and <code dir="ltr">?stopifnot</code>.</li>
  <li lang="en" dir="ltr">Python documentation. <em>math.isclose</em>. https://docs.python.org/3/library/math.html#math.isclose</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/intermediate/simulation/monte-carlo-error/">→ السابق: التمرين 7.3، خطأ مونت كارلو</a>
    <a class="btn" href="/ar/code-lab/intermediate/testing/edge-cases/">التالي: التمرين 8.2، الحالات الحدّية ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
