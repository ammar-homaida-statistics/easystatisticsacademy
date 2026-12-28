---
layout: default
title: "دمج الجداول من دون فقدان صفوف أو تكرارها — مختبر البرمجة، التمرين 3.3"
seo_title: "تمرين 3.3 في R وPython: دمج الجداول"
description: "تمرين للمبتدئين في R وpandas: يُبقي الدمج افتراضيًا الصفوف المتطابقة وحدها ويكرر الصفوف عند تكرار المفتاح. لخّص أولًا، ثم ادمج، ثم قارن المجاميع."
permalink: /ar/code-lab/beginner/data-frames/joining-tables/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-joining-tables
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المبتدئ</span>
      <span class="badge">المجموعة 3 · إطارات البيانات</span>
      <span class="badge">التمرين 3.3</span>
    </div>
    <h1>التمرين 3.3 — دمج الجداول من دون فقدان صفوف أو تكرارها</h1>
    <p><a href="/code-lab/beginner/data-frames/joining-tables/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">يبدو دمج جدولين بحسب رقم معرّف أمرًا روتينيًا. لكن الصفوف التي لا مقابل لها تختفي افتراضيًا، والصفوف التي لها أكثر من مقابل تتكرر، ولا شيء على الشاشة ينبهك.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="1 من 3" dir="ltr">★☆☆</span> · الزمن: 20 دقيقة · المتطلبات: التمرينان 3.1 و3.2</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · pandas</li>
      <li>الدمج</li>
      <li>أنواع الربط</li>
      <li>سلامة البيانات</li>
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
  <li>توقّع عدد الصفوف التي يعيدها الدمج؛</li>
  <li>الاختيار بين الدمج الداخلي والدمج الأيسر؛</li>
  <li>فحص الدمج بمقارنة عدد الصفوف والمجاميع قبله وبعده.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">قبل أن تشغّل أي شيء: ماذا يعيد كل سطر؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>patients &lt;- data.frame(id = c(1, 2, 3, 4), age = c(34, 52, 17, 41))
visits   &lt;- data.frame(id = c(1, 1, 2, 5), cost = c(100, 150, 80, 60))
merge(patients, visits)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import pandas as pd
patients = pd.DataFrame({"id": [1, 2, 3, 4], "age": [34, 52, 17, 41]})
visits   = pd.DataFrame({"id": [1, 1, 2, 5], "cost": [100, 150, 80, 60]})
print(pd.merge(patients, visits))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>تعيد اللغتان الصفوف الثلاثة نفسها. فقد اختفى المريضان 3 و4 (بلا زيارات) والزيارة ذات المعرّف 5 (بلا سجل مريض)، وصار المريض 1 يظهر مرتين:</p>
<pre class="clab-output"><code>  id age cost
1  1  34  100
2  1  34  150
3  2  52   80</code></pre>
    <p>(ترقّم pandas الصفوف بدءًا من 0.)</p>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>الدمج الافتراضي في <code dir="ltr">merge()</code> (R) و<code dir="ltr">pd.merge()</code> (pandas) هو <strong>الدمج الداخلي</strong>: لا تبقى إلا المعرّفات الموجودة في الجدولين <em>كليهما</em>. أما <strong>الدمج الأيسر</strong> (<code dir="ltr">all.x = TRUE</code> في R و<code dir="ltr">how="left"</code> في pandas) فيُبقي كل صفوف الجدول الأول، ويضع قيمًا مفقودة حيث لا مقابل.</p>
<p>وحين يتكرر المعرّف في أحد الجدولين ينتج عن كل تطابق صف، فتتكرر المتغيرات الخاصة بالمريض. فإذا أردت صفًا واحدًا لكل مريض فلخّص الزيارات لكل مريض <em>أولًا</em>، ثم ادمج.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">التكلفة الكلية لكل مريض</p>
  <p>أنشئ جدولًا فيه صف واحد لكل مريض (للمرضى الأربعة كلهم) مع التكلفة الكلية لزياراته، واستعمل 0 لمن لا زيارات له. ثم قارن مجموع جدولك بمجموع كل الزيارات، وحدد أي زيارة لا تعود إلى مريض معروف.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>patients &lt;- data.frame(id = c(1, 2, 3, 4), age = c(34, 52, 17, 41))
visits   &lt;- data.frame(id = c(1, 1, 2, 5), cost = c(100, 150, 80, 60))

# Your code: ...</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import pandas as pd
patients = pd.DataFrame({"id": [1, 2, 3, 4], "age": [34, 52, 17, 41]})
visits   = pd.DataFrame({"id": [1, 1, 2, 5], "cost": [100, 150, 80, 60]})

# Your code: ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>الخطوة 1: التكلفة الكلية لكل معرّف في <code dir="ltr">visits</code> (بـ <code dir="ltr">aggregate()</code> في R و<code dir="ltr">groupby().sum()</code> في pandas). الخطوة 2: ادمج المجاميع دمجًا أيسر مع <code dir="ltr">patients</code>.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>بعد الدمج تكون التكاليف المفقودة <code dir="ltr">NA</code>/<code dir="ltr">NaN</code>، فضع مكانها 0. ثم قارن <code dir="ltr">sum()</code> لعمود التكلفة عندك مع <code dir="ltr">sum(visits$cost)</code>.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>patients &lt;- data.frame(id = c(1, 2, 3, 4), age = c(34, 52, 17, 41))
visits   &lt;- data.frame(id = c(1, 1, 2, 5), cost = c(100, 150, 80, 60))

tot &lt;- aggregate(cost ~ id, data = visits, FUN = sum)
res &lt;- merge(patients, tot, by = "id", all.x = TRUE)
res$cost[is.na(res$cost)] &lt;- 0
res
c(sum(res$cost), sum(visits$cost))
setdiff(visits$id, patients$id)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>  id age cost
1  1  34  250
2  2  52   80
3  3  17    0
4  4  41    0
[1] 330 390
[1] 5</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import pandas as pd
patients = pd.DataFrame({"id": [1, 2, 3, 4], "age": [34, 52, 17, 41]})
visits   = pd.DataFrame({"id": [1, 1, 2, 5], "cost": [100, 150, 80, 60]})

tot = visits.groupby("id", as_index=False)["cost"].sum()
res = patients.merge(tot, on="id", how="left")
res["cost"] = res["cost"].fillna(0).astype(int)
print(res)
print(res["cost"].sum(), visits["cost"].sum())
print(sorted(set(visits["id"]) - set(patients["id"])))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>   id  age  cost
0   1   34   250
1   2   52    80
2   3   17     0
3   4   41     0
330 390
[5]</code></pre>
    </div>
  </div>
  <p>يختلف المجموعان بمقدار 60: فالزيارة ذات المعرّف 5 ليس لها سجل مريض. وليس هذا شيئًا يُصلَح بصمت، بل ملاحظة عن جودة البيانات ينبغي ذكرها أو التحقيق فيها.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
    <li>كان في جدولك 4 صفوف بالضبط، صف لكل مريض، بالتكاليف 250 و80 و0 و0؛</li>
    <li>كان مجموعه 330، مقابل 390 لكل الزيارات، والفرق 60 هو الزيارة ذات المعرّف 5.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">الدمج يغيّر حجم عيّنتك</p>
  <p>قد يُسقط الدمج الداخلي بصمت من لا سجلات لهم (وهم غالبًا من تحتاج إلى عدّهم بالذات)، وقد تضاعف المفاتيح المكررة الصفوف فتضخّم المجاميع والمتوسطات. ويكشف فحصان كل مشكلات الدمج تقريبًا: قارن عدد الصفوف قبل الدمج وبعده، وقارن مجموعًا (مثل التكلفة) قبله وبعده.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>R:</strong> شغّل <code dir="ltr">merge(patients, visits, all = TRUE)</code> (دمج كامل). كم عدد الصفوف، وأين تقع قيم <code dir="ltr">NA</code>؟</li>
  <li><strong>Python:</strong> أضف <code dir="ltr">validate="one_to_one"</code> إلى <code dir="ltr">pd.merge(patients, visits)</code>. ماذا يحدث، ولماذا يفيد هذا الفحص؟</li>
  <li><strong>كلتاهما:</strong> احسب عدد زيارات كل مريض ومتوسط تكلفة الزيارة في الجدول نفسه.</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?merge</code> (arguments <code dir="ltr">all</code>, <code dir="ltr">all.x</code>, <code dir="ltr">all.y</code>).</li>
  <li lang="en" dir="ltr">pandas documentation. <em>Merge, join, concatenate and compare</em>. https://pandas.pydata.org/docs/user_guide/merging.html</li>
  <li lang="en" dir="ltr">Wickham, H., Çetinkaya-Rundel, M., &amp; Grolemund, G. (2023). <em>R for Data Science</em> (2nd ed.), Chapter 19: Joins. https://r4ds.hadley.nz/joins.html</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/beginner/data-frames/grouped-summaries/">→ السابق: التمرين 3.2، الملخصات حسب المجموعات</a>
    <a class="btn" href="/code-lab/beginner/describing-data/standard-deviation-divisor/" hreflang="en" lang="en" dir="ltr">Exercise 4.1: Standard deviation (English) →</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
