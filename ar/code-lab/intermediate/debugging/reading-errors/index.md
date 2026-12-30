---
layout: default
title: "اقرأ رسالة الخطأ أولًا — مختبر البرمجة, التمرين 10.1"
seo_title: "تمرين 10.1 في R وPython: قراءة رسالة الخطأ"
description: "تمرين متوسط في R وPython: اقرأ التحذيرات وسلسلة الاستدعاءات، وميّز موضع توقف البرنامج من سبب الخطأ، وانقل الفحص إلى المدخلات."
permalink: /ar/code-lab/intermediate/debugging/reading-errors/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-reading-errors
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المتوسط</span>
      <span class="badge">المجموعة 10 · تصحيح الأخطاء</span>
      <span class="badge">التمرين 10.1</span>
    </div>
    <h1>التمرين 10.1 — اقرأ رسالة الخطأ أولًا</h1>
    <p><a href="/code-lab/intermediate/debugging/reading-errors/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">يتوقف البرنامج في عمق مكتبة، عند سطر لم تكتبه أنت. ومع ذلك تتعلق الرسالة ببياناتك. يبيّن هذا التمرين كيف تنتقل من الرسالة إلى السبب.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="2 من 3" dir="ltr">★★☆</span> · الزمن: 25 دقيقة · المتطلبات: التمرينان 2.2 و6.1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · statistics, SciPy</li>
      <li>تصحيح الأخطاء</li>
      <li>رسائل الخطأ</li>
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
  <li>قراءة سلسلة الاستدعاءات في Python من الأسفل إلى الأعلى؛</li>
  <li>عدّ التحذير في R أول علامة على خطأ؛</li>
  <li>التوقف عند المدخلات برسالة تذكر القيمة وموضعها.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">تصل خمسة قياسات على هيئة نص، وأحدها <span dir="ltr" style="white-space:nowrap">"n/a"</span>. ماذا تفعل كل لغة، وفي أي سطر يقع السبب؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>raw &lt;- c("12.1", "9.8", "n/a", "11.4", "10.6")

half_width &lt;- function(x) qt(0.975, length(x) - 1) * sd(x) / sqrt(length(x))
interval &lt;- function(x) mean(x) + c(-1, 1) * half_width(x)

interval(raw)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import math
import statistics

raw = ["12.1", "9.8", "n/a", "11.4", "10.6"]

def half_width(x):
    return 2.776 * statistics.stdev(x) / math.sqrt(len(x))

def interval(x):
    h = half_width(x)
    m = statistics.mean(x)
    return (m - h, m + h)

print(interval(raw))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>لا تتوقف R، بل تطبع NA مرتين وتعطي تحذيرين. أما Python فتتوقف بخطأ. والسبب في اللغتين هو السطر الذي يعرّف <code dir="ltr">raw</code>: فالقيم نصوص. ولا تذكر أي رسالة هذا السطر. (رسالة Python مختصرة: تحل النقاط محل أسطر داخل المكتبة.)</p>
    <p><strong>R:</strong></p>
<pre class="clab-output"><code>[1] NA NA
Warning messages:
1: In mean.default(x) : argument is not numeric or logical: returning NA
2: In var(if (is.vector(x) || is.factor(x)) x else as.double(x), na.rm = na.rm) :
  NAs introduced by coercion</code></pre>
    <p><strong>Python:</strong></p>
<pre class="clab-output"><code>Traceback (most recent call last):
  File "report.py", line 14, in &lt;module&gt;
    print(interval(raw))
  File "report.py", line 10, in interval
    h = half_width(x)
  File "report.py", line 7, in half_width
    return 2.776 * statistics.stdev(x) / math.sqrt(len(x))
  ...
TypeError: can't convert type 'str' to numerator/denominator</code></pre>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>للخطأ <strong>موضع</strong> يتوقف عنده البرنامج، وله <strong>سبب</strong> يسبقه كثيرًا في الغالب. ولا تُظهر الرسالة سوى الموضع.</p>
<p>اقرأ سلسلة الاستدعاءات في Python من الأسفل. يقول السطر الأخير ما الخطأ: لا يمكن استعمال نص عددًا. ثم اصعد إلى آخر سطر من ملفك أنت، وهو هنا في <code dir="ltr">half_width</code>. وترى فوقه من استدعاه وبأي بيانات. تتبّع البيانات إلى الخلف حتى تجدها خاطئة.</p>
<p>كثيرًا ما تواصل R العمل بالقيمة NA وتطبع تحذيرًا في النهاية. والتحذير الأول أكثرها فائدة، لأن ما بعده قد يكون نتيجة له فقط. وبعد خطأ تعرض <code dir="ltr">traceback()</code> الاستدعاءات في R.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">انقل الفحص إلى المدخلات</p>
  <p>اكتب <code dir="ltr">to_numbers(x)</code>. تحذف الدالة رمز القيمة المفقودة المتفق عليه <span dir="ltr" style="white-space:nowrap">"n/a"</span>، وتحوّل البقية إلى أعداد، وتتوقف عند أول مدخل آخر ليس عددًا، وتذكر في الرسالة موضعه وقيمته. احسب فترة <span dir="ltr" style="white-space:nowrap">95%</span> لمتوسط القيم الأربع المعروفة. ثم اختبر الدالة بالقيمة <span dir="ltr" style="white-space:nowrap">"9,8"</span> المكتوبة بفاصلة عشرية.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>raw &lt;- c("12.1", "9.8", "n/a", "11.4", "10.6")

# Your code: to_numbers &lt;- function(x, missing = "n/a") { ... }</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>raw = ["12.1", "9.8", "n/a", "11.4", "10.6"]

# Your code: def to_numbers(x, missing=("n/a",)): ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>في R تحوّل <code dir="ltr">as.numeric()</code> النص الذي ليس عددًا إلى NA. فإذا ظهرت NA بعد التحويل ولم تكن القيمة رمزًا للفقد قبله، فهي خطأ في البيانات.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>في Python تطلق <code dir="ltr">float()</code> الخطأ <code dir="ltr">ValueError</code>. التقطه وأطلق خطأً جديدًا يذكر الموضع أيضًا.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 3</summary>
  <p>لا تكتب عدد القيم ولا القيمة الحرجة داخل الشيفرة. فكلاهما يتغير بعد حذف قيمة.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>raw &lt;- c("12.1", "9.8", "n/a", "11.4", "10.6")

to_numbers &lt;- function(x, missing = "n/a") {
  known &lt;- !(x %in% missing)
  value &lt;- suppressWarnings(as.numeric(x))
  bad &lt;- which(known &amp; is.na(value))
  if (length(bad) &gt; 0) stop("not a number at position ", bad[1], ": '", x[bad[1]], "'")
  value[known]
}
half_width &lt;- function(x) qt(0.975, length(x) - 1) * sd(x) / sqrt(length(x))
interval &lt;- function(x) mean(x) + c(-1, 1) * half_width(x)
message_of &lt;- function(expr) tryCatch(expr, error = function(e) conditionMessage(e))

x &lt;- to_numbers(raw)
length(x)
round(interval(x), 2)
message_of(to_numbers(c("12.1", "9,8", "11.4")))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 4
[1]  9.39 12.56
[1] "not a number at position 2: '9,8'"</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import math
import statistics
from scipy import stats

raw = ["12.1", "9.8", "n/a", "11.4", "10.6"]

def to_numbers(x, missing=("n/a",)):
    out = []
    for i, v in enumerate(x):
        if v in missing:
            continue
        try:
            out.append(float(v))
        except ValueError:
            raise ValueError(f"not a number at index {i}: '{v}'") from None
    return out

def half_width(x):
    return stats.t.ppf(0.975, len(x) - 1) * statistics.stdev(x) / math.sqrt(len(x))

def interval(x):
    return (statistics.mean(x) - half_width(x), statistics.mean(x) + half_width(x))

x = to_numbers(raw)
print(len(x))
print([round(float(v), 2) for v in interval(x)])
try:
    to_numbers(["12.1", "9,8", "11.4"])
except ValueError as error:
    print(error)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>4
[9.39, 12.56]
not a number at index 1: '9,8'</code></pre>
    </div>
  </div>
  <p>تمتد الفترة من 9.39 إلى 12.56. وكان في نسخة Python الأولى خطأ ثانٍ خفي: فالقيمة 2.776 هي القيمة الحرجة لخمسة قياسات، لكن المعروف أربعة فقط، والمطلوب 3.182. وتعدّ R المواضع من 1 وتعدّها Python من 0، لذلك يقع المدخل نفسه في الموضع 2 وعند الفهرس 1.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
  <li>بقيت أربع قيم وكانت الفترة من 9.39 إلى 12.56؛</li>
  <li>أوقفت القيمة <span dir="ltr" style="white-space:nowrap">"9,8"</span> البرنامج واحتوت الرسالة هذه القيمة وموضعها؛</li>
  <li>لم توقفه القيمة <span dir="ltr" style="white-space:nowrap">"n/a"</span>.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">الإصلاح السريع</p>
  <p>يغري المرءَ أن يضيف <code dir="ltr">na.rm = TRUE</code> أو أن يتجاوز كل قيمة لا تتحول. عندئذ تختفي الرسالة، وتختفي معها القيمة <span dir="ltr" style="white-space:nowrap">9,8</span> التي قاسها أحدهم. فيستعمل التقدير مرضى أقل مما يقوله التقرير. حدّد الرموز التي تعني «مفقود»، ودع كل ما سواها يوقف البرنامج.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>R:</strong> نفّذ <code dir="ltr">options(warn = 2)</code> ثم شغّل البرنامج الأول مرة أخرى. يصبح كل تحذير خطأً. أين تتوقف R؟</li>
  <li><strong>Python:</strong> ماذا تعيد <code dir="ltr">float("nan")</code>؟ وهل ينبغي أن تقبلها دالتك؟</li>
  <li><strong>كلتاهما:</strong> يبيّن التمرين <a href="/ar/code-lab/beginner/data-types/text-to-numbers/">2.2</a> كيف تصبح الأعداد نصوصًا عند قراءة ملف.</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?traceback</code> and <code dir="ltr">?warning</code>.</li>
  <li lang="en" dir="ltr">Python documentation: <em>Errors and Exceptions</em> (tutorial) and the module <code dir="ltr">traceback</code>.</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/intermediate/linear-algebra/centring-and-scaling/">→ السابق: التمرين 9.3، التمركز وتغيير المقياس</a>
    <a class="btn" href="/ar/code-lab/intermediate/debugging/silent-errors/">التالي: التمرين 10.2، البرنامج يعمل، لكن هل هو صحيح؟ ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
