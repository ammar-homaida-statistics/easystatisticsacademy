---
layout: default
title: "البذور العشوائية: نتائج قابلة للإعادة لا مكررة — مختبر البرمجة، التمرين 7.1"
seo_title: "تمرين 7.1 في R وPython: البذور العشوائية"
description: "تمرين متوسط في R وPython: البذرة داخل الحلقة تكرر العيّنة نفسها. ضع البذرة مرة واحدة، واكتب محاكاة يستطيع غيرك إعادة إنتاجها."
permalink: /ar/code-lab/intermediate/simulation/random-seeds/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-random-seeds
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المتوسط</span>
      <span class="badge">المجموعة 7 · المحاكاة</span>
      <span class="badge">التمرين 7.1</span>
    </div>
    <h1>التمرين 7.1 — البذور العشوائية: نتائج قابلة للإعادة لا مكررة</h1>
    <p><a href="/code-lab/intermediate/simulation/random-seeds/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">تجعل البذرة المحاكاة قابلة لإعادة الإنتاج. لكنها إذا وُضعت في المكان الخطأ جعلت كل التكرارات متطابقة، فتصبح ألف عيّنة عيّنة واحدة.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="2 من 3" dir="ltr">★★☆</span> · الزمن: 25 دقيقة · المتطلبات: التمرين 6.1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy</li>
      <li>البذور العشوائية</li>
      <li>التكرار</li>
      <li>قابلية إعادة الإنتاج</li>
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
  <li>ضبط بذرة تجعل المحاكاة تعطي النتيجة نفسها كل مرة؛</li>
  <li>تفسير سبب وضع البذرة خارج الحلقة؛</li>
  <li>كتابة دالة محاكاة لا تضبط البذرة بنفسها.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">قبل أن تشغّل أي شيء: هل المتوسطات الثلاثة المطبوعة متساوية أم مختلفة؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>for (i in 1:3) {
  set.seed(1)
  print(round(mean(rnorm(5)), 3))
}</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np

for i in range(3):
    rng = np.random.default_rng(1)
    print(round(rng.normal(size=5).mean(), 3))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>متساوية. تُضبط البذرة من جديد في بداية كل خطوة، فتسحب كل خطوة الأعداد الخمسة نفسها.</p>
    <p><strong>R:</strong></p>
<pre class="clab-output"><code>[1] 0.129
[1] 0.129
[1] 0.129</code></pre>
    <p><strong>Python:</strong></p>
<pre class="clab-output"><code>0.22
0.22
0.22</code></pre>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>ينتج مولّد الأعداد العشوائية متتابعة ثابتة من الأعداد. وتحدد البذرة أين تبدأ المتتابعة. والبذرة نفسها تعطي المتتابعة نفسها، وكل سحب يتقدم خطوة واحدة.</p>
<p>ولذلك تُضبط البذرة <strong>مرة واحدة</strong> قبل المحاكاة. وعندئذ تستعمل التكرارات أجزاء مختلفة من المتتابعة، ويمكن مع ذلك إعادة المحاكاة كلها كما هي تمامًا.</p>
<p>تحتفظ R بمولّد واحد للجلسة كلها، وتعيد <code dir="ltr">set.seed()</code> ضبطه. وفي NumPy تنشئ مولّدًا بـ <code dir="ltr">default_rng(seed)</code> وتمرره إلى دوالك. والبذرة نفسها تعطي أعدادًا مختلفة في R وفي Python لأن المولّدين مختلفان.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">أربع عيّنات مختلفة، والنتيجة نفسها مرتين</p>
  <p>اكتب دالة تعيد متوسطات عدد قدره <code dir="ltr">reps</code> من العيّنات بحجم <code dir="ltr">n</code> من التوزيع الطبيعي المعياري. ويجب ألا تضبط الدالة البذرة. استدعها بالبذرة 142 لأربع عيّنات حجم كل منها 10، وبيّن أن تشغيلًا ثانيًا بالبذرة نفسها يعطي المتوسطات الأربعة نفسها.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>n &lt;- 10
reps &lt;- 4

# Your code: ...</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import numpy as np
n, reps = 10, 4

# Your code: ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>R: تقيّم <code dir="ltr">replicate(reps, ...)</code> التعبير مرة بعد مرة. وفي Python يؤدي بناء القائمة في سطر واحد <span dir="ltr">(list comprehension)</span> الغرض نفسه.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>Python: مرّر المولّد إلى الدالة وسيطًا، مثل <code dir="ltr">sample_means(n, reps, rng)</code>.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 3</summary>
  <p>لإعادة التشغيل أعد ضبط المولّد: <code dir="ltr">set.seed(142)</code> في R، ومولّد جديد <code dir="ltr">default_rng(142)</code> في Python.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>sample_means &lt;- function(n, reps) replicate(reps, mean(rnorm(n)))

set.seed(142)
first &lt;- sample_means(10, 4)
set.seed(142)
second &lt;- sample_means(10, 4)
third &lt;- sample_means(10, 4)

round(first, 3)
identical(first, second)
identical(second, third)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1]  0.407  0.164 -0.308 -0.394
[1] TRUE
[1] FALSE</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np

def sample_means(n, reps, rng):
    return np.array([rng.normal(size=n).mean() for _ in range(reps)])

first = sample_means(10, 4, np.random.default_rng(142))
rng = np.random.default_rng(142)
second = sample_means(10, 4, rng)
third = sample_means(10, 4, rng)

print(first.round(3))
print(np.array_equal(first, second))
print(np.array_equal(second, third))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[-0.235  0.063 -0.129  0.684]
True
False</code></pre>
    </div>
  </div>
  <p>يواصل التشغيل الثالث المتتابعة من دون بذرة جديدة، فتختلف متوسطاته. وهذا صحيح: فهي من عيّنات جديدة.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
  <li>اختلفت المتوسطات الأربعة في التشغيل الواحد بعضها عن بعض؛</li>
  <li>تطابق تشغيلان بالبذرة نفسها؛</li>
  <li>أعطى تشغيل يتابع من دون بذرة جديدة متوسطات أخرى.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">عيّنة واحدة حُسبت ألف مرة</p>
  <p>حين تكون البذرة داخل الحلقة لا تحتوي 1,000 تكرار إلا على عيّنة واحدة. ويكون الانحراف المعياري للتقديرات عندئذ 0، وتكون التغطية إما <span dir="ltr" style="white-space:nowrap">0%</span> وإما <span dir="ltr" style="white-space:nowrap">100%</span>. ويسهل إغفال الخطأ حين تختبئ البذرة داخل دالة تستدعيها من حلقة. فاترك البذرة للنص البرمجي الرئيسي واذكرها في التقرير.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> احسب الانحراف المعياري لعدد 1,000 من المتوسطات عند <span dir="ltr" style="white-space:nowrap">n = 10</span>. ينبغي أن يقترب من <span dir="ltr" style="white-space:nowrap">1/√10 = 0.316</span>. ماذا تحصل عليه حين تكون البذرة داخل الحلقة؟</li>
  <li><strong>كلتاهما:</strong> شغّل المحاكاة بثلاث بذور مختلفة. أي أرقام النتيجة يبقى كما هو؟ يشرح التمرين 7.3 كم رقمًا يمكنك الوثوق به.</li>
  <li><strong>R:</strong> ابحث عن <code dir="ltr">RNGkind()</code>. تغيّر الإعداد الافتراضي للدالة <code dir="ltr">sample()</code> في الإصدار <span dir="ltr" style="white-space:nowrap">3.6.0</span> من R، فقد تعطي النصوص البرمجية القديمة أعدادًا أخرى بالبذرة نفسها.</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?set.seed</code> and <code dir="ltr">?replicate</code>.</li>
  <li lang="en" dir="ltr">NumPy documentation. <em>Compatibility policy</em> of <code dir="ltr">numpy.random</code>: the numbers of <code dir="ltr">default_rng</code> may change in a new feature release. https://numpy.org/doc/stable/reference/random/compatibility.html</li>
  <li lang="en" dir="ltr">Morris TP, White IR, Crowther MJ (2019). Using simulation studies to evaluate statistical methods. <em>Statistics in Medicine</em> 38(11), 2074–2102.</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/beginner/functions-and-loops/loop-or-vectorised/">→ السابق: التمرين 6.3، حلقة أم شيفرة متجهية</a>
    <a class="btn" href="/ar/code-lab/intermediate/simulation/interval-coverage/">التالي: التمرين 7.2، تغطية الفترة ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
