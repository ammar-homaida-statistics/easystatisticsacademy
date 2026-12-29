---
layout: default
title: "هل تغطي فترة 95% نسبة 95% فعلًا؟ — مختبر البرمجة، التمرين 7.2"
seo_title: "تمرين 7.2 في R وPython: تغطية فترة الثقة بالمحاكاة"
description: "تمرين متوسط في R وPython: احسب بالمحاكاة تغطية فترة ثقة للمتوسط، وشاهد ما يكلفه استعمال 1.96 حين تكون العيّنة صغيرة."
permalink: /ar/code-lab/intermediate/simulation/interval-coverage/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-interval-coverage
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المتوسط</span>
      <span class="badge">المجموعة 7 · المحاكاة</span>
      <span class="badge">التمرين 7.2</span>
    </div>
    <h1>التمرين 7.2 — هل تغطي فترة <span dir="ltr" style="white-space:nowrap">95%</span> نسبة <span dir="ltr" style="white-space:nowrap">95%</span> فعلًا؟</h1>
    <p><a href="/code-lab/intermediate/simulation/interval-coverage/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">الوصف «<span dir="ltr" style="white-space:nowrap">95%</span>» ادعاء عن عيّنات كثيرة. وتبيّن محاكاة قصيرة هل تفي الفترة به.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="2 من 3" dir="ltr">★★☆</span> · الزمن: 30 دقيقة · المتطلبات: التمرينان 1.1 و7.1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy · SciPy</li>
      <li>فترات الثقة</li>
      <li>التغطية</li>
      <li>المصفوفات</li>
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
  <li>محاكاة عيّنات كثيرة دفعة واحدة في مصفوفة؛</li>
  <li>حساب تغطية فترة ثقة؛</li>
  <li>مقارنة التغطية الناتجة عن المحاكاة بقيمة مضبوطة.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">عيّنة من 5 قيم طبيعية التوزيع، وانحراف معياري مقدَّر، والفترة <span dir="ltr" style="white-space:nowrap">mean ± 1.96 × SE</span>. تعطي الشيفرة تغطيتها المضبوطة. هل هي أكبر من 0.95 أم أصغر؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>round(2 * pt(1.96, df = 4) - 1, 4)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>from scipy import stats

print(round(float(2 * stats.t.cdf(1.96, df=4) - 1), 4))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>أصغر. فمع انحراف معياري مقدَّر يتبع المتوسط المعياري توزيع t بعدد 4 من درجات الحرية. وذيوله أثقل من ذيول التوزيع الطبيعي، ولذلك تكون 1.96 أصغر من اللازم.</p>
    <p><strong>R:</strong></p>
<pre class="clab-output"><code>[1] 0.8784</code></pre>
    <p><strong>Python:</strong></p>
<pre class="clab-output"><code>0.8784</code></pre>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p><strong>تغطية</strong> الفترة هي نسبة العيّنات التي تحتوي فترتها على القيمة الحقيقية. وفي المحاكاة تختار القيمة الحقيقية بنفسك، فتستطيع فحص كل فترة.</p>
<p>ضع كل عيّنة في صف من مصفوفة. يعطي متوسط كل صف وانحرافه المعياري فترة واحدة للصف، وتعطي المقارنة بالمتوسط الحقيقي قيمة <code dir="ltr">TRUE</code> أو <code dir="ltr">FALSE</code> لكل صف. ومتوسط هذه القيم هو التغطية.</p>
<p>في R يطرح التعبير <code dir="ltr">x - m</code> متوسطات الصفوف بصورة صحيحة حين تكون في <code dir="ltr">m</code> قيمة لكل صف، لأن R تعيد التدوير نزولًا في الأعمدة. وتحتاج NumPy إلى <code dir="ltr">keepdims=True</code> للحساب نفسه.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">تغطية فترتين</p>
  <p>اكتب دالة <code dir="ltr">coverage(n, crit, reps)</code> تسحب عددًا قدره <code dir="ltr">reps</code> من العيّنات الطبيعية بحجم <code dir="ltr">n</code> ومتوسط 10 وانحراف معياري 2، وتبني لكل منها الفترة <span dir="ltr" style="white-space:nowrap">mean ± crit × s/√n</span>، وتعيد نسبة الفترات التي تحتوي على 10. قارن 1.96 بالقيمة الحرجة لتوزيع t عند <span dir="ltr" style="white-space:nowrap">n = 5</span>. استعمل 10,000 عيّنة والبذرة 142.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>n &lt;- 5
mu &lt;- 10
sigma &lt;- 2

# Your code: ...</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import numpy as np
from scipy import stats
n, mu, sigma = 5, 10, 2

# Your code: ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>تحتوي الفترة على μ بالضبط حين لا يزيد <span dir="ltr" style="white-space:nowrap">|mean − μ|</span> على نصف العرض. فلا تحتاج إلى الحدين معًا.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>R: استعمل <code dir="ltr">matrix(rnorm(n * reps, mu, sigma), nrow = reps)</code> ثم <code dir="ltr">rowMeans()</code>. Python: استعمل <code dir="ltr">rng.normal(mu, sigma, size=(reps, n))</code> و<code dir="ltr">axis=1</code>.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 3</summary>
  <p>القيمة الحرجة لتوزيع t هي <code dir="ltr">qt(0.975, n - 1)</code> في R و<code dir="ltr">stats.t.ppf(0.975, n - 1)</code> في SciPy.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>coverage &lt;- function(n, crit, reps, mu = 10, sigma = 2) {
  x &lt;- matrix(rnorm(n * reps, mu, sigma), nrow = reps)
  m &lt;- rowMeans(x)
  s &lt;- sqrt(rowSums((x - m)^2) / (n - 1))
  mean(abs(m - mu) &lt;= crit * s / sqrt(n))
}

set.seed(142)
coverage(5, 1.96, 10000)
coverage(5, qt(0.975, 4), 10000)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 0.8767
[1] 0.9528</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
from scipy import stats

def coverage(n, crit, reps, rng, mu=10, sigma=2):
    x = rng.normal(mu, sigma, size=(reps, n))
    m = x.mean(axis=1)
    s = x.std(axis=1, ddof=1)
    return float(np.mean(np.abs(m - mu) &lt;= crit * s / np.sqrt(n)))

rng = np.random.default_rng(142)
print(coverage(5, 1.96, 10_000, rng))
print(coverage(5, stats.t.ppf(0.975, 4), 10_000, rng))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>0.878
0.9505</code></pre>
    </div>
  </div>
  <p>القيمتان المضبوطتان 0.8784 مع 1.96 و0.95 مع القيمة الحرجة لتوزيع t. ولا تختلف عنهما قيم المحاكاة إلا بخطأ المحاكاة.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
  <li>غطّت الفترة ذات القيمة 1.96 في نحو <span dir="ltr" style="white-space:nowrap">88%</span> من المرات، بين 0.868 و0.889 في كل تشغيل تقريبًا؛</li>
  <li>غطّت فترة t في نحو <span dir="ltr" style="white-space:nowrap">95%</span> من المرات، بين 0.943 و0.957 في كل تشغيل تقريبًا؛</li>
  <li>لم تغيّر قيم أخرى للمتغيرين <code dir="ltr">mu</code> و<code dir="ltr">sigma</code> التغطية بأكثر من خطأ المحاكاة.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">الفترة الخاطئة تبدو كالصحيحة</p>
  <p>تُطبع الفترة ذات القيمة 1.96 مع <span dir="ltr" style="white-space:nowrap">n = 5</span> من دون أي تنبيه، ولا يمكن لأحد أن يرى من مجموعة بيانات واحدة أنها أقصر من اللازم. وبدلًا من <span dir="ltr" style="white-space:nowrap">5%</span> تخطئ المتوسط الحقيقي في <span dir="ltr" style="white-space:nowrap">12%</span> من العيّنات. وبالمحاكاة من حقيقة معروفة تُكتشف مثل هذه الأخطاء، في شيفرتك وفي شيفرة كتبها غيرك أو كتبتها أداة ذكاء اصطناعي.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> كرّر المقارنة عند <span dir="ltr" style="white-space:nowrap">n = 10</span> و30 و100. متى تصبح 1.96 جيدة بما يكفي في رأيك؟</li>
  <li><strong>كلتاهما:</strong> اسحب العيّنات من توزيع أسي متوسطه 1 وأبقِ فترة t. ماذا يحدث للتغطية عند <span dir="ltr" style="white-space:nowrap">n = 5</span>؟</li>
  <li><strong>كلتاهما:</strong> يشرح درس <a href="/ar/inference/confidence-intervals/ci-for-mean-sigma-unknown-t/">فترة الثقة للمتوسط (t)</a> من أين يأتي توزيع t.</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?qt</code> and <code dir="ltr">?rowSums</code>.</li>
  <li lang="en" dir="ltr">SciPy documentation. <em>scipy.stats.t</em>. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.t.html</li>
  <li lang="en" dir="ltr">Morris TP, White IR, Crowther MJ (2019). Using simulation studies to evaluate statistical methods. <em>Statistics in Medicine</em> 38(11), 2074–2102.</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/intermediate/simulation/random-seeds/">→ السابق: التمرين 7.1، البذور العشوائية</a>
    <a class="btn" href="/ar/code-lab/intermediate/simulation/monte-carlo-error/">التالي: التمرين 7.3، خطأ مونت كارلو ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
