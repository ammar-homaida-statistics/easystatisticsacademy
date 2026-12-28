---
layout: default
title: "ترشيح الصفوف حين تكون بعض القيم مفقودة — مختبر البرمجة، التمرين 3.1"
seo_title: "تمرين 3.1 في R وPython: ترشيح الصفوف مع قيم مفقودة"
description: "تمرين للمبتدئين في R وpandas: يضيف الترشيح في R صفوفًا كلها NA حين يكون العمر مفقودًا، وتحذفها pandas بصمت. رشّح بأمان واذكر ما استُبعد."
permalink: /ar/code-lab/beginner/data-frames/filtering-rows-with-missing-values/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-filtering-rows-with-missing-values
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المبتدئ</span>
      <span class="badge">المجموعة 3 · إطارات البيانات</span>
      <span class="badge">التمرين 3.1</span>
    </div>
    <h1>التمرين 3.1 — ترشيح الصفوف حين تكون بعض القيم مفقودة</h1>
    <p><a href="/code-lab/beginner/data-frames/filtering-rows-with-missing-values/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">اختيار الصفوف التي تحقق شرطًا هو أكثر العمليات شيوعًا على إطارات البيانات. وحين تكون في المتغير قيم مفقودة تفعل كل من R وpandas شيئًا قد لا تتوقعه.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="1 من 3" dir="ltr">★☆☆</span> · الزمن: 20 دقيقة · المتطلبات: المجموعتان 1 و2</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · pandas</li>
      <li>إطارات البيانات</li>
      <li>الترشيح</li>
      <li>القيم المفقودة</li>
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
  <li>توقّع ما يفعله ترشيح الصفوف بالقيم المفقودة في R وpandas؛</li>
  <li>ترشيح الصفوف بأمان في اللغتين؛</li>
  <li>ذكر عدد الصفوف التي استُبعدت لأن قيمتها مفقودة.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">قبل أن تشغّل أي شيء: ماذا يعيد كل سطر؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>df &lt;- data.frame(id  = 1:5,
                 age = c(34, NA, 52, 17, 41),
                 sex = c("F", "M", "F", "M", "F"))
df[df$age &gt; 30, ]</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
import pandas as pd
df = pd.DataFrame({"id":  [1, 2, 3, 4, 5],
                   "age": [34, np.nan, 52, 17, 41],
                   "sex": ["F", "M", "F", "M", "F"]})
print(len(df[df["age"] &gt; 30]))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p><strong>R</strong> تعيد أربعة صفوف. فالمقارنة <code dir="ltr">NA &gt; 30</code> نتيجتها <code dir="ltr">NA</code>، والفهرسة بـ <code dir="ltr">NA</code> تنشئ صفًا كل قيمه مفقودة:</p>
<pre class="clab-output"><code>   id age  sex
1   1  34    F
NA NA  NA &lt;NA&gt;
3   3  52    F
5   5  41    F</code></pre>
    <p><strong>pandas</strong> تعيد ثلاثة صفوف. فنتيجة <code dir="ltr">NaN &gt; 30</code> هي <code dir="ltr">False</code>، ولذلك يُحذف الشخص ذو العمر المفقود من دون أي رسالة:</p>
<pre class="clab-output"><code>3</code></pre>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>للشرط المنطقي على عمود فيه قيم مفقودة ثلاث نتائج ممكنة في R: <code dir="ltr">TRUE</code> و<code dir="ltr">FALSE</code> و<code dir="ltr">NA</code>. وتُبقي الفهرسة بالأقواس المربعة صفوف <code dir="ltr">TRUE</code> <em>وتنشئ أيضًا</em> صفًا فارغًا لكل <code dir="ltr">NA</code>، فتكون الأعداد والمتوسطات المحسوبة بعدها خاطئة.</p>
<p>من الطرائق الآمنة للترشيح في R: <code dir="ltr">df[which(df$age &gt; 30), ]</code> (إذ تُبقي <code dir="ltr">which()</code> مواضع <code dir="ltr">TRUE</code> وحدها)، أو <code dir="ltr">subset(df, age &gt; 30)</code>، أو <code dir="ltr">dplyr::filter()</code>. أما pandas فتعامل المفقود أصلًا على أنه «غير مختار». وفي الحالتين يُستبعد الشخص ذو العمر المفقود، وينبغي عدّ هذا الاستبعاد وذكره.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">من تجاوزوا الثلاثين</p>
  <p>اختر الأشخاص الذين تزيد أعمارهم على 30. واذكر (أ) عددهم، و(ب) متوسط أعمارهم، و(ج) عدد من استُبعدوا لأن أعمارهم مفقودة.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>df &lt;- data.frame(id  = 1:5,
                 age = c(34, NA, 52, 17, 41),
                 sex = c("F", "M", "F", "M", "F"))

# Your code: over &lt;- ...</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import numpy as np
import pandas as pd
df = pd.DataFrame({"id":  [1, 2, 3, 4, 5],
                   "age": [34, np.nan, 52, 17, 41],
                   "sex": ["F", "M", "F", "M", "F"]})

# Your code: over = ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>في R قارن <code dir="ltr">df$age &gt; 30</code> مع <code dir="ltr">which(df$age &gt; 30)</code>. أيهما يحتوي على <code dir="ltr">NA</code>؟</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>عدد المستبعدين بسبب العمر المفقود هو <code dir="ltr">sum(is.na(df$age))</code> في R و<code dir="ltr">df["age"].isna().sum()</code> في pandas.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>df &lt;- data.frame(id  = 1:5,
                 age = c(34, NA, 52, 17, 41),
                 sex = c("F", "M", "F", "M", "F"))

over &lt;- df[which(df$age &gt; 30), ]   # or subset(df, age &gt; 30)
over
nrow(over)                          # (a)
mean(over$age)                      # (b)
sum(is.na(df$age))                  # (c)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>  id age sex
1  1  34   F
3  3  52   F
5  5  41   F
[1] 3
[1] 42.33333
[1] 1</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
import pandas as pd
df = pd.DataFrame({"id":  [1, 2, 3, 4, 5],
                   "age": [34, np.nan, 52, 17, 41],
                   "sex": ["F", "M", "F", "M", "F"]})

over = df[df["age"] &gt; 30]
print(over)
print(len(over), round(over["age"].mean(), 5))   # (a) and (b)
print(df["age"].isna().sum())                     # (c)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>   id   age sex
0   1  34.0   F
2   3  52.0   F
4   5  41.0   F
3 42.33333
1</code></pre>
    </div>
  </div>
  <p>مع سطر R غير الآمن تعيد <code dir="ltr">nrow()</code> القيمة 4 وتعيد <code dir="ltr">mean()</code> القيمة <code dir="ltr">NA</code>، وكلتاهما خاطئة.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
    <li>كان عدد من تجاوزوا الثلاثين 3 أشخاص، بمتوسط عمر 42.33 (أي <span dir="ltr" style="white-space:nowrap">(34 + 52 + 41) / 3</span>)؛</li>
    <li>استُبعد شخص واحد لأن عمره مفقود، ولم يكن في نتيجتك صف كله <code dir="ltr">NA</code>.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">الشخص المستبعد جزء من عيّنتك</p>
  <p>صفٌّ كله <code dir="ltr">NA</code> يضخّم الأعداد، وصفٌّ محذوف بصمت ينقصها. وفي الحالتين يتغير مقام كل نسبة مئوية تُبنى على الترشيح. ويقول التقرير الدقيق: 3 من 4 أشخاص معروفي العمر تجاوزوا الثلاثين، والعمر مفقود لدى شخص واحد.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>R:</strong> قارن <code dir="ltr">subset(df, age &gt; 30)</code> مع <code dir="ltr">dplyr::filter(df, age &gt; 30)</code>. هل تتفقان؟</li>
  <li><strong>Python:</strong> اختر من <em>لا</em> يزيد عمرهم على 30 بـ <code dir="ltr">df[~(df["age"] &gt; 30)]</code>. أين يظهر العمر المفقود الآن، ولماذا؟</li>
  <li><strong>كلتاهما:</strong> اختر النساء اللواتي تجاوزن الثلاثين بالجمع بين شرطين (تذكّر التمرين 2.3).</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R Core Team. <em>An Introduction to R</em>, Section 2.7 (index vectors). https://cran.r-project.org/manuals.html</li>
  <li lang="en" dir="ltr">pandas documentation. <em>Indexing and selecting data: boolean indexing</em>. https://pandas.pydata.org/docs/user_guide/indexing.html</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/beginner/data-types/logical-values/">→ السابق: التمرين 2.3، القيم المنطقية</a>
    <a class="btn" href="/ar/code-lab/beginner/data-frames/grouped-summaries/">التالي: التمرين 3.2، الملخصات حسب المجموعات ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
