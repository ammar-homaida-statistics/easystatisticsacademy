---
layout: default
title: "تطابق واحد لا يكفي: المقارنة بمرجع — مختبر البرمجة، التمرين 8.3"
seo_title: "تمرين 8.3 في R وPython: مقارنة دالتك بمرجع"
description: "تمرين متوسط في R وPython: قارن اختبار ويلش الذي تكتبه مع t.test() وSciPy على مئات مجموعات البيانات العشوائية، واكشف خطأ يخفيه مثال واحد."
permalink: /ar/code-lab/intermediate/testing/reference-check/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-reference-check
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المتوسط</span>
      <span class="badge">المجموعة 8 · اختبار الدوال</span>
      <span class="badge">التمرين 8.3</span>
    </div>
    <h1>التمرين 8.3 — تطابق واحد لا يكفي: المقارنة بمرجع</h1>
    <p><a href="/code-lab/intermediate/testing/reference-check/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">حين توجد دالة موثوقة فقارن دالتك بها. قد تتفقان في مجموعة بيانات واحدة مصادفةً، فاستعمل مجموعات كثيرة ومختلفة.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="2 من 3" dir="ltr">★★☆</span> · الزمن: 30 دقيقة · المتطلبات: التمارين 7.1 و8.1 و8.2</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy · SciPy</li>
      <li>الاختبار</li>
      <li>الدالة المرجعية</li>
      <li>اختبار ويلش</li>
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
  <li>مقارنة دالة بتنفيذ موثوق؛</li>
  <li>إنشاء بيانات اختبار عشوائية تتغير في كل جانب مهم؛</li>
  <li>عرض أكبر فرق بدلًا من مقارنة واحدة.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">ينبغي أن تعطي هذه الدالة القيمة الاحتمالية لاختبار ويلش. لكنها تستعمل درجات حرية خاطئة، <span dir="ltr" style="white-space:nowrap">n₁ + n₂ − 2</span>. هل تتفق مع المرجع في هذه البيانات؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>my_p &lt;- function(x, y) {
  se &lt;- sqrt(var(x) / length(x) + var(y) / length(y))
  t &lt;- (mean(x) - mean(y)) / se
  2 * pt(-abs(t), df = length(x) + length(y) - 2)
}

x &lt;- c(1, 2, 3)
y &lt;- c(4, 5, 6)
all.equal(my_p(x, y), t.test(x, y)$p.value)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
from scipy import stats

def my_p(x, y):
    se = np.sqrt(np.var(x, ddof=1) / len(x) + np.var(y, ddof=1) / len(y))
    t = (np.mean(x) - np.mean(y)) / se
    return 2 * stats.t.sf(abs(t), df=len(x) + len(y) - 2)

x, y = [1, 2, 3], [4, 5, 6]
reference = stats.ttest_ind(x, y, equal_var=False).pvalue
print(bool(np.isclose(my_p(x, y), reference)))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>نعم. في كل مجموعة ثلاث قيم، والتباين فيهما واحد. وفي هذه الحالة الخاصة تساوي درجات حرية ويلش بالضبط <span dir="ltr" style="white-space:nowrap">n₁ + n₂ − 2 = 4</span>، فتعطي الدالة الخاطئة الجواب الصحيح. المثال يخفي الخطأ.</p>
    <p><strong>R:</strong></p>
<pre class="clab-output"><code>[1] TRUE</code></pre>
    <p><strong>Python:</strong></p>
<pre class="clab-output"><code>True</code></pre>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p><strong>المرجع</strong> تنفيذ يستعمله كثيرون ويفحصونه، مثل <code dir="ltr">t.test()</code> في R أو <code dir="ltr">scipy.stats.ttest_ind()</code> في Python. وينبغي أن تتفق دالتك معه في حدود خطأ التقريب.</p>
<p>غيّر كل ما تعتمد عليه الصيغة: وهو هنا حجما العيّنتين والانحرافان المعياريان والفرق بين المتوسطين. فالأمثلة المتوازنة أو المتساوية أو ذات الأعداد المدوّرة هي التي تتفق فيها الصيغ المختلفة.</p>
<p>لخّص بـ<strong>أكبر</strong> فرق. فالمتوسط يخفي حالة سيئة واحدة بين 500. وفي القيم الاحتمالية لا يكون أكبر فرق دون <span dir="ltr" style="white-space:nowrap">10<sup>−10</sup></span> إلا تقريبًا. واضبط بذرة حتى يمكن العثور على الحالة الفاشلة مرة أخرى.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">خمسمئة مقارنة</p>
  <p>اكتب القيمة الاحتمالية الصحيحة لاختبار ويلش. حين يكون <span dir="ltr" style="white-space:nowrap">aᵢ = sᵢ²/nᵢ</span> تكون درجات الحرية <span dir="ltr">(a₁ + a₂)² / (a₁²/(n₁ − 1) + a₂²/(n₂ − 1))</span>. ثم اكتب <code dir="ltr">largest_gap(f)</code>: اسحب 500 زوج من العيّنات الطبيعية بأحجام من 3 إلى 30، وانحرافات معيارية من 0.5 إلى 5، ومتوسطين 0 و1، وأعد أكبر فرق بين <code dir="ltr">f</code> والمرجع. وطبّقها على الدالة الخاطئة والدالة الصحيحة بالبذرة 147.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>p_wrong &lt;- function(x, y) {
  se &lt;- sqrt(var(x) / length(x) + var(y) / length(y))
  t &lt;- (mean(x) - mean(y)) / se
  2 * pt(-abs(t), df = length(x) + length(y) - 2)
}

# Your code: p_right &lt;- function(x, y) { ... }</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import numpy as np
from scipy import stats

# Your code: def p_right(x, y): ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>في R يكون <code dir="ltr">t.test(x, y)</code> اختبار ويلش افتراضيًا. وفي SciPy يجب أن تكتب <code dir="ltr">equal_var=False</code>.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>الحجم العشوائي من 3 إلى 30 هو <code dir="ltr">sample(3:30, 1)</code> في R و<code dir="ltr">rng.integers(3, 31)</code> في NumPy، حيث لا يدخل الطرف الأعلى.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 3</summary>
  <p>مرّر الدالة وسيطًا كما في التمرين 8.1، حتى تختبر الحلقة نفسها النسختين.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>p_wrong &lt;- function(x, y) {
  se &lt;- sqrt(var(x) / length(x) + var(y) / length(y))
  t &lt;- (mean(x) - mean(y)) / se
  2 * pt(-abs(t), df = length(x) + length(y) - 2)
}
p_right &lt;- function(x, y) {
  a &lt;- var(x) / length(x)
  b &lt;- var(y) / length(y)
  t &lt;- (mean(x) - mean(y)) / sqrt(a + b)
  df &lt;- (a + b)^2 / (a^2 / (length(x) - 1) + b^2 / (length(y) - 1))
  2 * pt(-abs(t), df)
}
largest_gap &lt;- function(f, reps = 500) {
  gaps &lt;- replicate(reps, {
    x &lt;- rnorm(sample(3:30, 1), mean = 0, sd = runif(1, 0.5, 5))
    y &lt;- rnorm(sample(3:30, 1), mean = 1, sd = runif(1, 0.5, 5))
    abs(f(x, y) - t.test(x, y)$p.value)
  })
  max(gaps)
}

set.seed(147)
largest_gap(p_wrong) &gt; 0.01
largest_gap(p_right) &lt; 1e-10</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] TRUE
[1] TRUE</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
from scipy import stats

def p_wrong(x, y):
    se = np.sqrt(np.var(x, ddof=1) / len(x) + np.var(y, ddof=1) / len(y))
    t = (np.mean(x) - np.mean(y)) / se
    return 2 * stats.t.sf(abs(t), df=len(x) + len(y) - 2)

def p_right(x, y):
    a = np.var(x, ddof=1) / len(x)
    b = np.var(y, ddof=1) / len(y)
    t = (np.mean(x) - np.mean(y)) / np.sqrt(a + b)
    df = (a + b)**2 / (a**2 / (len(x) - 1) + b**2 / (len(y) - 1))
    return 2 * stats.t.sf(abs(t), df)

def largest_gap(f, rng, reps=500):
    gaps = []
    for _ in range(reps):
        x = rng.normal(0, rng.uniform(0.5, 5), size=rng.integers(3, 31))
        y = rng.normal(1, rng.uniform(0.5, 5), size=rng.integers(3, 31))
        gaps.append(abs(f(x, y) - stats.ttest_ind(x, y, equal_var=False).pvalue))
    return float(max(gaps))

rng = np.random.default_rng(147)
print(largest_gap(p_wrong, rng) &gt; 0.01)
print(largest_gap(p_right, rng) &lt; 1e-10)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>True
True</code></pre>
    </div>
  </div>
  <p>بهاتين البذرتين يبلغ أكبر فرق للدالة الخاطئة نحو 0.12 في R و0.10 في Python، وهو يكفي لتغيير الاستنتاج. وتختلف الدالة الصحيحة عن المرجع بأقل من <span dir="ltr" style="white-space:nowrap">10<sup>−15</sup></span>.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
  <li>أظهرت الدالة الخاطئة أكبر فرق يزيد بوضوح على 0.01؛</li>
  <li>كان أكبر فرق للدالة الصحيحة دون <span dir="ltr" style="white-space:nowrap">10<sup>−10</sup></span>؛</li>
  <li>قادت بذرة ثانية إلى الاستنتاجين نفسيهما.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">يجب أن يجيب المرجع عن السؤال نفسه</p>
  <p>قد تختلف دالتان صحيحتان لأن إعداداتهما الافتراضية مختلفة: القاسم n أو <span dir="ltr" style="white-space:nowrap">n − 1</span>، والتباينان متساويان أو غير متساويين، وطرف واحد أو طرفان، وتصحيح الاستمرارية. فإذا لم يكن الفرق ضئيلًا جدًا فقارن أولًا بين التعريفين في صفحتي المساعدة. وبعد ذلك فقط ابحث عن خطأ في الشيفرة.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> اجعل لكل العيّنات الحجم نفسه والانحراف المعياري نفسه. كم يبلغ فرق الدالة الخاطئة الآن؟</li>
  <li><strong>كلتاهما:</strong> أعد أيضًا مجموعة البيانات ذات أكبر فرق. ما الذي يميزها؟</li>
  <li><strong>كلتاهما:</strong> يشرح درس <a href="/ar/inference/classical-tests/two-sample-t-test-independent/">اختبار t لعيّنتين</a> متى نحتاج إلى نسخة ويلش.</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?t.test</code>.</li>
  <li lang="en" dir="ltr">SciPy documentation. <em>scipy.stats.ttest_ind</em>. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html</li>
  <li lang="en" dir="ltr">Welch BL (1947). The generalization of ‘Student’s’ problem when several different population variances are involved. <em>Biometrika</em> 34(1–2), 28–35.</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/intermediate/testing/edge-cases/">→ السابق: التمرين 8.2، الحالات الحدّية</a>
    <a class="btn" href="/ar/code-lab/intermediate/linear-algebra/normal-equations-or-qr/">التالي: التمرين 9.1، المعادلات الطبيعية أم QR ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
