---
layout: default
title: "دالتك الأولى: ماذا تعيد؟ — مختبر البرمجة، التمرين 6.1"
seo_title: "تمرين 6.1 في R وPython: كتابة دالتك الأولى"
description: "تمرين للمبتدئين في R وPython: اكتب دالة للخطأ المعياري للمتوسط، وأعد نتيجتها، وعالج القيم المفقودة والعيّنات الأصغر من اللازم برسالة واضحة."
permalink: /ar/code-lab/beginner/functions-and-loops/first-function/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-first-function
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المبتدئ</span>
      <span class="badge">المجموعة 6 · الدوال والحلقات</span>
      <span class="badge">التمرين 6.1</span>
    </div>
    <h1>التمرين 6.1 — دالتك الأولى: ماذا تعيد؟</h1>
    <p><a href="/code-lab/beginner/functions-and-loops/first-function/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">تأخذ الدالة قيمًا وتعيد نتيجة واحدة. تعيد R القيمة الأخيرة من تلقاء نفسها، ولا تعيد Python شيئًا ما لم تطلب ذلك.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="1 من 3" dir="ltr">★☆☆</span> · الزمن: 20 دقيقة · المتطلبات: التمرينان 1.2 و4.1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy</li>
      <li>الدوال</li>
      <li>القيم المُعادة</li>
      <li>القيم المفقودة</li>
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
  <li>كتابة دالة ذات وسيط واحد في اللغتين؛</li>
  <li>توقّع ما تعيده الدالة؛</li>
  <li>جعل الدالة تتوقف برسالة واضحة حين لا يكون للمدخلات معنى.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">قبل أن تشغّل أي شيء: ماذا يعيد كل سطر؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>half_range &lt;- function(x) {
  (max(x) - min(x)) / 2
}
half_range(c(4, 8, 6, 2, 10))</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np

def half_range(x):
    (np.max(x) - np.min(x)) / 2

print(half_range([4, 8, 6, 2, 10]))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>تعيد <strong>R</strong> قيمة التعبير الأخير:</p>
<pre class="clab-output"><code>[1] 4</code></pre>
    <p>تحسب <strong>Python</strong> القيمة 4 ثم تهملها. فالدالة التي لا تحوي <code dir="ltr">return</code> تعطي <code dir="ltr">None</code>:</p>
<pre class="clab-output"><code>None</code></pre>
    <p>لا تُظهر Python أي خطأ. ويظهر الخطأ لاحقًا حين تجري حسابًا على <code dir="ltr">None</code>.</p>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>الدالة اسم لعملية حسابية تحتاج إليها أكثر من مرة. والأسماء التي بين القوسين هي <strong>وسائطها</strong>، والقيمة التي تعطيها هي <strong>القيمة المُعادة</strong>.</p>
<p>في R يُعاد التعبير الأخير، ولا نحتاج إلى <code dir="ltr">return()</code> إلا للخروج من الدالة مبكرًا. أما في Python فيجب أن تكتب <code dir="ltr">return</code>. والطباعة ليست إعادة: فالدالة التي تطبع نتيجتها فقط لا يمكن استعمالها في حساب لاحق.</p>
<p>والدالة الجيدة تفحص مدخلاتها أيضًا. وتنهي <code dir="ltr">stop()</code> في R و<code dir="ltr">raise ValueError()</code> في Python الدالة برسالة تختارها أنت.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">الخطأ المعياري للمتوسط</p>
  <p>اكتب دالة <code dir="ltr">se_mean(x)</code> تحذف القيم المفقودة وتعيد <span dir="ltr" style="white-space:nowrap">s/√n</span>، حيث <span dir="ltr" style="white-space:nowrap">s</span> الانحراف المعياري للعيّنة و<span dir="ltr" style="white-space:nowrap">n</span> عدد القيم الباقية. وإذا بقيت أقل من قيمتين فيجب أن تتوقف الدالة برسالة.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>x &lt;- c(4, 8, 6, NA, 2, 10)

# Your code: ...</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import numpy as np
x = np.array([4, 8, 6, np.nan, 2, 10])

# Your code: ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>احذف القيم المفقودة أولًا: <code dir="ltr">x[!is.na(x)]</code> في R، و<code dir="ltr">x[~np.isnan(x)]</code> في NumPy. واحسب <span dir="ltr" style="white-space:nowrap">n</span> بعد هذه الخطوة.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>NumPy: تحتاج <code dir="ltr">np.std()</code> إلى <code dir="ltr">ddof=1</code> لحساب الانحراف المعياري للعيّنة (التمرين 4.1).</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>se_mean &lt;- function(x) {
  x &lt;- x[!is.na(x)]
  if (length(x) &lt; 2) stop("need at least two values")
  sd(x) / sqrt(length(x))
}

se_mean(c(4, 8, 6, NA, 2, 10))
se_mean(c(4, NA))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 1.414214
Error in se_mean(c(4, NA)) : need at least two values</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np

def se_mean(x):
    x = np.asarray(x, dtype=float)
    x = x[~np.isnan(x)]
    if len(x) &lt; 2:
        raise ValueError("need at least two values")
    return np.std(x, ddof=1) / np.sqrt(len(x))

print(se_mean([4, 8, 6, np.nan, 2, 10]))
print(se_mean([4, np.nan]))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>1.4142135623730951
ValueError: need at least two values</code></pre>
    </div>
  </div>
  <p>للقيم الخمس <span dir="ltr" style="white-space:nowrap">4, 8, 6, 2, 10</span> متوسط يساوي 6 وتباين <span dir="ltr" style="white-space:nowrap">40/4 = 10</span>. والخطأ المعياري <span dir="ltr" style="white-space:nowrap">√(10/5) = √2 ≈ 1.414</span>. ويُظهر السطر الأخير في كل برنامج رسالة الخطأ عن قصد.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
  <li>أعطت <code dir="ltr">se_mean()</code> القيمة 1.414214 في هذا المثال، وهي الجذر التربيعي للعدد 2؛</li>
  <li>توقفت الدالة برسالتك عند قيمة واحدة ولم تُعد <code dir="ltr">NA</code> أو <code dir="ltr">nan</code>؛</li>
  <li>استطعت أن تخزّن النتيجة وتحسب بها، مثل <code dir="ltr">2 * se_mean(x)</code>.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">عدد القيم الباقية</p>
  <p>من الأخطاء الشائعة أن تُحذف القيم المفقودة عند حساب الانحراف المعياري، ثم يُقسم على الجذر التربيعي للطول الأصلي. ومعنى ذلك هنا <span dir="ltr" style="white-space:nowrap">√6</span> لا <span dir="ltr" style="white-space:nowrap">√5</span>، وأن يكون الخطأ المعياري 1.291 لا 1.414: أصغر مما ينبغي ومن دون أي تنبيه. أما داخل دالة واحدة مختبَرة فلا يمكن أن يقع هذا الخطأ إلا مرة واحدة.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> أضف وسيطًا ثانيًا <code dir="ltr">level</code> قيمته الافتراضية 0.95، وأعد فترة ثقة للمتوسط بتوزيع <span dir="ltr" style="white-space:nowrap">t</span>. وينبغي أن تحصل في هذا المثال على نحو 2.07 و9.93.</li>
  <li><strong>Python:</strong> احذف الكلمة <code dir="ltr">return</code> وشغّل <code dir="ltr">2 * se_mean(x)</code>. واقرأ رسالة الخطأ.</li>
  <li><strong>R:</strong> ضع <code dir="ltr">print()</code> حول التعبير الأخير. ماذا يتغير حين تكتب <code dir="ltr">s &lt;- se_mean(x)</code>؟</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?"function"</code> and <code dir="ltr">?stop</code>.</li>
  <li lang="en" dir="ltr">Python documentation. <em>Defining Functions</em>. https://docs.python.org/3/tutorial/controlflow.html#defining-functions</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/beginner/first-plots/bar-chart-order/">→ السابق: التمرين 5.3، ترتيب مخطط الأعمدة</a>
    <a class="btn" href="/ar/code-lab/beginner/functions-and-loops/loops-and-empty-input/">التالي: التمرين 6.2، الحلقات والمدخلات الفارغة ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
