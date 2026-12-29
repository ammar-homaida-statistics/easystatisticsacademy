---
layout: default
title: "تقريب الأعداد في التقارير — مختبر البرمجة، التمرين 4.3"
seo_title: "تمرين 4.3 في R وPython: تقريب الأعداد"
description: "تمرين للمبتدئين في R وPython: round(2.5) تساوي 2 في اللغتين (التقريب إلى الزوجي)، وround(2.675, 2) تساوي 2.67 بسبب التخزين الثنائي. قرّب عن قصد واعرف القاعدة."
permalink: /ar/code-lab/beginner/describing-data/rounding-for-reports/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-rounding-for-reports
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المبتدئ</span>
      <span class="badge">المجموعة 4 · وصف البيانات</span>
      <span class="badge">التمرين 4.3</span>
    </div>
    <h1>التمرين 4.3 — تقريب الأعداد في التقارير</h1>
    <p><a href="/code-lab/beginner/describing-data/rounding-for-reports/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">يبدو التقريب أبسط خطوة في التقرير. لكن R وPython تقرّبان 2.5 نزولًا إلى 2، ويقرّبها Excel صعودًا إلى 3، وقد تصير 2.675 إما 2.67 وإما 2.68 بحسب طريقة حساب البرنامج.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="1 من 3" dir="ltr">★☆☆</span> · الزمن: 20 دقيقة · المتطلبات: التمرين 1.3</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · pandas</li>
      <li>التقريب</li>
      <li>الفاصلة العائمة</li>
      <li>إعداد التقارير</li>
    </ul>
    <noscript><p class="muted-mini">من دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/ar/code-lab/beginner/">تمارين المستوى المبتدئ</a>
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
  <li>توقّع كيف تقرّب R وPython القيم المنتهية بالرقم 5؛</li>
  <li>شرح لماذا تبدو بعض القيم مقرَّبة في الاتجاه الخاطئ؛</li>
  <li>تقريب النصف بعيدًا عن الصفر حين تطلب القاعدة ذلك، ومعرفة حدود هذه الطريقة.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">قبل أن تشغّل أي شيء: ماذا يعيد كل سطر؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>round(c(0.5, 1.5, 2.5, 3.5))
round(2.675, 2)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>print(round(2.5), round(3.5))
print(round(2.675, 2))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>تقرّب اللغتان القيمة الواقعة في المنتصف تمامًا إلى أقرب رقم <em>زوجي</em>، فتصير 0.5 صفرًا وتصير 2.5 اثنين:</p>
<pre class="clab-output"><code>[1] 0 2 2 4
[1] 2.67</code></pre>
<pre class="clab-output"><code>2 4
2.67</code></pre>
    <p>وتصير 2.675 في اللغتين 2.67 لا 2.68.</p>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p><strong>التقريب إلى الزوجي</strong> («تقريب المصرفيين»، وهو الإعداد الافتراضي في معيار <span dir="ltr" style="white-space:nowrap">IEEE 754</span>) يقرّب القيمة الواقعة في المنتصف تمامًا إلى الجار الزوجي. وعبر قيم كثيرة يصعد نصف هذه الحالات وينزل نصفها، فلا تُدفَع المجاميع والمتوسطات إلى الأعلى. أما Excel والدالة <code dir="ltr">RND</code> في SPSS ومعظم الكتب المدرسية فتستعمل <strong>التقريب بعيدًا عن الصفر</strong> (2.5 تصير 3).</p>
<p>وثمة أثر ثانٍ لا علاقة له بالقاعدة: لا يمكن تخزين 2.675 بدقة تامة في النظام الثنائي (التمرين 1.3). فالقيمة المخزّنة هي <span dir="ltr" style="white-space:nowrap">2.67499999999999982…</span>، وهي <em>أقل</em> من المنتصف، ولذلك تعطي الطريقة التي تستعمل القيمة المخزّنة بدقة 2.67.</p>
<p>وتحسب برامج كثيرة بطريقة أخرى: تضرب في 100 ثم تقرّب ثم تقسم على 100. وحاصل الضرب <span dir="ltr" style="white-space:nowrap">2.675 × 100</span> يُقرَّب هو نفسه إلى أقرب عدد يستطيع الحاسوب تخزينه، وهو 267.5 بالضبط. فيختفي الخطأ الصغير وتكون النتيجة 2.68. وهذا ما يحدث في <code dir="ltr">np.round(2.675, 2)</code>، مع أن <code dir="ltr">round(2.675, 2)</code> في Python نفسها تعطي 2.67.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">التقريب بعيدًا عن الصفر</p>
  <p>اكتب دالة تقرّب الأنصاف بعيدًا عن الصفر، بحيث تصير <span dir="ltr" style="white-space:nowrap">0.5, 1.5, 2.5, 3.5</span> على الترتيب <span dir="ltr" style="white-space:nowrap">1, 2, 3, 4</span>. ثم طبّقها على 2.675 و1.005 بمنزلتين عشريتين، واشرح النتيجتين.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code># Your code: round_half_up &lt;- function(x, digits = 0) { ... }</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code># Your code: def round_half_up(x, digits=0): ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>انقل الفاصلة العشرية، وأضف 0.5 إلى القيمة المطلقة، وخذ <code dir="ltr">floor()</code>، ثم أعد الفاصلة إلى مكانها، ثم أعد الإشارة.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>في الوحدة <code dir="ltr">decimal</code> في Python نمط تقريب اسمه <code dir="ltr">ROUND_HALF_UP</code>. وأنشئ <code dir="ltr">Decimal</code> من <em>نص</em> لا من عدد بفاصلة عائمة.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>round_half_up &lt;- function(x, digits = 0) {
  m &lt;- 10^digits
  sign(x) * floor(abs(x) * m + 0.5) / m
}
round_half_up(c(0.5, 1.5, 2.5, 3.5))
round_half_up(2.675, 2)              # 2.675 * 100 is exactly 267.5
round_half_up(1.005, 2)              # 1.005 * 100 is 100.49999...</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 1 2 3 4
[1] 2.68
[1] 1</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>from decimal import Decimal, ROUND_HALF_UP

def round_half_up(x, digits=0):
    q = Decimal(1).scaleb(-digits)            # 1, 0.1, 0.01, ...
    return float(Decimal(str(x)).quantize(q, rounding=ROUND_HALF_UP))

print([round_half_up(v) for v in [0.5, 1.5, 2.5, 3.5]])
print(Decimal(2.675))                         # what is really stored
print(round_half_up(2.675, 2))                # decimal text "2.675"
print(round_half_up(1.005, 2))                # decimal text "1.005"</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1.0, 2.0, 3.0, 4.0]
2.67499999999999982236431605997495353221893310546875
2.68
1.01</code></pre>
    </div>
  </div>
  <p>تضرب دالة R أولًا. فمع 2.675 يصادف أن يكون الحاصل 267.5 بالضبط، فتكون النتيجة 2.68. ومع 1.005 يبقى الحاصل أقل من 100.5 بقليل، فتكون النتيجة 1 بدلًا من 1.01. أما نسخة Python فتحوّل العدد أولًا إلى أقصر نص عشري يمثله (<code dir="ltr">str(1.005)</code> تساوي <code dir="ltr">"1.005"</code>)، فتقرّب العدد الذي تراه. استعمل هذه الطريقة حين يجب أن يتبع التقريب الأرقام المطبوعة.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
    <li>صارت <span dir="ltr" style="white-space:nowrap">0.5, 1.5, 2.5, 3.5</span> بدالتك <span dir="ltr" style="white-space:nowrap">1, 2, 3, 4</span>؛</li>
    <li>استطعت أن تشرح لماذا تعطي <code dir="ltr">round(2.675, 2)</code> القيمة 2.67، بينما يعطي الضرب في 100 أولًا 2.68؛</li>
    <li>كانت نتيجتك للعدد 1.005 هي 1.01 بالنص العشري و1 بالطريقة الثنائية.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">قرّب مرة واحدة وفي النهاية</p>
  <p>تهمّ قواعد التقريب حين يجب أن تطابق الجداول برنامجًا آخر تمامًا، أو حين تُجمع قيم مقرَّبة (كنسب مئوية مقرَّبة مجموعها 99 أو 101). والعادة الأسلم أن تحتفظ بالدقة الكاملة في كل خطوات الحساب، وألا تقرّب إلا الأعداد التي تعرضها، وبقاعدة واحدة مذكورة.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> قرّب النسب المئوية 33.335 و33.335 و33.33 إلى منزلتين عشريتين ثم اجمعها. هل مجموعها 100؟</li>
  <li><strong>R:</strong> قارن <code dir="ltr">round(-2.5)</code> مع <code dir="ltr">round_half_up(-2.5)</code>.</li>
  <li><strong>Python:</strong> قارن <code dir="ltr">np.round(2.5)</code> مع <code dir="ltr">round(2.5)</code>. هل تتبع NumPy وPython نفسها القاعدة ذاتها؟</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?round</code> (section on rounding to even and representation error).</li>
  <li lang="en" dir="ltr">Python documentation. <em>Built-in functions: round()</em> and <em>decimal</em> module. https://docs.python.org/3/library/decimal.html</li>
  <li lang="en" dir="ltr">IEEE Standard for Floating-Point Arithmetic, IEEE 754-2019 (roundTiesToEven).</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/beginner/describing-data/quantiles-and-quartiles/">→ السابق: التمرين 4.2، المئينات والربيعات</a>
    <a class="btn" href="/ar/code-lab/beginner/first-plots/histogram-bins/">التالي: التمرين 5.1، فترات المدرّج التكراري ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
