---
layout: default
title: "القيم المنطقية: العدّ والنسب والشروط المركّبة — مختبر البرمجة، التمرين 2.3"
seo_title: "تمرين 2.3 في R وPython: القيم المنطقية"
description: "تمرين للمبتدئين في R وPython: تُحسب القيمة TRUE واحدًا، فيعطي المجموع عددًا ويعطي المتوسط نسبة. وكيف تجمع الشروط عنصرًا بعنصر من دون أخطاء."
permalink: /ar/code-lab/beginner/data-types/logical-values/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-logical-values
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المبتدئ</span>
      <span class="badge">المجموعة 2 · أنواع البيانات</span>
      <span class="badge">التمرين 2.3</span>
    </div>
    <h1>التمرين 2.3 — القيم المنطقية: العدّ والنسب والشروط المركّبة</h1>
    <p><a href="/code-lab/beginner/data-types/logical-values/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">القيمتان TRUE وFALSE عددان متنكران. ولذلك يُكتب العدّ وحساب النسب في سطر واحد، ويفسّر ذلك أيضًا خطأً شائعًا عند الجمع بين شرطين.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="1 من 3" dir="ltr">★☆☆</span> · الزمن: 20 دقيقة · المتطلبات: المجموعة 1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · pandas</li>
      <li>القيم المنطقية</li>
      <li>الترشيح</li>
      <li>النسب</li>
    </ul>
    <noscript><p class="muted-mini">من دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/ar/code-lab/#exercises">التمارين العربية</a>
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
  <li>العدّ وحساب النسب بالمتجهات المنطقية؛</li>
  <li>الجمع بين الشروط عنصرًا بعنصر بالعاملين <code dir="ltr">&amp;</code> و<code dir="ltr">|</code>؛</li>
  <li>تمييز الأخطاء التي يسببها <code dir="ltr">&amp;&amp;</code> في R و<code dir="ltr">and</code> في pandas.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">قبل أن تشغّل أي شيء: ماذا يعيد كل سطر؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>age &lt;- c(34, 17, 52, 41, 15, 63)
sum(age &gt;= 18)
mean(age &gt;= 18)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import pandas as pd
age = pd.Series([34, 17, 52, 41, 15, 63])
print((age &gt;= 18).sum())
print((age &gt;= 18).mean())</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>تعطي المقارنة قيمة TRUE أو FALSE واحدة لكل عنصر. وتُحسب TRUE واحدًا وFALSE صفرًا، فتعدّ <code dir="ltr">sum()</code> البالغين وتعطي <code dir="ltr">mean()</code> نسبتهم (4 من 6):</p>
<pre class="clab-output"><code>[1] 4
[1] 0.6666667</code></pre>
    <p>وتطبع pandas القيمتين نفسيهما: <code dir="ltr">4</code> و<code dir="ltr">0.6666666666666666</code>.</p>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>يعيد الشرط المطبَّق على متجه <strong>متجهًا منطقيًا</strong> بالطول نفسه. ولأن <span dir="ltr" style="white-space:nowrap">TRUE = 1</span> و<span dir="ltr" style="white-space:nowrap">FALSE = 0</span> في الحساب، فإن <code dir="ltr">sum(condition)</code> عدد، و<code dir="ltr">mean(condition)</code> نسبة.</p>
<p>للجمع بين الشروط عنصرًا بعنصر استعمل <code dir="ltr">&amp;</code> (و) و<code dir="ltr">|</code> (أو) في R وpandas كلتيهما، وضع كل شرط بين قوسين في pandas. أما <code dir="ltr">&amp;&amp;</code> و<code dir="ltr">||</code> في R فهما لقيمة منطقية <em>واحدة</em>، كما في <code dir="ltr">if ()</code>، ومنذ R 4.3 يعطيان خطأ مع المتجهات الأطول. وكذلك لا يمكن تطبيق <code dir="ltr">and</code> و<code dir="ltr">or</code> في Python على سلسلة pandas.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">البالغون في سن العمل</p>
  <p>من الأعمار السابقة اختر الأشخاص الذين أعمارهم من 18 إلى 59 (18 داخلة، وأقل من 60)، واعرض أعمارهم، واحسب نسبتهم من المجموعة كلها. جرّب أولًا <code dir="ltr">&amp;&amp;</code> في R و<code dir="ltr">and</code> في Python.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>age &lt;- c(34, 17, 52, 41, 15, 63)

age[age &gt;= 18 &amp;&amp; age &lt; 60]     # try this first
# Your code: ...</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import pandas as pd
age = pd.Series([34, 17, 52, 41, 15, 63])

age[(age &gt;= 18) and (age &lt; 60)]   # try this first
# Your code: ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>يقول الخطآن الشيء نفسه: توقّع العامل قيمة منطقية واحدة فتلقى ستًا.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>استعمل العامل <code dir="ltr">&amp;</code> الذي يعمل عنصرًا بعنصر. وفي pandas أبقِ القوسين حول كل شرط.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>age &lt;- c(34, 17, 52, 41, 15, 63)

working &lt;- age &gt;= 18 &amp; age &lt; 60
age[working]
mean(working)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 34 52 41
[1] 0.5</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import pandas as pd
age = pd.Series([34, 17, 52, 41, 15, 63])

working = (age &gt;= 18) &amp; (age &lt; 60)
print(age[working].tolist())
print(working.mean())</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[34, 52, 41]
0.5</code></pre>
    </div>
  </div>
  <p>تفشل المحاولتان الأوليان. ففي R (الإصدار 4.3 أو أحدث): <code dir="ltr">Error in age &gt;= 18 &amp;&amp; age &lt; 60 : 'length = 6' in coercion to 'logical(1)'</code>. وفي pandas: <code dir="ltr">ValueError: The truth value of a Series is ambiguous.</code></p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
    <li>كانت الأعمار المختارة 34 و52 و41؛</li>
    <li>كانت النسبة 0.5 (3 من 6 أشخاص).</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">شيفرة قديمة تفشل الآن، وشيفرة قديمة لم تعمل قط</p>
  <p>قبل R 4.3 كان <code dir="ltr">&amp;&amp;</code> مع متجه يستعمل العنصر الأول وحده: بصمت قبل R 4.2، ومع تحذير في R 4.2. ولذلك كان يمكن للنصوص البرمجية القديمة (ولاقتراحات الذكاء الاصطناعي المدرَّبة عليها) أن تختار الصفوف الخطأ من دون أي رسالة. فإذا صادفت <code dir="ltr">&amp;&amp;</code> أو <code dir="ltr">and</code> مطبَّقًا على عمود كامل فاعدده خطأ برمجيًا.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> أضف عمرًا مفقودًا (<code dir="ltr">NA</code> / <code dir="ltr">None</code>) وأعد حساب النسبة. كيف تختلف معاملة R وpandas له؟ (تذكّر التمرين 1.2.)</li>
  <li><strong>R:</strong> قارن <code dir="ltr">which(age &lt; 18)</code> مع <code dir="ltr">age &lt; 18</code>. متى يفيد كل منهما؟</li>
  <li><strong>Python:</strong> أعد كتابة الاختيار بـ <code dir="ltr">age.between(18, 59)</code> وتحقق من أن النتيجة مطابقة.</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R Core Team. <em>R Language Definition</em>, Section 3.1.4 (logical operators). https://cran.r-project.org/manuals.html</li>
  <li lang="en" dir="ltr">R 4.3.0 NEWS: calling <code dir="ltr">&amp;&amp;</code> or <code dir="ltr">||</code> with arguments of length greater than one now gives an error. https://cran.r-project.org/doc/manuals/r-release/NEWS.html</li>
  <li lang="en" dir="ltr">pandas documentation. <em>Boolean indexing</em>. https://pandas.pydata.org/docs/user_guide/indexing.html</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/beginner/data-types/text-to-numbers/">→ السابق: التمرين 2.2، نص كان ينبغي أن يكون أعدادًا</a>
    <a class="btn" href="/ar/code-lab/beginner/data-frames/filtering-rows-with-missing-values/">التالي: التمرين 3.1، ترشيح الصفوف مع قيم مفقودة ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
