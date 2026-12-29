---
layout: default
title: "حلقة أم شيفرة متجهية: if تحتاج إلى قيمة واحدة — مختبر البرمجة، التمرين 6.3"
seo_title: "تمرين 6.3 في R وPython: حلقة أم شيفرة متجهية"
description: "تمرين للمبتدئين في R وPython: تقبل if قيمة منطقية واحدة لا متجهًا كاملًا. ضع ifelse() أو np.where() مكان الحلقة، وتحقق من اتفاق النسختين."
permalink: /ar/code-lab/beginner/functions-and-loops/loop-or-vectorised/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-loop-or-vectorised
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المبتدئ</span>
      <span class="badge">المجموعة 6 · الدوال والحلقات</span>
      <span class="badge">التمرين 6.3</span>
    </div>
    <h1>التمرين 6.3 — حلقة أم شيفرة متجهية: <span dir="ltr" style="white-space:nowrap">if</span> تحتاج إلى قيمة واحدة</h1>
    <p><a href="/code-lab/beginner/functions-and-loops/loop-or-vectorised/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">تسأل <code dir="ltr">if</code> سؤالًا واحدًا، ويسأل عمود البيانات ألف سؤال. ستكتب هنا القاعدة نفسها مرتين، مرة بحلقة ومرة في سطر واحد، وتتحقق من اتفاق النتيجتين.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="2 من 3" dir="ltr">★★☆</span> · الزمن: 25 دقيقة · المتطلبات: التمرينان 2.3 و6.2</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy</li>
      <li>if</li>
      <li>ifelse</li>
      <li>np.where</li>
      <li>الاختبار</li>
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
  <li>شرح لماذا تفشل <code dir="ltr">if</code> مع متجه فيه عدة قيم؛</li>
  <li>تطبيق قاعدة على متجه كامل بالدالة <code dir="ltr">ifelse()</code> أو <code dir="ltr">np.where()</code>؛</li>
  <li>استعمال نسخة من الحساب لاختبار نسخة أخرى.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">قبل أن تشغّل أي شيء: ماذا يعيد كل سطر؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>x &lt;- c(3, -1, 4)
if (x &gt; 0) "positive"
ifelse(x &gt; 0, "positive", "not positive")</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
x = np.array([3, -1, 4])
print(np.where(x &gt; 0, "positive", "not positive"))
if x &gt; 0:
    print("positive")</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>تتوقف <strong>R</strong> (الإصدار 4.2 أو أحدث) عند <code dir="ltr">if</code> لأن في الشرط ثلاث قيم. أما <code dir="ltr">ifelse()</code> فتجيب عن كل عنصر:</p>
<pre class="clab-output"><code>Error in if (x &gt; 0) "positive" : the condition has length &gt; 1
[1] "positive"     "not positive" "positive"    </code></pre>
    <p><strong>Python:</strong> تجيب <code dir="ltr">np.where()</code> عن كل عنصر، وتتوقف <code dir="ltr">if</code> بخطأ:</p>
<pre class="clab-output"><code>['positive' 'not positive' 'positive']
ValueError: The truth value of an array with more than one element is ambiguous. Use a.any() or a.all()</code></pre>
    <p>قبل الإصدار 4.2 كانت R تستعمل القيمة الأولى من الشرط وتكتفي بتحذير.</p>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>الشيفرة <strong>المتجهية</strong> تطبّق عملية واحدة على متجه كامل: يقارن <code dir="ltr">x &gt; 0</code> كل عنصر. أما <code dir="ltr">if</code> فمختلفة، إذ تقرر أي الأسطر يُنفَّذ بعد ذلك، ولهذا تحتاج إلى قيمة واحدة: <span dir="ltr" style="white-space:nowrap">TRUE</span> أو <span dir="ltr" style="white-space:nowrap">FALSE</span>.</p>
<p>داخل الحلقة تعالج عنصرًا واحدًا في كل مرة، و<code dir="ltr">if</code> صحيحة هناك. أما مع متجه كامل فاستعمل <code dir="ltr">ifelse(test, yes, no)</code> في R أو <code dir="ltr">np.where(test, yes, no)</code> في NumPy.</p>
<p>الشيفرة المتجهية أقصر، وأسرع عادة مع البيانات الكبيرة. والحلقة أسهل قراءة حين تعتمد كل خطوة على سابقتها. وصحة الشيفرة تأتي أولًا في الحالتين.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">أوزان هوبر</p>
  <p>تعطي الطرائق الحصينة وزنًا أقل للبواقي الكبيرة. ووزن هوبر للبقية <span dir="ltr" style="white-space:nowrap">r</span> هو 1 إذا كان <span dir="ltr" style="white-space:nowrap">|r| ≤ k</span>، وهو <span dir="ltr" style="white-space:nowrap">k/|r|</span> فيما عدا ذلك، مع <span dir="ltr" style="white-space:nowrap">k = 1.345</span>. اكتب القاعدة مرتين: <code dir="ltr">w_loop(r)</code> بحلقة و<code dir="ltr">if</code>، و<code dir="ltr">w_vec(r)</code> من دون حلقة. ثم تحقق من اتفاقهما.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>r &lt;- c(0.5, -1, 2.69, -5.38, 0)
k &lt;- 1.345

# Your code: ...</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import numpy as np
r = np.array([0.5, -1, 2.69, -5.38, 0])
k = 1.345

# Your code: ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>مقدار البقية هو <code dir="ltr">abs(r)</code> في اللغتين.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>تحسب <code dir="ltr">np.where()</code> الإجابتين لكل عنصر، فتُحسب <span dir="ltr" style="white-space:nowrap">k/|r|</span> أيضًا عندما يكون <span dir="ltr" style="white-space:nowrap">r = 0</span>. استعمل <code dir="ltr">k / np.maximum(np.abs(r), k)</code>، فهي لا تقسم على صفر أبدًا، وتعطي الأوزان نفسها في خطوة واحدة.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 3</summary>
  <p>قارن الأعداد العشرية بالدالة <code dir="ltr">all.equal()</code> أو <code dir="ltr">np.allclose()</code>، لا بـ <code dir="ltr">==</code> (التمرين 1.3).</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>r &lt;- c(0.5, -1, 2.69, -5.38, 0)

w_loop &lt;- function(r, k = 1.345) {
  w &lt;- numeric(length(r))
  for (i in seq_along(r)) {
    if (abs(r[i]) &lt;= k) w[i] &lt;- 1 else w[i] &lt;- k / abs(r[i])
  }
  w
}
w_vec &lt;- function(r, k = 1.345) ifelse(abs(r) &lt;= k, 1, k / abs(r))

w_loop(r)
w_vec(r)
all.equal(w_loop(r), w_vec(r))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 1.00 1.00 0.50 0.25 1.00
[1] 1.00 1.00 0.50 0.25 1.00
[1] TRUE</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
r = np.array([0.5, -1, 2.69, -5.38, 0])

def w_loop(r, k=1.345):
    w = np.empty(len(r))
    for i, value in enumerate(r):
        if abs(value) &lt;= k:
            w[i] = 1
        else:
            w[i] = k / abs(value)
    return w

def w_vec(r, k=1.345):
    return k / np.maximum(np.abs(r), k)

print(w_loop(r))
print(w_vec(r))
print(np.allclose(w_loop(r), w_vec(r)))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1.   1.   0.5  0.25 1.  ]
[1.   1.   0.5  0.25 1.  ]
True</code></pre>
    </div>
  </div>
  <p>البقية 2.69 ضعف <span dir="ltr" style="white-space:nowrap">k</span>، فوزنها <span dir="ltr" style="white-space:nowrap">1/2</span>. والبقية <span dir="ltr" style="white-space:nowrap">−5.38</span> مقدارها أربعة أمثال <span dir="ltr" style="white-space:nowrap">k</span>، فوزنها <span dir="ltr" style="white-space:nowrap">1/4</span>. ومقادير البواقي الأخرى كلها لا تتجاوز <span dir="ltr" style="white-space:nowrap">k</span>، فيبقى وزنها 1.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
  <li>أعطت النسختان الأوزان <span dir="ltr" style="white-space:nowrap">1, 1, 0.5, 0.25, 1</span>؛</li>
  <li>أعطت المقارنة <code dir="ltr">TRUE</code> أو <code dir="ltr">True</code>؛</li>
  <li>أعطت البقية المساوية 0 الوزن 1 من دون تحذير.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">نسختان تختبر إحداهما الأخرى</p>
  <p>يسهل أن تخطئ في سطر متجهي قصير من دون أن تنتبه. والحلقة البسيطة البطيئة التي تتبع التعريف مرجع جيد: فإذا اتفقت النسختان على مدخلات كثيرة، منها 0 والقيم السالبة، أمكنك الوثوق بالسريعة. وتفيد الفكرة نفسها في فحص شيفرة كتبها غيرك أو كتبتها أداة ذكاء اصطناعي.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> قارن النسختين على 10,000 بقية محاكاة.</li>
  <li><strong>R:</strong> النسخة الثالثة هي <code dir="ltr">pmin(1, k / abs(r))</code>. ماذا تعطي عندما يكون <span dir="ltr" style="white-space:nowrap">r = 0</span>، ولماذا تكون النتيجة صحيحة؟</li>
  <li><strong>كلتاهما:</strong> أضف قيمة مفقودة إلى <span dir="ltr" style="white-space:nowrap">r</span>. أي النسخ تعيد وزنًا مفقودًا، وأيها تتوقف؟</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?ifelse</code> and <code dir="ltr">?Control</code>. R News, version 4.2.0: <code dir="ltr">if()</code> with a condition of length greater than one is an error.</li>
  <li lang="en" dir="ltr">NumPy documentation. <em>numpy.where</em>. https://numpy.org/doc/stable/reference/generated/numpy.where.html</li>
  <li lang="en" dir="ltr">Huber PJ (1964). Robust estimation of a location parameter. <em>The Annals of Mathematical Statistics</em> 35(1), 73–101.</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/beginner/functions-and-loops/loops-and-empty-input/">→ السابق: التمرين 6.2، الحلقات والمدخلات الفارغة</a>
    <a class="btn" href="/code-lab/intermediate/simulation/random-seeds/" hreflang="en" lang="en" dir="ltr">Exercise 7.1: Random seeds (English) →</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
