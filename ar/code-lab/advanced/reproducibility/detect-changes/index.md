---
layout: default
title: "لاحظ متى تغيّرت النتيجة — مختبر البرمجة، التمرين 12.3"
seo_title: "تمرين 12.3 في R وPython: كشف تغيّر النتائج"
description: "تمرين متقدم في R وPython: احفظ بصمة ملف البيانات وإصدار البرنامج والنتيجة، ودع البرنامج يخبرك بما تغيّر منذ ذلك الحين."
permalink: /ar/code-lab/advanced/reproducibility/detect-changes/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-detect-changes
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المتقدم</span>
      <span class="badge">المجموعة 12 · سير العمل القابل لإعادة الإنتاج</span>
      <span class="badge">التمرين 12.3</span>
    </div>
    <h1>التمرين 12.3 — لاحظ متى تغيّرت النتيجة</h1>
    <p><a href="/code-lab/advanced/reproducibility/detect-changes/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">بعد عام يعطي النص البرمجي نفسه عددًا آخر. هل تغيّرت البيانات أم البرنامج أم الشيفرة؟ يجيب سجل صغير عن ذلك في سطر واحد.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="3 من 3" dir="ltr">★★★</span> · الزمن: 40 دقيقة · المتطلبات: التمارين 4.3 و8.3 و12.1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy</li>
      <li>بصمة الملف</li>
      <li>هامش السماح</li>
      <li>إصدار البرنامج</li>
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
  <li>تحديد النسخة المضبوطة من ملف بيانات ببصمته؛</li>
  <li>مقارنة نتيجة جديدة بنتيجة محفوظة مع هامش سماح؛</li>
  <li>التمييز بين فرق تقريب غير ضار وتغيّر حقيقي.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">يتغير رقم واحد في ملف بيانات صغير من 6.2 إلى 6.3. وبصمة الملف نص من 32 حرفًا. هل البصمتان متساويتان، وفي كم موضعًا تختلفان؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>x &lt;- c(4.1, 5.3, 6.2, 7.7, 8.4)
f &lt;- tempfile(fileext = ".csv")
write.csv(data.frame(x = x), f, row.names = FALSE)
first &lt;- unname(tools::md5sum(f))
x[3] &lt;- 6.3                            # one digit in one value
write.csv(data.frame(x = x), f, row.names = FALSE)
second &lt;- unname(tools::md5sum(f))
first == second
sum(strsplit(first, "")[[1]] != strsplit(second, "")[[1]])</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import hashlib

def fingerprint(text):
    return hashlib.md5(text.encode()).hexdigest()

first = fingerprint("x\n4.1\n5.3\n6.2\n7.7\n8.4\n")
second = fingerprint("x\n4.1\n5.3\n6.3\n7.7\n8.4\n")   # one digit
print(first == second)
print(sum(a != b for a, b in zip(first, second)))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>هما مختلفتان، وليس في موضع واحد فقط: يتغير نحو 30 حرفًا من 32. وتبيّن البصمة <strong>أن</strong> الملف تغيّر، لا أين تغيّر ولا بأي قدر. ويختلف العددان بين اللغتين لأن R تكتب في الملف اسم العمود بين علامتي اقتباس.</p>
    <p><strong>R:</strong></p>
<pre class="clab-output"><code>[1] FALSE
[1] 29</code></pre>
    <p><strong>Python:</strong></p>
<pre class="clab-output"><code>False
30</code></pre>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>احفظ مع كل نتيجة ثلاثة أشياء: <strong>بصمة</strong> ملف البيانات، و<strong>إصدار</strong> البرنامج، و<strong>النتيجة</strong> بجميع أرقامها.</p>
<p>قارن البصمات مقارنة تامة، أما النتائج فقارنها مع <strong>هامش سماح</strong>. فقد يجمع إصدار آخر من البرنامج بترتيب آخر فتتغير الأرقام الأخيرة. وليست هذه نتيجة جديدة.</p>
<p>وتحتاج القيم المفقودة إلى عناية: فالمقارنة بقيمة مفقودة لا تكون أبدًا «أكبر من هامش السماح». فاسأل هل جميع الفروق <strong>صغيرة</strong>، لا هل أحدها كبير.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">اكتب سجلًّا ودع البرنامج يقارن</p>
  <p>اكتب <code dir="ltr">record()</code> التي تعيد البصمة وإصدار البرنامج ونتيجة <code dir="ltr">analyse()</code>. واكتب <code dir="ltr">verify()</code> التي تقارن سجلين وتعيد جملة واحدة: تغيّرت البيانات، أو تغيّرت النتيجة، أو النتيجة نفسها مع برنامج آخر، أو لم يتغير شيء. ثم اختبر الحالات الأربع. وفي الاستدعاء الثالث قلّد برنامجًا يقسم في الانحراف المعياري على n بدلًا من <span dir="ltr" style="white-space:nowrap">n − 1</span>.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>f &lt;- tempfile(fileext = ".csv")
writeLines(c("x", 4.1, 5.3, 6.2, 7.7, 8.4), f)
analyse &lt;- function(f) {
  x &lt;- read.csv(f)$x
  c(mean = mean(x), sd = sd(x))
}
# Your code: record &lt;- function(f) { ... }
# Your code: verify &lt;- function(old, new, tol = 1e-8) { ... }</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import tempfile
from pathlib import Path
import numpy as np

f = Path(tempfile.mkdtemp()) / "data.csv"
f.write_text("x\n4.1\n5.3\n6.2\n7.7\n8.4\n")

def analyse(f):
    x = np.loadtxt(f, skiprows=1)
    return {"mean": float(x.mean()), "sd": float(x.std(ddof=1))}
# Your code: def record(f): ...
# Your code: def verify(old, new, tol=1e-8): ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>في R: <code dir="ltr">tools::md5sum()</code>. وفي Python: <code dir="ltr">hashlib.md5()</code> على بايتات الملف.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>افحص بهذا الترتيب: البيانات ثم النتيجة ثم البرنامج. فالفرق الأول يفسّر ما بعده.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 3</summary>
  <p>يناسب هامش السماح النسبي القيم الكبيرة، ويناسب المطلق القيم القريبة من 0. استخدم الأكبر منهما.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <p>يأتي الحل بعد شيفرة البداية ويستعمل كائناتها.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>record &lt;- function(f) list(
  data = unname(tools::md5sum(f)),
  software = R.version.string,
  result = analyse(f))
verify &lt;- function(old, new, tol = 1e-8) {
  if (old$data != new$data) return("data changed")
  close &lt;- abs(new$result - old$result) &lt;= tol * pmax(1, abs(old$result))
  if (!isTRUE(all(close))) return("result changed")    # also for NA
  if (old$software != new$software) return("same result, other software")
  "nothing changed"
}

old &lt;- record(f)
verify(old, record(f))

new &lt;- record(f)                       # as if from another version of R
new$software &lt;- "R version 9.9.9"
new$result &lt;- new$result + 1e-13
verify(old, new)

new$result["sd"] &lt;- old$result["sd"] * sqrt(4 / 5)   # divisor n
verify(old, new)

writeLines(c("x", 4.1, 5.3, 6.3, 7.7, 8.4), f)
verify(old, record(f))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] "nothing changed"
[1] "same result, other software"
[1] "result changed"
[1] "data changed"</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import hashlib
import math

def record(f):
    return {"data": hashlib.md5(f.read_bytes()).hexdigest(),
            "software": np.__version__,
            "result": analyse(f)}

def verify(old, new, tol=1e-8):
    if old["data"] != new["data"]:
        return "data changed"
    for k, v in old["result"].items():
        close = abs(new["result"][k] - v) &lt;= tol * max(1, abs(v))
        if not close:                  # also true for a missing value
            return "result changed"
    if old["software"] != new["software"]:
        return "same result, other software"
    return "nothing changed"

old = record(f)
print(verify(old, record(f)))

new = record(f)                        # as if from another version
new["software"] = "9.9.9"
new["result"]["mean"] += 1e-13
print(verify(old, new))

new["result"]["sd"] *= math.sqrt(4 / 5)              # divisor n
print(verify(old, new))

f.write_text("x\n4.1\n5.3\n6.3\n7.7\n8.4\n")
print(verify(old, record(f)))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>nothing changed
same result, other software
result changed
data changed</code></pre>
    </div>
  </div>
  <p>يغيّر الاستدعاء الثاني المتوسط بمقدار 0.0000000000001، ويعدّ البرنامج النتيجة هي نفسها. ويغيّر الاستدعاء الثالث الانحراف المعياري بنحو 11%، ويبلّغ البرنامج عن ذلك. ويجد الاستدعاء الأخير الرقم المتغير في الملف قبل أن يقارن أي نتيجة.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
  <li>ظهرت الإجابات الأربع بهذا الترتيب: لم يتغير شيء؛ النتيجة نفسها مع برنامج آخر؛ تغيّرت النتيجة؛ تغيّرت البيانات؛</li>
  <li>بلّغ البرنامج عن قيمة مفقودة في النتيجة الجديدة بوصفها تغيّرًا.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">ما لا تبيّنه البصمة</p>
  <p>تثبت البصمة أن الملف هو نفسه كما كان، لا أنه صحيح. وتكفي <span dir="ltr" style="white-space:nowrap">MD5</span> لملاحظة التغيّرات غير المقصودة. لكنها ليست آمنة أمام من يريد خداعك؛ فاستخدم لهذا الغرض <span dir="ltr" style="white-space:nowrap">SHA-256</span>. واحفظ السجل في مجلد النتيجة نفسه، وتحت نظام إدارة الإصدارات إن كنت تستخدمه.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> اجعل المتوسط في السجل الجديد قيمة مفقودة. هل تلاحظ دالتك ذلك؟</li>
  <li><strong>كلتاهما:</strong> احفظ الملف بنهايات أسطر Windows. الأعداد هي نفسها. ماذا تقول البصمة؟</li>
  <li><strong>R:</strong> تسرد <code dir="ltr">sessionInfo()</code> إصدارات جميع الحزم. <strong>Python:</strong> تعطي <code dir="ltr">importlib.metadata.version()</code> إصدار حزمة واحدة. أضف ما يحتاج إليه تحليلك.</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">Sandve GK, Nekrutenko A, Taylor J, Hovig E (2013). Ten simple rules for reproducible computational research. <em>PLoS Computational Biology</em> 9(10), e1003285.</li>
  <li lang="en" dir="ltr">Wilson G, Bryan J, Cranston K, Kitzes J, Nederbragt L, Teal TK (2017). Good enough practices in scientific computing. <em>PLoS Computational Biology</em> 13(6), e1005510.</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/advanced/reproducibility/independent-random-streams/">→ السابق: التمرين 12.2، بذرة واحدة لا تكفي</a>
    <a class="btn" href="/ar/code-lab/advanced/">تمارين المستوى المتقدم ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
