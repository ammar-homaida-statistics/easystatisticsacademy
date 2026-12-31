---
layout: default
title: "القيمة الاحتمالية ليست صفرًا أبدًا — مختبر البرمجة، التمرين 11.2"
seo_title: "تمرين 11.2 في R وPython: اختبار التباديل"
description: "تمرين متقدم في R وPython: اكتب اختبار تباديل دقيقًا وآخر عشوائيًا، وتجنب قيمة احتمالية صفرية، واكتشف خطأ تقريب يغيّر النتيجة."
permalink: /ar/code-lab/advanced/resampling/permutation-test/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-permutation-test
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المتقدم</span>
      <span class="badge">المجموعة 11 · إعادة المعاينة</span>
      <span class="badge">التمرين 11.2</span>
    </div>
    <h1>التمرين 11.2 — القيمة الاحتمالية ليست صفرًا أبدًا</h1>
    <p><a href="/code-lab/advanced/resampling/permutation-test/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">لا يحتاج اختبار التباديل إلا إلى بضعة أسطر. ويحدد تفصيلان صحة قيمته الاحتمالية: كيف تعدّ، وكيف تقارن الأعداد العشرية.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="3 من 3" dir="ltr">★★★</span> · الزمن: 40 دقيقة · المتطلبات: التمارين 4.3 و8.1 و11.1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy</li>
      <li>اختبار التباديل</li>
      <li>القيمة الاحتمالية</li>
      <li>الفاصلة العائمة</li>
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
  <li>سرد جميع تقسيمات مجموعتين صغيرتين وحساب قيمة احتمالية دقيقة؛</li>
  <li>تقدير القيمة نفسها من تقسيمات عشوائية من دون الحصول على صفر؛</li>
  <li>مقارنة نتائج الفاصلة العائمة بهامش سماح.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">كل قيمة في المجموعة الأولى أكبر من كل قيمة في الثانية. يخلط البرنامج القيم الاثنتي عشرة 200 مرة. ماذا يطبع، وهل يمكن أن يكون ذلك هو القيمة الاحتمالية؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>a &lt;- c(31, 33, 34, 36, 38, 41)
b &lt;- c(20, 22, 23, 25, 26, 28)
observed &lt;- mean(a) - mean(b)
pool &lt;- c(a, b)
set.seed(11)
null &lt;- replicate(200, {
  s &lt;- sample(pool)
  mean(s[1:6]) - mean(s[7:12])
})
mean(abs(null) &gt;= abs(observed))</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np

a = np.array([31, 33, 34, 36, 38, 41])
b = np.array([20, 22, 23, 25, 26, 28])
observed = a.mean() - b.mean()
pool = np.concatenate([a, b])
rng = np.random.default_rng(11)
null = []
for _ in range(200):
    s = rng.permutation(pool)
    null.append(s[:6].mean() - s[6:].mean())
print(float(np.mean(np.abs(null) &gt;= abs(observed))))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>لم يبلغ أي من الخلطات الـ 200 هنا تطرف البيانات، فالنسبة 0. لكن القيمة الاحتمالية لا يمكن أن تكون 0: فالتقسيم المشاهد نفسه واحد من 924 تقسيمًا ممكنًا، وصورته المعكوسة واحد آخر. والقيمة الاحتمالية الدقيقة هي <span dir="ltr" style="white-space:nowrap">2/924 = 0.0022</span>.</p>
    <p><strong>R:</strong></p>
<pre class="clab-output"><code>[1] 0</code></pre>
    <p><strong>Python:</strong></p>
<pre class="clab-output"><code>0.0</code></pre>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>إذا لم تكن لتسميات المجموعتين أهمية، كان كل تقسيم للقيم المجمّعة إلى مجموعتين بهذين الحجمين متساوي الاحتمال. والقيمة الاحتمالية هي <strong>نسبة جميع التقسيمات</strong> التي لا يقل فرقها عن الفرق المشاهد.</p>
<p>ومع المجموعات الصغيرة يمكنك سرد جميع التقسيمات. ومع المجموعات الأكبر تسحب عددًا B من التقسيمات العشوائية <strong>وتعدّ التقسيم المشاهد معها</strong>: <span dir="ltr" style="white-space:nowrap">p = (count + 1)/(B + 1)</span>. وهذه القيمة لا تكون 0 أبدًا.</p>
<p>وتتساوى تقسيمات كثيرة مع الفرق المشاهد. وفي الأعداد العشرية قد يختلف فرقان متساويان في الرقم الأخير، وهما هنا <span dir="ltr" style="white-space:nowrap">0.48</span> و<span dir="ltr" style="white-space:nowrap">0.4800000000000002</span>. وعندئذ تُسقط المقارنة <code dir="ltr">&gt;=</code> حالات تعادل. فاطرح من القيمة المشاهدة <strong>هامش سماح</strong> صغيرًا جدًا.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">اكتب اختبارًا دقيقًا وآخر عشوائيًا</p>
  <p>اكتب للمجموعتين أدناه الدالة <code dir="ltr">perm_exact()</code> التي تستعمل جميع التقسيمات وعددها 252، والدالة <code dir="ltr">perm_random()</code> التي تستعمل 9999 تقسيمًا عشوائيًا. قارن الفروق المطلقة بين المتوسطين. ثم اختبر: يجب ألا يغيّر ضرب جميع القيم في 10 القيمة الاحتمالية الدقيقة.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>a &lt;- c(1.1, 1.5, 1.7, 1.8, 2.1)
b &lt;- c(0.9, 1.0, 1.2, 1.3, 1.4)
# Your code: perm_exact &lt;- function(a, b) { ... }
# Your code: perm_random &lt;- function(a, b, B = 9999) { ... }</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>a = np.array([1.1, 1.5, 1.7, 1.8, 2.1])
b = np.array([0.9, 1.0, 1.2, 1.3, 1.4])
# Your code: def perm_exact(a, b): ...
# Your code: def perm_random(a, b, rng, B=9999): ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>في R: تسرد <code dir="ltr">combn(10, 5)</code> مواضع المجموعة الأولى. وفي Python: <code dir="ltr">itertools.combinations(range(10), 5)</code>.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>اكتب دالة صغيرة واحدة تأخذ المواضع وتعيد الفرق المطلق، واستعملها للتقسيم المشاهد أيضًا.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 3</summary>
  <p>إذا فشل اختبار الضرب في 10، فاطبع عدد التقسيمات المحسوبة: 10 أم 12؟</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>perm_exact &lt;- function(a, b) {
  pool &lt;- c(a, b)
  n &lt;- length(a)
  gap &lt;- function(i) abs(mean(pool[i]) - mean(pool[-i]))
  null &lt;- combn(length(pool), n, gap)
  c(p = mean(null &gt;= gap(seq_len(n)) - 1e-9), splits = length(null))
}
perm_random &lt;- function(a, b, B = 9999) {
  pool &lt;- c(a, b)
  n &lt;- length(a)
  gap &lt;- function(i) abs(mean(pool[i]) - mean(pool[-i]))
  null &lt;- replicate(B, gap(sample(length(pool), n)))
  (sum(null &gt;= gap(seq_len(n)) - 1e-9) + 1) / (B + 1)
}

a &lt;- c(1.1, 1.5, 1.7, 1.8, 2.1)
b &lt;- c(0.9, 1.0, 1.2, 1.3, 1.4)
r &lt;- perm_exact(a, b)
r[["splits"]]
round(r[["p"]], 4)
all.equal(r[["p"]], perm_exact(10 * a, 10 * b)[["p"]])
set.seed(11)
round(perm_random(a, b), 3)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 252
[1] 0.0476
[1] TRUE
[1] 0.047</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>from itertools import combinations
import numpy as np

def gap(pool, i):
    inside = np.zeros(len(pool), dtype=bool)
    inside[list(i)] = True
    return abs(pool[inside].mean() - pool[~inside].mean())

def perm_exact(a, b):
    pool, n = np.concatenate([a, b]), len(a)
    null = np.array([gap(pool, i) for i in combinations(range(len(pool)), n)])
    return float(np.mean(null &gt;= gap(pool, range(n)) - 1e-9)), len(null)

def perm_random(a, b, rng, B=9999):
    pool, n = np.concatenate([a, b]), len(a)
    null = np.array([gap(pool, rng.permutation(len(pool))[:n]) for _ in range(B)])
    return (np.sum(null &gt;= gap(pool, range(n)) - 1e-9) + 1) / (B + 1)

a = np.array([1.1, 1.5, 1.7, 1.8, 2.1])
b = np.array([0.9, 1.0, 1.2, 1.3, 1.4])
p, splits = perm_exact(a, b)
print(splits)
print(round(p, 4))
print(p == perm_exact(10 * a, 10 * b)[0])
print(round(float(perm_random(a, b, np.random.default_rng(11))), 3))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>252
0.0476
True
0.049</code></pre>
    </div>
  </div>
  <p>لا يقل تطرف 12 تقسيمًا من 252 عن تطرف البيانات، إذن <span dir="ltr" style="white-space:nowrap">p = 12/252 = 0.0476</span>. ومن دون هامش السماح لا يعدّ البرنامجان إلا 10 ويعطيان 0.0397، ويفشل اختبار الضرب في 10. وتقترب النسخة العشوائية من القيمة الدقيقة، وتختلف قليلًا بين R وPython.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
  <li>كانت القيمة الاحتمالية الدقيقة 0.0476؛</li>
  <li>لم يغيّر الضرب في 10 شيئًا؛</li>
  <li>وقعت القيمة العشوائية بين 0.041 و0.054، ولم يكن ممكنًا أن تكون 0.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">ما يفترضه الاختبار</p>
  <p>التقرير الذي يذكر <span dir="ltr" style="white-space:nowrap">p = 0</span> خاطئ، وفي دراسة فيها آلاف الاختبارات تنجو هذه الأصفار من كل تصحيح للاختبارات المتعددة. وللاختبار افتراض أيضًا: تحت الفرضية الصفرية يجب أن تكون القيم قابلة للتبادل بين المجموعتين. فإذا أمكن أن تختلف المجموعتان في التشتت، لم تدل القيمة الاحتمالية الصغيرة بالضرورة على اختلاف المتوسطين.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> احسب قيمة احتمالية أحادية الطرف. لماذا تساوي هنا نصف القيمة ثنائية الطرف تمامًا؟</li>
  <li><strong>Python:</strong> قارن نتيجتك بالدالة <code dir="ltr">scipy.stats.permutation_test()</code>. كيف يصف توثيقها حالات التعادل؟</li>
  <li><strong>كلتاهما:</strong> كم تقسيمًا يوجد لمجموعتين حجم كل منهما 20؟ ولماذا نحتاج إلى نسخة عشوائية؟</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">Phipson B, Smyth GK (2010). Permutation p-values should never be zero: calculating exact p-values when permutations are randomly drawn. <em>Statistical Applications in Genetics and Molecular Biology</em> 9(1), Article 39.</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/advanced/resampling/bootstrap-interval/">→ السابق: التمرين 11.1، أعد المعاينة مع الإرجاع</a>
    <a class="btn" href="/ar/code-lab/advanced/resampling/cluster-bootstrap/">التالي: التمرين 11.3، أعد معاينة الصفوف الدراسية لا الطلاب ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
