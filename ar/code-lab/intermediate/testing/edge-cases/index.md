---
layout: default
title: "0 من 20 و25 من 20: الحالات الحدّية — مختبر البرمجة، التمرين 8.2"
seo_title: "تمرين 8.2 في R وPython: اختبار الحالات الحدّية"
description: "تمرين متوسط في R وPython: اختبر فترة ثقة لنسبة عند x = 0 وعند x = n وبمدخلات مستحيلة، واجعل الدالة ترفض ما لا جواب له."
permalink: /ar/code-lab/intermediate/testing/edge-cases/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-edge-cases
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المتوسط</span>
      <span class="badge">المجموعة 8 · اختبار الدوال</span>
      <span class="badge">التمرين 8.2</span>
    </div>
    <h1>التمرين 8.2 — 0 من 20 و25 من 20: الحالات الحدّية</h1>
    <p><a href="/code-lab/intermediate/testing/edge-cases/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">تعمل معظم الدوال مع البيانات العادية. وتختبئ الأخطاء عند الأطراف: لا نجاح واحدًا، أو مجموعة فارغة، أو عدد لا يمكن أن يكون صحيحًا.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="2 من 3" dir="ltr">★★☆</span> · الزمن: 30 دقيقة · المتطلبات: التمارين 6.1 و6.2 و8.1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · math</li>
      <li>الاختبار</li>
      <li>الحالات الحدّية</li>
      <li>فحص المدخلات</li>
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
  <li>حصر الحالات الحدّية لدالة إحصائية؛</li>
  <li>استعمال تماثل في المسألة اختبارًا؛</li>
  <li>التوقف برسالة واضحة حين تكون المدخلات مستحيلة.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">فترة <span dir="ltr" style="white-space:nowrap">95%</span> لنسبة بأبسط صيغة، <span dir="ltr" style="white-space:nowrap">p ± 1.96 × SE</span>. ماذا تعطي حين يكون عدد النجاحات 0 في 20 محاولة؟ وفي R أيضًا مع 0 من 0 ومع 25 من 20؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>wald &lt;- function(x, n) {
  p &lt;- x / n
  p + c(-1, 1) * 1.96 * sqrt(p * (1 - p) / n)
}

wald(0, 20)
wald(0, 0)
wald(25, 20)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import math

def wald(x, n):
    p = x / n
    half = 1.96 * math.sqrt(p * (1 - p) / n)
    return (p - half, p + half)

print(wald(0, 20))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>مع 0 من 20 يكون الخطأ المعياري 0 ولا يكون للفترة عرض: فهي تدّعي أن النسبة الحقيقية 0 تمامًا. ومع 0 من 0 ومع 25 من 20 تعيد R القيمة NaN، وفي المرة الثانية مع تحذير. وتتوقف Python في الحالتين، لكن برسالة عن العملية الحسابية لا عن بياناتك.</p>
    <p><strong>R:</strong></p>
<pre class="clab-output"><code>[1] 0 0
[1] NaN NaN
[1] NaN NaN</code></pre>
    <p><strong>Python:</strong></p>
<pre class="clab-output"><code>(0.0, 0.0)</code></pre>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p><strong>الحالة الحدّية</strong> مدخل يقع على حدود ما ينبغي أن تقبله الدالة. وفي عدد x من n تكون هذه الحالات <span dir="ltr" style="white-space:nowrap">x = 0</span> و<span dir="ltr" style="white-space:nowrap">x = n</span> و<span dir="ltr" style="white-space:nowrap">n = 1</span>. وخارج الحدود مباشرة تقع <span dir="ltr" style="white-space:nowrap">n = 0</span> و<span dir="ltr" style="white-space:nowrap">x &gt; n</span> وعدد مثل 2.5 وقيمة مفقودة.</p>
<p>ويساعدك سؤالان. هل الجواب عند الحد معقول؟ وهل ترفض الدالة مدخلات لا جواب لها؟ فالخطأ الواضح أفضل من عدد يبدو سليمًا.</p>
<p>ولا تحتاج الاختبارات إلى أعداد معروفة. يكفي <strong>التماثل</strong>: إذا نجح 3 من 20 فقد فشل 17 من 20. ويجب أن تساوي فترة الفشل 1 ناقص فترة النجاح مع تبديل الطرفين.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">فترة ويلسون مع فحوص</p>
  <p>اكتب <code dir="ltr">wilson(x, n)</code> بالقيمة الحرجة 1.96. مركز الفترة <span dir="ltr" style="white-space:nowrap">(p + z²/(2n)) / (1 + z²/n)</span> ونصف عرضها <span dir="ltr">z√(p(1 − p)/n + z²/(4n²)) / (1 + z²/n)</span>. ارفض المدخلات المستحيلة. ثم اختبر 0 من 20، و20 من 20، والتماثل بين 3 و17 من 20، وأربعة مدخلات يجب أن تفشل: 0 من 0، و25 من 20، و2.5 من 20، وعددًا مفقودًا.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code># Your code: wilson &lt;- function(x, n, z = 1.96) { ... }</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import math

# Your code: def wilson(x, n, z=1.96): ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>افحص المدخلات أولًا. وابحث عن القيم المفقودة قبل المقارنة: ففي R يعطي <code dir="ltr">if (NA &gt; 0)</code> نفسه خطأً برسالة غير مفيدة.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>لاختبار فشل استدعاء استعمل <code dir="ltr">try(..., silent = TRUE)</code> في R، و<code dir="ltr">try</code> مع <code dir="ltr">except ValueError</code> في Python.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 3</summary>
  <p>في R تبدّل <code dir="ltr">rev()</code> طرفي الفترة.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>wilson &lt;- function(x, n, z = 1.96) {
  if (length(x) != 1 || length(n) != 1) stop("give one x and one n")
  if (is.na(x) || is.na(n)) stop("x and n must not be missing")
  if (n &lt; 1 || x &lt; 0 || x &gt; n) stop("need n &gt;= 1 and 0 &lt;= x &lt;= n")
  if (x != round(x) || n != round(n)) stop("x and n must be whole numbers")
  p &lt;- x / n
  mid &lt;- (p + z^2 / (2 * n)) / (1 + z^2 / n)
  half &lt;- z * sqrt(p * (1 - p) / n + z^2 / (4 * n^2)) / (1 + z^2 / n)
  c(mid - half, mid + half)
}
fails &lt;- function(expr) inherits(try(expr, silent = TRUE), "try-error")

round(wilson(0, 20), 4)
round(wilson(20, 20), 4)
all.equal(wilson(3, 20), 1 - rev(wilson(17, 20)))
c(fails(wilson(0, 0)), fails(wilson(25, 20)), fails(wilson(2.5, 20)), fails(wilson(NA, 20)))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 0.0000 0.1611
[1] 0.8389 1.0000
[1] TRUE
[1] TRUE TRUE TRUE TRUE</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import math

def wilson(x, n, z=1.96):
    if not (math.isfinite(x) and math.isfinite(n)):
        raise ValueError("x and n must not be missing")
    if n &lt; 1 or x &lt; 0 or x &gt; n:
        raise ValueError("need n &gt;= 1 and 0 &lt;= x &lt;= n")
    if x != round(x) or n != round(n):
        raise ValueError("x and n must be whole numbers")
    p = x / n
    mid = (p + z**2 / (2 * n)) / (1 + z**2 / n)
    half = z * math.sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / (1 + z**2 / n)
    return (mid - half, mid + half)

def fails(x, n):
    try:
        wilson(x, n)
    except ValueError:
        return True
    return False

print([round(abs(v), 4) for v in wilson(0, 20)])
print([round(v, 4) for v in wilson(20, 20)])
a, b = wilson(3, 20), wilson(17, 20)
print(math.isclose(a[0], 1 - b[1]) and math.isclose(a[1], 1 - b[0]))
print([fails(0, 0), fails(25, 20), fails(2.5, 20), fails(math.nan, 20)])</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[0.0, 0.1611]
[0.8389, 1.0]
True
[True, True, True, True]</code></pre>
    </div>
  </div>
  <p>مع 0 من 20 تمتد فترة ويلسون من 0 إلى 0.1611. وللحد الأعلى صيغة مغلقة، <span dir="ltr" style="white-space:nowrap">z²/(n + z²)</span>، وهي إجابة معروفة أخرى. وفي Python لا تفعل <code dir="ltr">abs()</code> سوى إزالة إشارة القيمة <span dir="ltr" style="white-space:nowrap">−0.0</span> إن ظهرت.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
  <li>أعطت 0 من 20 الفترة من 0 إلى 0.1611، وأعطت 20 من 20 الفترة من 0.8389 إلى 1؛</li>
  <li>كانت فترة 17 من 20 صورة معكوسة لفترة 3 من 20؛</li>
  <li>توقفت المدخلات المستحيلة الأربعة كلها بخطأ.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">المجموعة الفارغة في التقرير</p>
  <p>في جدول بحسب المناطق منطقة بلا حالات، فتطبع صيغة عملت مع المناطق الأخرى كلها «<span dir="ltr" style="white-space:nowrap">0% (0% to 0%)</span>». يرى القارئ يقينًا حيث لا تكاد توجد معلومات. واختبار بالقيمة <span dir="ltr" style="white-space:nowrap">x = 0</span> يكشف ذلك قبل أن يكشفه التقرير.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> أضف <span dir="ltr" style="white-space:nowrap">n = 1</span>. هل تبقى الفترة مفيدة؟</li>
  <li><strong>كلتاهما:</strong> قارن نتائجك مع <code dir="ltr">prop.test(3, 20, correct = FALSE)</code> في R أو <code dir="ltr">stats.binomtest(3, 20).proportion_ci(method="wilson")</code> في SciPy. فهما تستعملان المئين الطبيعي المضبوط لا 1.96. ما مقدار الفرق؟</li>
  <li><strong>كلتاهما:</strong> يشرح درس <a href="/ar/inference/confidence-intervals/ci-for-proportion/">فترة الثقة لنسبة</a> سبب ضعف أداء الفترة البسيطة.</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?try</code> and <code dir="ltr">?stop</code>.</li>
  <li lang="en" dir="ltr">Wilson EB (1927). Probable inference, the law of succession, and statistical inference. <em>Journal of the American Statistical Association</em> 22(158), 209–212.</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/intermediate/testing/known-answers/">→ السابق: التمرين 8.1، الإجابات المعروفة</a>
    <a class="btn" href="/ar/code-lab/intermediate/testing/reference-check/">التالي: التمرين 8.3، المقارنة بمرجع ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
