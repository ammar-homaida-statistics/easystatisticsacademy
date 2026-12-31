---
layout: default
title: "أعد المعاينة مع الإرجاع — مختبر البرمجة، التمرين 11.1"
seo_title: "تمرين 11.1 في R وPython: فترة بوتستراب"
description: "تمرين متقدم في R وPython: اكتب فترة بوتستراب المئينية، وتحقق من خطئها المعياري بقيمة دقيقة، وانظر ماذا يحدث من دون إرجاع."
permalink: /ar/code-lab/advanced/resampling/bootstrap-interval/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-bootstrap-interval
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المتقدم</span>
      <span class="badge">المجموعة 11 · إعادة المعاينة</span>
      <span class="badge">التمرين 11.1</span>
    </div>
    <h1>التمرين 11.1 — أعد المعاينة مع الإرجاع</h1>
    <p><a href="/code-lab/advanced/resampling/bootstrap-interval/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">تحتاج طريقة بوتستراب إلى وسيط واحد يسهل نسيانه. ومن دونه يعمل البرنامج ويكون كل عدم يقين صفرًا.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="2 من 3" dir="ltr">★★☆</span> · الزمن: 35 دقيقة · المتطلبات: التمرينان 7.1 و7.3</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy, SciPy</li>
      <li>بوتستراب</li>
      <li>الخطأ المعياري</li>
      <li>الفترة المئينية</li>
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
  <li>سحب عيّنات بوتستراب من الحجم نفسه مع الإرجاع؛</li>
  <li>التحقق من خطأ بوتستراب المعياري بقيمة دقيقة؛</li>
  <li>حساب فترة مئينية وذكر نقطة ضعفها.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">اثنا عشر زمن انتظار بالدقائق. يسحب البرنامج 2000 عيّنة ويطبع الانحراف المعياري لمتوسطاتها. ماذا يطبع؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>x &lt;- c(3, 4, 4, 5, 6, 7, 8, 9, 12, 15, 21, 38)
set.seed(11)
means &lt;- replicate(2000, mean(sample(x)))
round(sd(means), 6)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np

x = np.array([3, 4, 4, 5, 6, 7, 8, 9, 12, 15, 21, 38])
rng = np.random.default_rng(11)
means = [rng.permutation(x).mean() for _ in range(2000)]
print(round(float(np.std(means, ddof=1)), 6))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>تحتوي كل عيّنة على القيم الاثنتي عشرة كلها بترتيب آخر، فكل متوسط يساوي 11 ولا يتغير شيء. فالدالة <code dir="ltr">sample(x)</code> في R والدالة <code dir="ltr">permutation(x)</code> في NumPy تسحبان من دون إرجاع.</p>
    <p><strong>R:</strong></p>
<pre class="clab-output"><code>[1] 0</code></pre>
    <p><strong>Python:</strong></p>
<pre class="clab-output"><code>0.0</code></pre>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>تستعمل طريقة بوتستراب العيّنة بديلًا عن المجتمع. فتسحب منها عيّنات جديدة من <strong>الحجم نفسه n</strong>، <strong>مع الإرجاع</strong>، وتنظر كم تتغير الإحصاءة.</p>
<p>وفي حالة المتوسط نعرف الإجابة من دون أي محاكاة. فتباين السحبة الواحدة من البيانات هو <span dir="ltr" style="white-space:nowrap">Σ(x − x̄)²/n</span>، ولذلك يقترب خطأ بوتستراب المعياري للمتوسط من <span dir="ltr" style="white-space:nowrap">√(Σ(x − x̄)²)/n</span>. وهو المقدار المعتاد <span dir="ltr" style="white-space:nowrap">s/√n</span> مضروبًا في <span dir="ltr" style="white-space:nowrap">√((n − 1)/n)</span>. اختبر به دالتك قبل أن تثق بها مع إحصاءة لا صيغة لها، مثل الوسيط.</p>
<p>وتأخذ <strong>الفترة المئينية</strong> المئينين 2.5% و97.5% من قيم بوتستراب.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">اكتب الدالة <span dir="ltr">boot_ci()</span></p>
  <p>اكتب الدالة <code dir="ltr">boot_ci(x, stat)</code> التي تعيد خطأ بوتستراب المعياري والفترة المئينية 95% من 10,000 عيّنة. اختبر الخطأ المعياري للمتوسط بالقيمة الدقيقة (يجب أن يقل الفرق عن 3%). ثم قارن فترة المتوسط بفترة t، واحسب فترة للوسيط.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>x &lt;- c(3, 4, 4, 5, 6, 7, 8, 9, 12, 15, 21, 38)
# Your code: boot_ci &lt;- function(x, stat, B = 10000, level = 0.95) { ... }</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>x = np.array([3, 4, 4, 5, 6, 7, 8, 9, 12, 15, 21, 38])
# Your code: def boot_ci(x, stat, rng, B=10000, level=0.95): ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>أي وسيط يجعل <code dir="ltr">sample()</code> في R أو <code dir="ltr">rng.choice()</code> في NumPy تسحب مع الإرجاع؟</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>مرّر الدالة نفسها: يمكن أن تكون <code dir="ltr">stat(…)</code> هي <code dir="ltr">mean</code> أو <code dir="ltr">median</code>.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 3</summary>
  <p>مع المستوى 0.95 يكون في كل طرف 0.025. استعمل <code dir="ltr">quantile()</code> أو <code dir="ltr">np.quantile()</code>.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>boot_ci &lt;- function(x, stat, B = 10000, level = 0.95) {
  values &lt;- replicate(B, stat(sample(x, replace = TRUE)))
  tail &lt;- (1 - level) / 2
  list(se = sd(values), ci = quantile(values, c(tail, 1 - tail), names = FALSE))
}

x &lt;- c(3, 4, 4, 5, 6, 7, 8, 9, 12, 15, 21, 38)
n &lt;- length(x)
set.seed(11)
b &lt;- boot_ci(x, mean)
exact &lt;- sqrt(sum((x - mean(x))^2)) / n
round(c(b$se, exact), 3)
abs(b$se / exact - 1) &lt; 0.03
round(b$ci, 1)
round(t.test(x)$conf.int[1:2], 1)
round(boot_ci(x, median)$ci, 1)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 2.746 2.761
[1] TRUE
[1]  6.4 17.0
[1]  4.7 17.3
[1]  4.5 13.5</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
from scipy import stats

def boot_ci(x, stat, rng, B=10000, level=0.95):
    x = np.asarray(x)
    values = np.array([stat(rng.choice(x, size=len(x), replace=True)) for _ in range(B)])
    tail = (1 - level) / 2
    return values.std(ddof=1), np.quantile(values, [tail, 1 - tail])

x = np.array([3, 4, 4, 5, 6, 7, 8, 9, 12, 15, 21, 38])
n = len(x)
rng = np.random.default_rng(11)
se, ci = boot_ci(x, np.mean, rng)
exact = np.sqrt(((x - x.mean()) ** 2).sum()) / n
print(round(float(se), 3), round(float(exact), 3))
print(bool(abs(se / exact - 1) &lt; 0.03))
print(ci.round(1))
print(np.round(stats.t.interval(0.95, n - 1, x.mean(), stats.sem(x)), 1))
print(boot_ci(x, np.median, rng)[1].round(1))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>2.77 2.761
True
[ 6.4 17.2]
[ 4.7 17.3]
[ 4.5 13.5]</code></pre>
    </div>
  </div>
  <p>القيمة الدقيقة 2.761، ويقترب منها البرنامجان. والفترة المئينية للمتوسط (نحو 6.4 إلى 17) أقصر من فترة t (من 4.7 إلى 17.3). وليس الأقصر أفضل هنا: فمع 12 قيمة تغطي الفترة المئينية المتوسط في أقل من 95% من الحالات.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
  <li>كان الخطأ المعياري للمتوسط بين 2.68 و2.84؛</li>
  <li>كانت فترة الوسيط من 4.5 إلى 13.5 أو قريبة جدًا منها؛</li>
  <li>أصبح الخطأ المعياري 0 من دون إرجاع.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">زيادة العيّنات المعادة لا تضيف بيانات</p>
  <p>عشرة أمثال عيّنات بوتستراب تجعل نتيجة البرنامج تتكرر بعدد أكبر من الأرقام، لكنها لا تصلح عيّنة صغيرة أو متحيزة. ويعرض درس <a href="/ar/applied-statistics/reporting/transparency-and-reproducibility/">الشفافية وقابلية إعادة الإنتاج</a> التغطية عند <span dir="ltr" style="white-space:nowrap">n = 12</span>: نحو 91% للبيانات الطبيعية و87% للبيانات الأسية.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> استعمل <code dir="ltr">max</code> إحصاءةً. لماذا لا تتجاوز أي قيمة من قيم بوتستراب 38، وماذا يعني ذلك للفترة؟</li>
  <li><strong>R:</strong> قارن نتيجتك بالدالتين <code dir="ltr">boot::boot()</code> و<code dir="ltr">boot::boot.ci()</code>. <strong>Python:</strong> قارنها بالدالة <code dir="ltr">scipy.stats.bootstrap()</code>.</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">Efron B, Tibshirani RJ (1993). <em>An Introduction to the Bootstrap</em>. Chapman &amp; Hall. Chapters 6 and 13.</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/intermediate/debugging/minimal-example/">→ السابق: التمرين 10.3، من 1000 صف إلى صفين: المثال الأصغر</a>
    <a class="btn" href="/ar/code-lab/advanced/resampling/permutation-test/">التالي: التمرين 11.2، القيمة الاحتمالية ليست صفرًا أبدًا ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
