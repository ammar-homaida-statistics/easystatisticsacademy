---
layout: default
title: "من البيانات الخام إلى النتيجة في تشغيل واحد — مختبر البرمجة، التمرين 12.1"
seo_title: "تمرين 12.1 في R وPython: تشغيل واحد قابل للإعادة"
description: "تمرين متقدم في R وPython: اكتب التحليل في دوال لا تغيّر البيانات الخام أبدًا، وتعدّ كل استبعاد، وتعطي النتيجة نفسها في كل تشغيل."
permalink: /ar/code-lab/advanced/reproducibility/one-clean-run/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-one-clean-run
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المتقدم</span>
      <span class="badge">المجموعة 12 · سير العمل القابل لإعادة الإنتاج</span>
      <span class="badge">التمرين 12.1</span>
    </div>
    <h1>التمرين 12.1 — من البيانات الخام إلى النتيجة في تشغيل واحد</h1>
    <p><a href="/code-lab/advanced/reproducibility/one-clean-run/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">لا يكون التحليل قابلًا لإعادة الإنتاج إلا إذا قاد تشغيل واحد، من السطر الأول إلى الأخير، من البيانات الخام إلى النتيجة.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="2 من 3" dir="ltr">★★☆</span> · الزمن: 35 دقيقة · المتطلبات: التمارين 6.3 و8.1 و10.2</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · pandas</li>
      <li>الدوال</li>
      <li>تنظيف البيانات</li>
      <li>قابلية إعادة الإنتاج</li>
    </ul>
    <noscript><p class="muted-mini">من دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/ar/code-lab/advanced/">تمارين المستوى المتقدم</a>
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
  <li>كتابة التنظيف في دالة تعيد مجموعة بيانات جديدة وتترك الخام كما هي؛</li>
  <li>عدّ كل صف مستبعد مع سبب استبعاده؛</li>
  <li>اختبار أن التشغيل الثاني يعطي النتيجة نفسها تمامًا.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">في دفتر برمجي شُغّلت الخلية التي تحوّل فهرنهايت إلى مئوية مرتين بالخطأ. ما القيم الآن؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>temp &lt;- c(68, 77, 86)            # degrees Fahrenheit
temp &lt;- (temp - 32) / 1.8        # the cell "convert to Celsius"
temp &lt;- (temp - 32) / 1.8        # the same cell, run a second time
round(temp, 1)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np

temp = np.array([68, 77, 86])    # degrees Fahrenheit
temp = (temp - 32) / 1.8         # the cell "convert to Celsius"
temp = (temp - 32) / 1.8         # the same cell, run a second time
print(temp.round(1))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>أصبحت ثلاث درجات حرارة بين 20 و30 درجة مئوية قيمًا تحت الصفر. ولا تظهر أي رسالة خطأ، ويبدو الدفتر المحفوظ صحيحًا لأنه يعرض الخلية مرة واحدة فقط. أما التشغيل من السطر الأول إلى الأخير فيعطي 20 و25 و30.</p>
    <p><strong>R:</strong></p>
<pre class="clab-output"><code>[1] -6.7 -3.9 -1.1</code></pre>
    <p><strong>Python:</strong></p>
<pre class="clab-output"><code>[-6.7 -3.9 -1.1]</code></pre>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>كل خطوة <strong>دالة</strong>: تأخذ بيانات وتعيد بيانات. وتُقرأ البيانات الخام مرة واحدة ولا يُكتب فوقها أبدًا.</p>
<p>ينبغي أن تكون خطوة التنظيف آمنة عند تكرارها. فإذا غيّرت الدالة قيمة، غيّرت معها المعلومة التي سببت التغيير. وهنا تصبح الوحدة <span dir="ltr" style="white-space:nowrap">C</span> مع درجة الحرارة، فلا يبقى للتحويل الثاني ما يحوّله.</p>
<p>وتعيد دالة التنظيف أيضًا <strong>سجلًّا</strong>: كم صفًا دخل، وكم صفًا استُبعد ولأي سبب، وكم صفًا استُخدم. ويجب أن يكون مجموع الأعداد صحيحًا.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">نظّف وحلّل، وأثبت أن التشغيل الثاني لا يغيّر شيئًا</p>
  <p>يحتوي الجدول على أزمنة استجابة (بالميلي ثانية) عند درجات حرارة مختلفة للغرفة. أُدخل صف واحد مرتين، وتعني <span dir="ltr" style="white-space:nowrap">−1</span> «لم يُسجَّل»، وهناك درجة حرارة مفقودة. اكتب <code dir="ltr">clean()</code> التي تعيد الصفوف الصالحة بالدرجات المئوية مع سجل، و<code dir="ltr">analyse()</code> التي تعيد ميل الزمن على درجة الحرارة. ثم اختبر ثلاثة أمور: لم تتغير البيانات الخام، ويعطي التشغيل الثاني البيانات نفسها، ولا يغيّر تنظيف البيانات النظيفة شيئًا.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>text &lt;- "id,unit,temp,time
1,F,68,412
2,C,21,398
3,F,77,455
4,C,19,-1
5,F,70,430
5,F,70,430
6,C,25,470
7,F,,441
8,C,23,446"
raw &lt;- read.csv(text = text)
# Your code: clean &lt;- function(raw) { ... }
# Your code: analyse &lt;- function(d) { ... }</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import io
import pandas as pd

text = """id,unit,temp,time
1,F,68,412
2,C,21,398
3,F,77,455
4,C,19,-1
5,F,70,430
5,F,70,430
6,C,25,470
7,F,,441
8,C,23,446"""
raw = pd.read_csv(io.StringIO(text))
# Your code: def clean(raw): ...
# Your code: def analyse(d): ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>ابحث عن النسخ المكررة أولًا، ولا تعدّ الأسباب الأخرى إلا بين الصفوف الباقية. عندئذ لا يُعدّ أي صف مرتين.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>في Python: اعمل على نسخة <code dir="ltr">.copy()</code> من الصفوف المختارة. أما R فتنسخ تلقائيًا عندما تغيّر قيمة.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 3</summary>
  <p>في R: تقارن <code dir="ltr">identical()</code> كائنات كاملة. وفي Python: <code dir="ltr">DataFrame.equals()</code>.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <p>يأتي الحل بعد شيفرة البداية ويستعمل كائناتها.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>clean &lt;- function(raw) {
  copy &lt;- duplicated(raw)
  no_time &lt;- !copy &amp; raw$time == -1        # -1 is the code for missing
  no_temp &lt;- !copy &amp; is.na(raw$temp)
  d &lt;- raw[!copy &amp; !no_time &amp; !no_temp, ]
  f &lt;- d$unit == "F"
  d$temp[f] &lt;- (d$temp[f] - 32) / 1.8
  d$unit[f] &lt;- "C"                         # the unit changes with the value
  log &lt;- c(rows = nrow(raw), copies = sum(copy), no_time = sum(no_time),
           no_temp = sum(no_temp), used = nrow(d))
  list(data = d, log = log)
}
analyse &lt;- function(d) unname(coef(lm(time ~ temp, data = d))[2])

before &lt;- raw
step &lt;- clean(raw)
step$log
round(analyse(step$data), 2)
identical(raw, before)                         # the raw data are untouched
identical(clean(raw), step)                    # a second run changes nothing
identical(clean(step$data)$data, step$data)    # nor does cleaning twice</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>   rows  copies no_time no_temp    used 
      9       1       1       1       6 
[1] 11.34
[1] TRUE
[1] TRUE
[1] TRUE</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np

def clean(raw):
    copy = raw.duplicated()
    no_time = ~copy &amp; (raw["time"] == -1)      # -1 is the code for missing
    no_temp = ~copy &amp; raw["temp"].isna()
    d = raw[~copy &amp; ~no_time &amp; ~no_temp].copy()
    f = d["unit"] == "F"
    d.loc[f, "temp"] = (d.loc[f, "temp"] - 32) / 1.8
    d.loc[f, "unit"] = "C"              # the unit changes with the value
    log = {"rows": len(raw), "copies": int(copy.sum()),
           "no_time": int(no_time.sum()), "no_temp": int(no_temp.sum()),
           "used": len(d)}
    return d, log

def analyse(d):
    return float(np.polyfit(d["temp"], d["time"], 1)[0])

before = raw.copy()
d, log = clean(raw)
print(log)
print(round(analyse(d), 2))
print(raw.equals(before))              # the raw data are untouched
print(clean(raw)[0].equals(d))         # a second run changes nothing
print(clean(d)[0].equals(d))           # nor does cleaning twice</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>{'rows': 9, 'copies': 1, 'no_time': 1, 'no_temp': 1, 'used': 6}
11.34
True
True
True</code></pre>
    </div>
  </div>
  <p>دخلت تسعة صفوف، واستُبعدت ثلاثة لثلاثة أسباب مختلفة، واستُخدمت ستة: <span dir="ltr" style="white-space:nowrap">9 = 1 + 1 + 1 + 6</span>. والميل 11.34 ميلي ثانية لكل درجة. هذه البيانات مخترعة، وستة صفوف أقل بكثير من أن تسمح باستنتاج عن الناس.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
  <li>أظهر السجل 9 صفوف، ونسخة مكررة عددها 1، وزمنًا مفقودًا عدده 1، ودرجة حرارة مفقودة عددها 1، و6 صفوف مستخدمة؛</li>
  <li>كان الميل 11.34؛</li>
  <li>كانت الاختبارات الثلاثة كلها صحيحة.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">ما الذي تشغّله قبل إرسال نتيجة؟</p>
  <p>تحتفظ الدفاتر البرمجية والجلسات التفاعلية بكائنات قديمة في الذاكرة. وقد تعتمد نتيجة على سطر لم يعد موجودًا. فقبل أن تعرض عددًا، ابدأ جلسة جديدة وشغّل النص البرمجي كله مرة واحدة. فإذا تغيّر العدد لم يكن للعدد السابق مصدر.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> احذف السطر الذي يغيّر الوحدة. أي الاختبارات الثلاثة يفشل؟</li>
  <li><strong>R:</strong> شغّل نصك بالأمر <code dir="ltr">Rscript --vanilla</code>. أي كائنات من جلستك ما زال يحتاج إليها؟</li>
  <li><strong>Python:</strong> اختر في الدفتر إعادة التشغيل ثم تشغيل جميع الخلايا. هل ما زالت كل خلية تعمل؟</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">Wilson G, Bryan J, Cranston K, Kitzes J, Nederbragt L, Teal TK (2017). Good enough practices in scientific computing. <em>PLoS Computational Biology</em> 13(6), e1005510.</li>
  <li lang="en" dir="ltr">Sandve GK, Nekrutenko A, Taylor J, Hovig E (2013). Ten simple rules for reproducible computational research. <em>PLoS Computational Biology</em> 9(10), e1003285.</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/advanced/resampling/cluster-bootstrap/">→ السابق: التمرين 11.3، أعد معاينة الصفوف الدراسية لا الطلاب</a>
    <a class="btn" href="/ar/code-lab/advanced/reproducibility/independent-random-streams/">التالي: التمرين 12.2، بذرة واحدة لا تكفي ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
