---
layout: default
title: "كم مرة نكرر؟ خطأ مونت كارلو — مختبر البرمجة، التمرين 7.3"
seo_title: "تمرين 7.3 في R وPython: خطأ مونت كارلو"
description: "تمرين متوسط في R وPython: نتيجة المحاكاة تقدير. احسب الخطأ المعياري لمونت كارلو وعدد التكرارات الذي تحتاج إليه قبل أن تبدأ."
permalink: /ar/code-lab/intermediate/simulation/monte-carlo-error/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-monte-carlo-error
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المتوسط</span>
      <span class="badge">المجموعة 7 · المحاكاة</span>
      <span class="badge">التمرين 7.3</span>
    </div>
    <h1>التمرين 7.3 — كم مرة نكرر؟ خطأ مونت كارلو</h1>
    <p><a href="/code-lab/intermediate/simulation/monte-carlo-error/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">تعطي محاكاة تغطية قدرها 0.943 بدلًا من 0.950. هل الطريقة خاطئة، أم أن السبب هو المحاكاة؟</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="2 من 3" dir="ltr">★★☆</span> · الزمن: 25 دقيقة · المتطلبات: التمرين 7.2</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy</li>
      <li>خطأ مونت كارلو</li>
      <li>الخطأ المعياري</li>
      <li>تخطيط المحاكاة</li>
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
  <li>حساب الخطأ المعياري لمونت كارلو لنسبة ناتجة عن المحاكاة؛</li>
  <li>الحكم هل تناقض قيمة المحاكاة قيمة مدّعاة؛</li>
  <li>اختيار عدد التكرارات قبل تشغيل المحاكاة.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">في محاكاة احتوت 943 فترة من 1,000 على القيمة الحقيقية. وتدّعي الطريقة <span dir="ltr" style="white-space:nowrap">95%</span>. كم خطأ معياريًا تبعد النتيجة عن الادعاء؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>se &lt;- sqrt(0.95 * 0.05 / 1000)
round(c(se, (0.943 - 0.95) / se), 4)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import math

se = math.sqrt(0.95 * 0.05 / 1000)
print(round(se, 4), round((0.943 - 0.95) / se, 4))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>نحو خطأ معياري واحد. والفرق بهذا الحجم شائع، فلا تناقض المحاكاة الادعاء. لكنها لا تثبته أيضًا.</p>
    <p><strong>R:</strong></p>
<pre class="clab-output"><code>[1]  0.0069 -1.0157</code></pre>
    <p><strong>Python:</strong></p>
<pre class="clab-output"><code>0.0069 -1.0157</code></pre>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>كل تكرار إما أن يغطي القيمة الحقيقية وإما لا. ومع عدد قدره <code dir="ltr">reps</code> من التكرارات المستقلة وتغطية p يكون الخطأ المعياري لنسبة المحاكاة <span dir="ltr" style="white-space:nowrap">√(p(1 − p)/reps)</span>. وهذا هو <strong>الخطأ المعياري لمونت كارلو</strong>.</p>
<p>ولا يعتمد إلا على p وعلى عدد التكرارات، لا على حجم العيّنة n في الدراسات التي تحاكيها. وأربعة أمثال التكرارات تجعله نصف ما كان.</p>
<p>وبحل المعادلة لعدد التكرارات نحصل على <span dir="ltr" style="white-space:nowrap">reps = p(1 − p)/SE²</span>، مقرَّبًا إلى الأعلى. وأكبر عدد نحتاج إليه عند <span dir="ltr" style="white-space:nowrap">p = 0.5</span>.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">خطّط لمحاكاة</p>
  <p>اكتب <code dir="ltr">mc_se(p, reps)</code> و<code dir="ltr">reps_needed(p, se)</code>. كم تكرارًا يعطي خطأً معياريًا قدره 0.003 لتغطية 0.95، وكم تكرارًا لقوة 0.50؟ ثم تحقق من الصيغة: حاكِ 2,000 تغطية، كل منها من 1,000 تكرار عند <span dir="ltr" style="white-space:nowrap">p = 0.95</span> والبذرة 142، وقارن انحرافها المعياري مع <code dir="ltr">mc_se(0.95, 1000)</code>.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>p &lt;- 0.95
reps &lt;- 1000

# Your code: ...</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import math
import numpy as np
p, reps = 0.95, 1000

# Your code: ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>عدد مرات النجاح في <code dir="ltr">reps</code> من التكرارات يتبع توزيع ذي الحدين. فيمكنك سحبه مباشرة.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>R: استعمل <code dir="ltr">rbinom(2000, reps, p) / reps</code>. Python: استعمل <code dir="ltr">rng.binomial(reps, p, size=2000) / reps</code>.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 3</summary>
  <p>قرّب إلى الأعلى بـ <code dir="ltr">ceiling()</code> في R و<code dir="ltr">math.ceil()</code> في Python.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>mc_se &lt;- function(p, reps) sqrt(p * (1 - p) / reps)
reps_needed &lt;- function(p, se) ceiling(p * (1 - p) / se^2)

reps_needed(0.95, 0.003)
reps_needed(0.50, 0.003)

set.seed(142)
simulated &lt;- rbinom(2000, 1000, 0.95) / 1000
round(c(formula = mc_se(0.95, 1000), simulated = sd(simulated)), 5)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 5278
[1] 27778
  formula simulated 
  0.00689   0.00704 </code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import math
import numpy as np

def mc_se(p, reps):
    return math.sqrt(p * (1 - p) / reps)

def reps_needed(p, se):
    return math.ceil(p * (1 - p) / se**2)

print(reps_needed(0.95, 0.003))
print(reps_needed(0.50, 0.003))

rng = np.random.default_rng(142)
simulated = rng.binomial(1000, 0.95, size=2000) / 1000
print(round(mc_se(0.95, 1000), 5), round(float(simulated.std(ddof=1)), 5))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>5278
27778
0.00689 0.0069</code></pre>
    </div>
  </div>
  <p>عددا التكرارات قبل التقريب 5277.8 و27777.8. ويتفق الانحراف المعياري الناتج عن المحاكاة مع الصيغة بفارق قليل في المئة، كما هو متوقع من 2,000 قيمة.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
  <li>كان الخطأ المعياري عند <span dir="ltr" style="white-space:nowrap">p = 0.95</span> و1,000 تكرار 0.00689؛</li>
  <li>كان عددا التكرارات 5,278 و27,778؛</li>
  <li>كان الانحراف المعياري الناتج عن المحاكاة بين 0.0066 و0.0072.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">أرقام ليست إلا ضجيجًا</p>
  <p>يبدو جدول تغطيات من المحاكاة بأربع منازل عشرية دقيقًا. لكن مع 1,000 تكرار تختلف محاكاتان مستقلتان لطريقة تغطيتها <span dir="ltr" style="white-space:nowrap">95%</span> بمقدار 0.01 أو أكثر في نحو حالة من كل ثلاث. فاختر عدد التكرارات من الدقة التي تحتاج إليها، واذكر الخطأ المعياري لمونت كارلو مع النتائج.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> قيمة المحاكاة ليست نسبة بل متوسط تقديرات. بيّن أن خطأها المعياري لمونت كارلو هو الانحراف المعياري للتقديرات مقسومًا على <span dir="ltr" style="white-space:nowrap">√reps</span>.</li>
  <li><strong>كلتاهما:</strong> تُقارَن طريقتان على عيّنات المحاكاة <em>نفسها</em>. لماذا يكون الفرق بين تغطيتيهما عندئذ أدق عادةً مما توحي به صيغة التشغيلات المستقلة؟</li>
  <li><strong>كلتاهما:</strong> شغّل <code dir="ltr">reps_needed(0.95, 0.005)</code>. الإجابة المضبوطة 1,900، لكن R وPython تعيدان 1,901. ويشرح <a href="/ar/code-lab/beginner/vectors-and-arrays/comparing-decimals/">التمرين 1.3</a> السبب. كيف تصلح الدالة؟</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?rbinom</code> and <code dir="ltr">?ceiling</code>.</li>
  <li lang="en" dir="ltr">NumPy documentation. <em>numpy.random.Generator.binomial</em>. https://numpy.org/doc/stable/reference/random/generated/numpy.random.Generator.binomial.html</li>
  <li lang="en" dir="ltr">Morris TP, White IR, Crowther MJ (2019). Using simulation studies to evaluate statistical methods. <em>Statistics in Medicine</em> 38(11), 2074–2102.</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/intermediate/simulation/interval-coverage/">→ السابق: التمرين 7.2، تغطية الفترة</a>
    <a class="btn" href="/ar/code-lab/intermediate/testing/known-answers/">التالي: التمرين 8.1، الإجابات المعروفة ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
