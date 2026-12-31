---
layout: default
title: "من 1000 صف إلى صفين: المثال الأصغر — مختبر البرمجة, التمرين 10.3"
seo_title: "تمرين 10.3 في R وPython: المثال الأصغر"
description: "تمرين متوسط في R وPython: اكتب دالة تحذف الصفوف ما دام الخطأ باقيًا، واختصر 1000 صف إلى الصفين اللذين يسببانه."
permalink: /ar/code-lab/intermediate/debugging/minimal-example/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-minimal-example
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المتوسط</span>
      <span class="badge">المجموعة 10 · تصحيح الأخطاء</span>
      <span class="badge">التمرين 10.3</span>
    </div>
    <h1>التمرين 10.3 — من 1000 صف إلى صفين: المثال الأصغر</h1>
    <p><a href="/code-lab/intermediate/debugging/minimal-example/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">تفشل دالة مع 1000 صف، ولا يبدو أي صف منها خاطئًا وحده. ويستطيع برنامج قصير أن يحذف كل ما لا يهم.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="3 من 3" dir="ltr">★★★</span> · الزمن: 40 دقيقة · المتطلبات: التمارين 6.2 و6.3 و10.2</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy</li>
      <li>تصحيح الأخطاء</li>
      <li>المثال الأصغر</li>
      <li>البحث</li>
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
  <li>كتابة اختبار يجيب فقط عن سؤال: هل ما زال يفشل؟</li>
  <li>اختصار بيانات تسبب الفشل آليًا؛</li>
  <li>طلب المساعدة بمثال يتسع له بضعة أسطر.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">يُقرأ عدّاد في 1000 لحظة. وتعيد الدالة أكبر معدل، أي الزيادة في الثانية. ماذا يطبع البرنامج؟ وكم صفًا في أصغر مجموعة بيانات فيها المشكلة نفسها؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>time &lt;- 3 * (1:1000)
time[618] &lt;- time[617]
count &lt;- cumsum(1 + (1:1000) %% 4)

max_rate &lt;- function(time, count) max(diff(count) / diff(time))

max_rate(time, count)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np

i = np.arange(1, 1001)
time = 3.0 * i
time[617] = time[616]
count = np.cumsum(1 + i % 4)

def max_rate(time, count):
    return float(np.max(np.diff(count) / np.diff(time)))

print(max_rate(time, count))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>أكبر معدل لانهائي، لأن لقراءتين الزمن نفسه، والفرق بين الزمنين 0. وتطبع Python أيضًا تحذيرًا. وأصغر مثال يفشل فيه صفان. ولا يستطيع صف واحد أن يُظهر المشكلة، لأن كلًا من الصفين قراءة صالحة.</p>
    <p><strong>R:</strong></p>
<pre class="clab-output"><code>[1] Inf</code></pre>
    <p><strong>Python:</strong></p>
<pre class="clab-output"><code>inf</code></pre>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>تستطيع هنا أن تبحث عن أزمنة متساوية، لكن ذلك يتطلب معرفة الجواب أولًا. أما <strong>المثال الأصغر</strong> فلا يحتاج إلا إلى اختبار: هل ما زالت الدالة تفشل مع هذه الصفوف؟</p>
<p>احذف نصف الصفوف. إذا استمر الفشل فهي لا تهم، فاتركها محذوفة. وإلا فأعدها وجرّب النصف الآخر. ثم تابع بالأرباع والأثمان وهكذا حتى الصفوف المفردة. وفي النهاية لا يمكن حذف أي صف من دون أن يختفي الفشل.</p>
<p>هذه صورة بسيطة من <strong>تصحيح دلتا</strong> <span dir="ltr" style="white-space:nowrap">(delta debugging)</span> الذي قدّمه زيلر وهيلدبراندت عام 2002. وتنجح جيدًا عندما يبقى الفشل مع حذف الصفوف غير المهمة، كما هنا.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">اختصر البيانات</p>
  <p>اكتب <code dir="ltr">fails(rows)</code> التي تكون صحيحة إذا لم تكن قيمة <code dir="ltr">max_rate()</code> منتهية لهذه الصفوف، و<code dir="ltr">shrink(rows, fails)</code> التي تحذف كتلًا من الصفوف كما وصفنا. وعُدّ مرات تشغيل الاختبار. واطبع الصفوف الباقية مع الزمن والعدد.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code># Start with the data and max_rate() above.
# Your code: fails &lt;- function(rows) { ... }
# Your code: shrink &lt;- function(rows, fails) { ... }</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code># Start with the data and max_rate() above.
# Your code: def fails(rows): ...
# Your code: def shrink(rows, fails): ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>مع أقل من صفين لا يوجد معدل، لذلك يجب أن تكون <code dir="ltr">fails()</code> خاطئة.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>إذا حُذفت كتلة فابقَ في الموضع نفسه، لأن الكتلة التالية انتقلت إليه. وإلا فتقدّم كتلة واحدة.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 3</summary>
  <p>في R تحذف <code dir="ltr">rows[-drop]</code> المواضع الواردة في <code dir="ltr">drop</code>. وفي Python صِل بين <code dir="ltr">rows[:start]</code> و<code dir="ltr">rows[start + size:]</code>.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>time &lt;- 3 * (1:1000)
time[618] &lt;- time[617]
count &lt;- cumsum(1 + (1:1000) %% 4)
max_rate &lt;- function(time, count) max(diff(count) / diff(time))

calls &lt;- 0
fails &lt;- function(rows) {
  calls &lt;&lt;- calls + 1
  length(rows) &gt;= 2 &amp;&amp; !is.finite(max_rate(time[rows], count[rows]))
}
shrink &lt;- function(rows, fails) {
  size &lt;- length(rows) %/% 2
  while (size &gt;= 1) {
    start &lt;- 1
    while (start &lt;= length(rows)) {
      drop &lt;- start:min(start + size - 1, length(rows))
      if (fails(rows[-drop])) rows &lt;- rows[-drop] else start &lt;- start + size
    }
    size &lt;- size %/% 2
  }
  rows
}

rows &lt;- shrink(1:1000, fails)
rows
calls
data.frame(time = time[rows], count = count[rows])</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 617 618
[1] 23
  time count
1 1851  1542
2 1851  1545</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np

i = np.arange(1, 1001)
time = 3.0 * i
time[617] = time[616]
count = np.cumsum(1 + i % 4)

def max_rate(time, count):
    with np.errstate(divide="ignore"):
        return float(np.max(np.diff(count) / np.diff(time)))

calls = 0
def fails(rows):
    global calls
    calls += 1
    return len(rows) &gt;= 2 and not np.isfinite(max_rate(time[rows], count[rows]))

def shrink(rows, fails):
    size = len(rows) // 2
    while size &gt;= 1:
        start = 0
        while start &lt; len(rows):
            rest = rows[:start] + rows[start + size:]
            if fails(rest):
                rows = rest
            else:
                start += size
        size //= 2
    return rows

rows = shrink(list(range(1000)), fails)
print(rows)
print(calls)
print(time[rows].tolist(), count[rows].tolist())</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[616, 617]
23
[1851.0, 1851.0] [1542, 1545]</code></pre>
    </div>
  </div>
  <p>تكفي 23 مرة تشغيل لـ 1000 صف. للقراءتين الزمن 1851، لكن العددين 1542 و1545. وتسمّيهما R الصفين 617 و618، وتسمّيهما Python الصفين 616 و617. الآن يظهر السؤال الحقيقي: أي الزمنين خاطئ؟ لا يستطيع البرنامج الإجابة. لكن ينبغي أن تتوقف <code dir="ltr">max_rate()</code> عندما لا تتزايد الأزمنة.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
  <li>بقي صفان بالضبط، والزمن 1851 فيهما معًا؛</li>
  <li>شُغّل الاختبار 23 مرة، أو عددًا قريبًا إن اخترت كتلًا أخرى؛</li>
  <li>صارت <code dir="ltr">fails()</code> خاطئة بعد حذف أي من الصفين.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">السؤال الذي يحصل على جواب</p>
  <p>لا يمكن الإجابة عن «نموذجي يفشل مع بياناتي». لكن يمكن الإجابة عن صفين وسطر شيفرة واحد. وكثيرًا ما تكون البيانات الباقية قليلة إلى حد يتيح لك استبدال الأسماء والقيم الخاصة قبل إرسالها.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> أضف زوجًا ثانيًا من الأزمنة المتساوية عند الصف 100. كم صفًا يبقى، وأي زوج تجد؟</li>
  <li><strong>كلتاهما:</strong> أضف إلى <code dir="ltr">max_rate()</code> فحصًا يذكر أول زمن لا يتزايد.</li>
  <li><strong>كلتاهما:</strong> ماذا يحدث للدالة <code dir="ltr">shrink()</code> إذا كان الخطأ يظهر أحيانًا فقط، مع أعداد عشوائية مثلًا؟ يساعدك التمرين <a href="/ar/code-lab/intermediate/simulation/random-seeds/">7.1</a>.</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">Zeller A, Hildebrandt R (2002). Simplifying and isolating failure-inducing input. <em>IEEE Transactions on Software Engineering</em> 28(2), 183–200.</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/intermediate/debugging/silent-errors/">→ السابق: التمرين 10.2، البرنامج يعمل، لكن هل هو صحيح؟</a>
    <a class="btn" href="/ar/code-lab/advanced/resampling/bootstrap-interval/">التالي: التمرين 11.1، أعد المعاينة مع الإرجاع ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
