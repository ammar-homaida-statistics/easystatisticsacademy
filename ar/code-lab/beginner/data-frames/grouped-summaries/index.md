---
layout: default
title: "الملخصات حسب المجموعات: أين ذهبت المجموعة المفقودة؟ — مختبر البرمجة، التمرين 3.2"
seo_title: "تمرين 3.2 في R وPython: الملخصات حسب المجموعات"
description: "تمرين للمبتدئين في R وpandas: تُسقط دوال التجميع افتراضيًا المشاهدات التي تسمية مجموعتها مفقودة. لخّص كل المجموعات، ومنها المجموعة المفقودة."
permalink: /ar/code-lab/beginner/data-frames/grouped-summaries/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-grouped-summaries
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المبتدئ</span>
      <span class="badge">المجموعة 3 · إطارات البيانات</span>
      <span class="badge">التمرين 3.2</span>
    </div>
    <h1>التمرين 3.2 — الملخصات حسب المجموعات: أين ذهبت المجموعة المفقودة؟</h1>
    <p><a href="/code-lab/beginner/data-frames/grouped-summaries/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">العدد أو المتوسط لكل مجموعة هو الجدول الأول في كل تقرير تقريبًا. وتترك R وpandas كلتاهما افتراضيًا المشاهدات التي مجموعتها مفقودة، فلا يعود مجموع المجموعات مساويًا لحجم العيّنة.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="1 من 3" dir="ltr">★☆☆</span> · الزمن: 20 دقيقة · المتطلبات: التمرين 3.1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · pandas</li>
      <li>ملخصات المجموعات</li>
      <li dir="ltr">groupby</li>
      <li dir="ltr">tapply</li>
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
  <li>حساب الأعداد والمتوسطات لكل مجموعة في R وpandas؛</li>
  <li>توقّع ما يحدث للمشاهدات التي تسمية مجموعتها مفقودة؛</li>
  <li>التحقق من أن مجموع أحجام المجموعات يساوي حجم العيّنة.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">قبل أن تشغّل أي شيء: ماذا يعيد كل سطر؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>group &lt;- c("A", "B", "A", NA, "B", "A")
score &lt;- c(10, 20, 30, 40, 50, 60)
table(group)
tapply(score, group, mean)</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import pandas as pd
df = pd.DataFrame({"group": ["A", "B", "A", None, "B", "A"],
                   "score": [10, 20, 30, 40, 50, 60]})
print(df["group"].value_counts().to_dict())
print(df.groupby("group")["score"].mean().round(5).to_dict())</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p><strong>R</strong>: مجموع الأعداد 5 لا 6، والمشاهدة التي مجموعتها مفقودة (درجتها 40) ليست في أي مجموعة:</p>
<pre class="clab-output"><code>group
A B 
3 2 
       A        B 
33.33333 35.00000 </code></pre>
    <p><strong>pandas</strong> تفعل الشيء نفسه:</p>
<pre class="clab-output"><code>{'A': 3, 'B': 2}
{'A': 33.33333, 'B': 35.0}</code></pre>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>تستعمل دوال التجميع التسميات المختلفة غير المفقودة مجموعاتٍ. والمشاهدة التي تسميتها مفقودة لا تنتمي إلى أي منها، فتُسقَط من دون رسالة في أي من اللغتين.</p>
<p>وللإبقاء عليها استعمل في R <code dir="ltr">table(group, useNA = "ifany")</code> و<code dir="ltr">tapply(score, addNA(group), mean)</code>، وفي pandas <code dir="ltr">value_counts(dropna=False)</code> و<code dir="ltr">groupby(..., dropna=False)</code>. وأبسط فحص أن يساوي مجموع أحجام المجموعات عدد المشاهدات.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">جدول ملخص كامل</p>
  <p>أنتج العدد ومتوسط الدرجة لكل مجموعة، مع صف للمجموعة المفقودة، وتأكد من أن مجموع الأعداد 6.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>group &lt;- c("A", "B", "A", NA, "B", "A")
score &lt;- c(10, 20, 30, 40, 50, 60)

# Your code: ...</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>import pandas as pd
df = pd.DataFrame({"group": ["A", "B", "A", None, "B", "A"],
                   "score": [10, 20, 30, 40, 50, 60]})

# Your code: ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>في R: انظر إلى الوسيط <code dir="ltr">useNA</code> في <code dir="ltr">table()</code>، وإلى <code dir="ltr">addNA()</code> التي تجعل <code dir="ltr">NA</code> مستوى من مستويات العامل.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>في pandas: لكل من <code dir="ltr">value_counts()</code> و<code dir="ltr">groupby()</code> وسيط اسمه <code dir="ltr">dropna</code>.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>group &lt;- c("A", "B", "A", NA, "B", "A")
score &lt;- c(10, 20, 30, 40, 50, 60)

counts &lt;- table(group, useNA = "ifany")
counts
tapply(score, addNA(group), mean)
sum(counts)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>group
   A    B &lt;NA&gt; 
   3    2    1 
       A        B     &lt;NA&gt; 
33.33333 35.00000 40.00000 
[1] 6</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import pandas as pd
df = pd.DataFrame({"group": ["A", "B", "A", None, "B", "A"],
                   "score": [10, 20, 30, 40, 50, 60]})

res = df.groupby("group", dropna=False)["score"].agg(["count", "mean"]).round(5)
print(res)
print(res["count"].sum())</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>       count      mean
group                 
A          3  33.33333
B          2  35.00000
NaN        1  40.00000
6</code></pre>
    </div>
  </div>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
    <li>كان في الجدول ثلاثة صفوف: A (العدد 3، والمتوسط 33.33)، وB (العدد 2، والمتوسط 35)، والمفقودة (العدد 1، والمتوسط 40)؛</li>
    <li>كان مجموع الأعداد 6، وهو عدد المشاهدات.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">جدول لا يتطابق مجموعه</p>
  <p>إذا أظهر التقرير أحجام مجموعات مجموعها أقل من العيّنة، فلن يعرف القارئ هل فُقدت المشاهدات عن قصد أم مصادفة. وإظهار المجموعة المفقودة، أو ذكر عدد المشاهدات التي لا مجموعة لها في حاشية، يحفظ أمانة الجدول. وقد تختلف التسميات المفقودة عن البقية اختلافًا منهجيًا أيضًا، فللمجموعة المفقودة هنا أعلى متوسط.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>R:</strong> احسب الجدول نفسه بـ <code dir="ltr">aggregate(score ~ group, FUN = mean)</code>. ماذا يحدث للمجموعة المفقودة؟ (انظر إلى الوسيط <code dir="ltr">na.action</code>.)</li>
  <li><strong>Python:</strong> أضف <em>درجة</em> مفقودة إلى المجموعة A. هل يبقى <code dir="ltr">count</code> مساويًا لحجم المجموعة؟ قارنه مع <code dir="ltr">size</code>.</li>
  <li><strong>كلتاهما:</strong> أضف عمودًا بالنسبة المئوية لكل مجموعة من العيّنة كلها، وتحقق من أن مجموع النسب 100.</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?table</code> (argument <code dir="ltr">useNA</code>) and <code dir="ltr">?addNA</code>.</li>
  <li lang="en" dir="ltr">pandas documentation. <em>Group by: split-apply-combine</em> (section on NA group keys). https://pandas.pydata.org/docs/user_guide/groupby.html</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/beginner/data-frames/filtering-rows-with-missing-values/">→ السابق: التمرين 3.1، ترشيح الصفوف مع قيم مفقودة</a>
    <a class="btn" href="/ar/code-lab/beginner/data-frames/joining-tables/">التالي: التمرين 3.3، دمج الجداول ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
