---
layout: default
title: "بذرة واحدة لا تكفي — مختبر البرمجة، التمرين 12.2"
seo_title: "تمرين 12.2 في R وPython: تدفقات عشوائية مستقلة"
description: "تمرين متقدم في R وPython: أعطِ كل جزء من المحاكاة تدفقًا عشوائيًا خاصًا به، فلا يغيّر الترتيب ولا التشغيل المتوازي ولا سيناريو جديد أي نتيجة."
permalink: /ar/code-lab/advanced/reproducibility/independent-random-streams/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-independent-random-streams
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المتقدم</span>
      <span class="badge">المجموعة 12 · سير العمل القابل لإعادة الإنتاج</span>
      <span class="badge">التمرين 12.2</span>
    </div>
    <h1>التمرين 12.2 — بذرة واحدة لا تكفي</h1>
    <p><a href="/code-lab/advanced/reproducibility/independent-random-streams/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">تجعل البذرة في أول النص البرمجي النتائج قابلة للإعادة ما دام لا شيء فيه يتحرك. والتدفقات العشوائية المنفصلة تزيل هذا القيد.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="3 من 3" dir="ltr">★★★</span> · الزمن: 40 دقيقة · المتطلبات: التمارين 7.1 و7.2 و12.1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy</li>
      <li>التدفقات العشوائية</li>
      <li>المحاكاة</li>
      <li>التشغيل المتوازي</li>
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
  <li>شرح لماذا يربط مولّد واحد مشترك جميع أجزاء المحاكاة بعضها ببعض؛</li>
  <li>إعطاء كل سيناريو تدفقًا خاصًا به قابلًا للإعادة؛</li>
  <li>اختبار أن ترتيب السيناريوهات لا يهم.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">يحاكي نص برمجي دراسة بـ 10 حالات، وأخرى بـ 20، وثالثة بـ 40. ثم يُحذف السيناريو الأول مع البذرة نفسها. هل تبقى نتيجتا 20 و40 كما هما؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>study &lt;- function(n) mean(rexp(n))     # one simulated study
set.seed(12)
all_three &lt;- sapply(c(10, 20, 40), study)
set.seed(12)
last_two &lt;- sapply(c(20, 40), study)   # the first scenario is dropped
round(all_three, 3)
round(last_two, 3)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np

def study(n, rng):                     # one simulated study
    return rng.exponential(size=n).mean()

rng = np.random.default_rng(12)
all_three = [study(n, rng) for n in (10, 20, 40)]
rng = np.random.default_rng(12)
last_two = [study(n, rng) for n in (20, 40)]   # the first is dropped
print(np.round(all_three, 3))
print(np.round(last_two, 3))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>لا. يحصل سيناريو 20 حالة الآن على الأعداد العشوائية التي استخدمها سيناريو 10 حالات من قبل. فتتغير جميع النتائج اللاحقة، مع أن شيفرتها هي نفسها.</p>
    <p><strong>R:</strong></p>
<pre class="clab-output"><code>[1] 1.795 0.973 1.017
[1] 1.561 0.829</code></pre>
    <p><strong>Python:</strong></p>
<pre class="clab-output"><code>[1.388 1.035 1.001]
[1.026 1.135]</code></pre>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>ينتج المولّد متتابعة واحدة طويلة من الأعداد. فإذا سحبت منها جميع السيناريوهات، اعتمد كل منها على <strong>عدد الأعداد التي استُخدمت قبله</strong>. وعندئذ تغيّر إضافة سيناريو أو تبديل الترتيب أو التشغيل المتوازي كل شيء.</p>
<p>والعلاج هو <strong>تدفق</strong> واحد لكل سيناريو، يُبنى من البذرة الرئيسية ورقم السيناريو.</p>
<p>لا تستعمل <span dir="ltr" style="white-space:nowrap">seed + 1</span> و<span dir="ltr" style="white-space:nowrap">seed + 2</span> وهكذا. فمع البذرتين الرئيسيتين 12 و13 يشترك التشغيلان عندئذ في معظم تدفقاتهما. وتقبل NumPy قائمة مثل <span dir="ltr" style="white-space:nowrap">[scenario, seed]</span>. وفي R تتقدم الحزمة <code dir="ltr">parallel</code> مسافة بعيدة في متتابعة واحدة طويلة جدًا.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">تغطية لا تعتمد على الترتيب</p>
  <p>لبيانات أسية متوسطها 1، حاكِ تغطية فترة t بمستوى 95% للمتوسط مع 10 و20 و40 حالة، بعدد 2000 عيّنة لكل منها. أعطِ كل حجم عيّنة تدفقًا خاصًا به من البذرة الرئيسية 12. ثم شغّل الأحجام الثلاثة بترتيب معكوس، وشغّل الحجم 20 وحده. يجب أن تكون النتائج متطابقة.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>library(parallel)                      # part of R: nextRNGStream()
sizes &lt;- c(10, 20, 40)
# Your code: streams &lt;- function(seed, k) { ... }
# Your code: coverage &lt;- function(n, stream, reps = 2000) { ... }</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>from scipy import stats

sizes = (10, 20, 40)
# Your code: def stream(seed, i): ...
# Your code: def coverage(n, rng, reps=2000): ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>في R: <code dir="ltr">RNGkind("L'Ecuyer-CMRG")</code> ثم تعطي <code dir="ltr">nextRNGStream(.Random.seed)</code> بداية التدفق التالي.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>في R: تستخدم الدالة تدفقًا إذا أسندته إلى <code dir="ltr">.Random.seed</code> في البيئة العامة. وفي Python: مرّر مولّدًا بوصفه وسيطًا.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 3</summary>
  <p>قارن بالمساواة التامة. فقد يخفي هامش السماح الخطأ الذي تبحث عنه.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <p>يأتي الحل بعد شيفرة البداية ويستعمل كائناتها.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>library(parallel)
streams &lt;- function(seed, k) {
  RNGkind("L'Ecuyer-CMRG")
  set.seed(seed)
  s &lt;- list(.Random.seed)
  while (length(s) &lt; k) s &lt;- c(s, list(nextRNGStream(s[[length(s)]])))
  s
}
coverage &lt;- function(n, stream, reps = 2000) {
  assign(".Random.seed", stream, envir = globalenv())
  hit &lt;- replicate(reps, {
    x &lt;- rexp(n)
    abs(mean(x) - 1) &lt;= qt(0.975, n - 1) * sd(x) / sqrt(n)
  })
  mean(hit)
}

sizes &lt;- c(10, 20, 40)
s &lt;- streams(12, 3)
forward &lt;- sapply(1:3, function(i) coverage(sizes[i], s[[i]]))
backward &lt;- sapply(3:1, function(i) coverage(sizes[i], s[[i]]))
alone &lt;- coverage(sizes[2], s[[2]])
forward
identical(forward, rev(backward))      # the order does not matter
identical(forward[2], alone)           # nor do the other scenarios</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 0.904 0.910 0.931
[1] TRUE
[1] TRUE</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
from scipy import stats

def stream(seed, i):
    return np.random.default_rng([i, seed])

def coverage(n, rng, reps=2000):
    x = rng.exponential(size=(reps, n))
    half = stats.t.ppf(0.975, n - 1) * x.std(axis=1, ddof=1) / np.sqrt(n)
    return float(np.mean(np.abs(x.mean(axis=1) - 1) &lt;= half))

sizes = (10, 20, 40)
forward = [coverage(sizes[i], stream(12, i)) for i in (0, 1, 2)]
backward = [coverage(sizes[i], stream(12, i)) for i in (2, 1, 0)]
alone = coverage(sizes[1], stream(12, 1))
print(forward)
print(forward == backward[::-1])       # the order does not matter
print(forward[1] == alone)             # nor do the other scenarios</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[0.909, 0.918, 0.9315]
True
True</code></pre>
    </div>
  </div>
  <p>التغطية أقل من 95% لأن البيانات ملتوية، وهي ترتفع مع حجم العيّنة. وتعطي محاكاة طويلة بعدد 200,000 عيّنة القيم 90.0% و91.9% و93.2%. ومع 2000 عيّنة يبلغ الخطأ المعياري نحو 0.7 و0.6 و0.6 نقطة مئوية، فيتفق البرنامجان مع هذه القيم. أما الاختباران فمضبوطان: لم يعد الترتيب ولا الجيران يؤثران.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
  <li>وقعت القيم الثلاث قرب 0.90 و0.92 و0.93؛</li>
  <li>أعطى التشغيل المعكوس قيمًا متطابقة؛</li>
  <li>أعطى الحجم 20 وحده القيمة نفسها كما من قبل.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">متى ينقذ هذا دراسة؟</p>
  <p>كثيرًا ما تحصل دراسة محاكاة على سيناريو إضافي بعد التحكيم. ومع مولّد واحد مشترك يتغير كل عدد في الجدول، ولا يستطيع أحد أن يرى هل جاء التغير من الصدفة أم من خطأ. ومع التدفقات المنفصلة تبقى الصفوف القديمة كما كانت تمامًا.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>R:</strong> شغّل الأحجام الثلاثة بالدالة <code dir="ltr">parallel::mclapply()</code> (لا تعمل بالتوازي على Windows). هل تبقى القيم نفسها؟</li>
  <li><strong>Python:</strong> تعطي <code dir="ltr">SeedSequence(12).spawn(3)</code> أيضًا ثلاثة تدفقات. ماذا يحدث للثلاثة الأولى إذا طلبت أربعة؟</li>
  <li><strong>كلتاهما:</strong> أحيانًا ينبغي أن تشترك السيناريوهات في الأعداد العشوائية نفسها، لمقارنة طريقتين مثلًا. لماذا يجعل ذلك المقارنة أدق؟</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">L’Ecuyer P, Simard R, Chen EJ, Kelton WD (2002). An object-oriented random-number package with many long streams and substreams. <em>Operations Research</em> 50(6), 1073–1075.</li>
  <li lang="en" dir="ltr">NumPy documentation: Parallel random number generation, section “Sequence of integer seeds”.</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/advanced/reproducibility/one-clean-run/">→ السابق: التمرين 12.1، من البيانات الخام إلى النتيجة في تشغيل واحد</a>
    <a class="btn" href="/ar/code-lab/advanced/reproducibility/detect-changes/">التالي: التمرين 12.3، لاحظ متى تغيّرت النتيجة ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
