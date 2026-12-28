---
layout: default
title: "القيم المفقودة: إعدادات مختلفة في R وNumPy وpandas — مختبر البرمجة، التمرين 1.2"
seo_title: "تمرين 1.2 في R وPython: القيم المفقودة"
description: "تمرين للمبتدئين في R وPython: كيف تعامل R وNumPy وpandas القيم المفقودة، ولماذا تختلف إعداداتها الافتراضية، وكيف تذكر عدد القيم المستعملة."
permalink: /ar/code-lab/beginner/vectors-and-arrays/missing-values/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-missing-values
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المبتدئ</span>
      <span class="badge">المجموعة 1 · المتجهات والمصفوفات</span>
      <span class="badge">التمرين 1.2</span>
    </div>
    <h1>التمرين 1.2 — القيم المفقودة: إعدادات مختلفة في R وNumPy وpandas</h1>
    <p><a href="/code-lab/beginner/vectors-and-arrays/missing-values/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">تعطي البيانات نفسها و«المتوسط» نفسه ثلاثة سلوكيات: ترفض R، وترفض NumPy، وتحذف pandas القيم المفقودة بصمت. ومعرفة الأداة التي تستعملها تحدد ما تكتبه في تقريرك.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="1 من 3" dir="ltr">★☆☆</span> · الزمن: 20 دقيقة · المتطلبات: التمرين 1.1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy · pandas</li>
      <li><span dir="ltr">NA</span> و<span dir="ltr">NaN</span></li>
      <li>البيانات المفقودة</li>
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
  <li>توقّع كيف تعامل R وNumPy وpandas القيمة المفقودة في إحصاءة ملخِّصة؛</li>
  <li>عدّ القيم المفقودة واختبار وجودها اختبارًا صحيحًا (وليس بالرمز <code dir="ltr">==</code> أبدًا)؛</li>
  <li>حساب متوسط القيم المشاهدة وذكر عدد القيم التي يعتمد عليها.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">قبل أن تشغّل أي شيء: ماذا يعيد كل سطر؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>x &lt;- c(12, NA, 15, 9, NA, 14)
mean(x)
x == NA</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
import pandas as pd
x = np.array([12, np.nan, 15, 9, np.nan, 14])
print(np.mean(x))
print(pd.Series(x).mean())</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p><strong>R</strong>: متوسط شيء مجهول مجهول، ومقارنة أي شيء بقيمة مجهولة نتيجتها مجهولة أيضًا:</p>
<pre class="clab-output"><code>[1] NA
[1] NA NA NA NA NA NA</code></pre>
    <p><strong>Python</strong>: تنقل NumPy القيمة المفقودة إلى النتيجة، أما pandas فتتجاوزها افتراضيًا:</p>
<pre class="clab-output"><code>nan
12.5</code></pre>
    <p>البيانات نفسها وكلمة «متوسط» نفسها، والإعدادات الافتراضية مختلفة.</p>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>ترمز <strong>R</strong> إلى القيمة المفقودة بالرمز <code dir="ltr">NA</code>. وتعيد معظم الملخصات <code dir="ltr">NA</code> ما لم تطلب حذف القيم المفقودة بالوسيطة <code dir="ltr">na.rm = TRUE</code>. ولأن <code dir="ltr">NA</code> تعني «مجهول»، فإن <code dir="ltr">x == NA</code> مجهول أيضًا؛ واختبار الفقدان هو <code dir="ltr">is.na(x)</code>.</p>
<p>وتستعمل <strong>NumPy</strong> قيمة الفاصلة العائمة <code dir="ltr">nan</code> (أي «ليس عددًا»). وتنقلها الدوال العادية إلى النتيجة، بينما تتجاهلها دوال <code dir="ltr">nan</code> (<code dir="ltr">np.nanmean</code> و<code dir="ltr">np.nansum</code> وغيرهما). ولا تساوي <code dir="ltr">nan</code> أي شيء، حتى نفسها، ولذلك يكون الاختبار <code dir="ltr">np.isnan(x)</code>.</p>
<p>وتختار <strong>pandas</strong> الإعداد المعاكس: تستعمل معظم الملخصات <code dir="ltr">skipna=True</code>، فتُحذف القيم المفقودة من دون أي رسالة.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">لخّص متغيرًا فيه قيم مفقودة بأمانة</p>
  <p>للمتجه <code dir="ltr">x</code> أعلاه احسب (أ) عدد القيم المفقودة، و(ب) متوسط القيم المشاهدة، و(ج) عدد القيم التي يعتمد عليها هذا المتوسط. افعل ذلك في R، وفي Python بكل من NumPy وpandas. وترد (أ) و(ب) و(ج) في الشيفرة بالأحرف <span dir="ltr">a</span> و<span dir="ltr">b</span> و<span dir="ltr">c</span>.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>x &lt;- c(12, NA, 15, 9, NA, 14)

# (a) number missing:   ...
# (b) mean of observed: ...
# (c) n used:           ...</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import numpy as np
import pandas as pd
x = np.array([12, np.nan, 15, 9, np.nan, 14])
s = pd.Series(x)

# (a) number missing:   ...
# (b) mean of observed: ...
# (c) n used:           ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>تعيد <code dir="ltr">is.na(x)</code> و<code dir="ltr">np.isnan(x)</code> القيمتين <code dir="ltr">TRUE</code>/<code dir="ltr">FALSE</code>. ماذا تفعل <code dir="ltr">sum()</code> بهما؟</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>R: انظر إلى الوسيطة <code dir="ltr">na.rm</code> في <code dir="ltr">mean()</code>. NumPy: <code dir="ltr">np.nanmean()</code>. pandas: تعدّ <code dir="ltr">Series.count()</code> القيم غير المفقودة.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>x &lt;- c(12, NA, 15, 9, NA, 14)

sum(is.na(x))              # (a)
mean(x, na.rm = TRUE)      # (b)
sum(!is.na(x))             # (c)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 2
[1] 12.5
[1] 4</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
import pandas as pd
x = np.array([12, np.nan, 15, 9, np.nan, 14])
s = pd.Series(x)

# NumPy
print(np.isnan(x).sum())       # (a)
print(np.nanmean(x))           # (b)
print((~np.isnan(x)).sum())    # (c)

# pandas
print(s.isna().sum(), s.mean(), s.count())
print(s.mean(skipna=False))    # R-like behaviour</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>2
12.5
4
2 12.5 4
nan</code></pre>
    </div>
  </div>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
    <li>كان عدد القيم المفقودة 2، ومتوسط القيم المشاهدة 12.5، وهو يعتمد على 4 قيم (<span dir="ltr" style="white-space:nowrap">12 + 15 + 9 + 14 = 50</span> و<span dir="ltr" style="white-space:nowrap">50 / 4 = 12.5</span>)؛</li>
    <li>لم تستعمل <code dir="ltr">x == NA</code> أو <code dir="ltr">x == np.nan</code> للبحث عن القيم المفقودة.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">حجم العيّنة الذي تذكره يجب أن يكون الحجم الذي استعملته</p>
  <p>الملخص المحسوب بعد حذف القيم المفقودة نتيجة <em>حالات كاملة</em>: يصف القيم المشاهدة فقط، وقد يكون متحيزًا ما لم تكن القيم مفقودة عشوائيًا تمامًا (MCAR). وحتى حين يعتمد الفقدان على متغيرات مشاهدة أخرى فقط (MAR) قد يكون متوسط القيم المشاهدة خاطئًا. وتجبرك R على ملاحظة المشكلة، ولا تفعل pandas ذلك. ولهذا قد تتحول الشيفرة المنقولة من R إلى pandas (سواء نقلها شخص أو أداة ذكاء اصطناعي) بصمت من «توقف وفكّر» إلى «احذف وتابع». فاذكر دائمًا عدد القيم التي تعتمد عليها كل إحصاءة.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>R:</strong> في إطار بيانات فيه متغيران قارن <code dir="ltr">cor(df$a, df$b, use = "complete.obs")</code> مع <code dir="ltr">use = "pairwise.complete.obs"</code> حين تقع القيم المفقودة في صفوف مختلفة.</li>
  <li><strong>Python:</strong> شغّل <code dir="ltr">np.nan == np.nan</code>. فسّر النتيجة.</li>
  <li><strong>كلتاهما:</strong> احسب الانحراف المعياري للقيم المشاهدة في R وpandas، وتحقق من أن كلتيهما تقسم على <span dir="ltr" style="white-space:nowrap"><em>n</em> − 1</span> (تفعل <code dir="ltr">std()</code> في pandas ذلك افتراضيًا، ولا تفعله <code dir="ltr">np.nanstd()</code> في NumPy).</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R Core Team. <em>An Introduction to R</em>, Section 2.5 (missing values). https://cran.r-project.org/manuals.html</li>
  <li lang="en" dir="ltr">pandas documentation. <em>Working with missing data</em>. https://pandas.pydata.org/docs/user_guide/missing_data.html</li>
  <li lang="en" dir="ltr">Little, R. J. A., &amp; Rubin, D. B. (2019). <em>Statistical Analysis with Missing Data</em> (3rd ed.). Wiley.</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/beginner/vectors-and-arrays/recycling-and-broadcasting/">→ السابق: التمرين 1.1، إعادة التدوير والبث</a>
    <a class="btn" href="/ar/code-lab/beginner/vectors-and-arrays/comparing-decimals/">التالي: التمرين 1.3، مقارنة الأعداد العشرية ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
