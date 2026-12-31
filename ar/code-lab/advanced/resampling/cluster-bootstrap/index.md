---
layout: default
title: "أعد معاينة الصفوف الدراسية لا الطلاب — مختبر البرمجة، التمرين 11.3"
seo_title: "تمرين 11.3 في R وPython: بوتستراب العناقيد"
description: "تمرين متقدم في R وPython: طبّق بوتستراب على بيانات عنقودية بسحب صفوف دراسية كاملة، وتجنب المرشّح الذي يحذف الصفوف المكررة، وقارن الأخطاء المعيارية."
permalink: /ar/code-lab/advanced/resampling/cluster-bootstrap/
lang: ar
sidebar: false
learning_resource: true
translation_pair: codelab-cluster-bootstrap
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">مختبر البرمجة</span>
      <span class="badge">المستوى المتقدم</span>
      <span class="badge">المجموعة 11 · إعادة المعاينة</span>
      <span class="badge">التمرين 11.3</span>
    </div>
    <h1>التمرين 11.3 — أعد معاينة الصفوف الدراسية لا الطلاب</h1>
    <p><a href="/code-lab/advanced/resampling/cluster-bootstrap/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">يتشابه طلاب الصف الدراسي الواحد. وبوتستراب الذي يسحب طلابًا مفردين يتجاهل ذلك، والطريقة البديهية لسحب صفوف كاملة فيها خطأ صامت.</p>
    <p class="muted-mini">الصعوبة: <span class="clab-stars" aria-label="3 من 3" dir="ltr">★★★</span> · الزمن: 40 دقيقة · المتطلبات: التمرينان 3.1 و11.1</p>
    <ul class="clab-chips" aria-label="اللغات والمهارات">
      <li class="clab-chip-r">R</li>
      <li class="clab-chip-py" dir="ltr">Python · NumPy, pandas</li>
      <li>بوتستراب</li>
      <li>بيانات عنقودية</li>
      <li>الترشيح</li>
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
  <li>سحب عناقيد كاملة مع الإرجاع والاحتفاظ بالمكرر منها؛</li>
  <li>التحقق من خطأي بوتستراب المعياريين بقيمتين دقيقتين؛</li>
  <li>شرح أي الوحدات ينبغي سحبها.</li>
</ol>

<h2 id="predict">2 توقّع أولًا</h2>
<div class="clab-box clab-box--predict">
  <p class="clab-box-title">توجد ثلاثة صفوف دراسية في كل منها أربعة طلاب. سحب بوتستراب الصفوف 1 و1 و3. كم سطرًا يختار البرنامج، وكم ينبغي أن يكون العدد؟</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>d &lt;- data.frame(class = rep(1:3, each = 4), score = c(51:54, 61:64, 71:74))
picked &lt;- c(1, 1, 3)
s &lt;- d[d$class %in% picked, ]
c(nrow(s), mean(s$score))</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import pandas as pd

d = pd.DataFrame({"class": [1] * 4 + [2] * 4 + [3] * 4,
                  "score": [51, 52, 53, 54, 61, 62, 63, 64, 71, 72, 73, 74]})
picked = [1, 1, 3]
s = d[d["class"].isin(picked)]
print(len(s), float(s["score"].mean()))</code></pre>
    </div>
  </div>
  <details class="clab-answer">
    <summary>أظهر الإجابة</summary>
    <p>يختار 8 أسطر بدلًا من 12. فالعامل <code dir="ltr">%in%</code> والدالة <code dir="ltr">isin()</code> لا يسألان إلا هل سُحب الصف، لا كم مرة. فتضيع النسخة الثانية من الصف 1، ويكون المتوسط 62.5 بدلًا من 59.2.</p>
    <p><strong>R:</strong></p>
<pre class="clab-output"><code>[1]  8.0 62.5</code></pre>
    <p><strong>Python:</strong></p>
<pre class="clab-output"><code>8 62.5</code></pre>
  </details>
</div>

<h2 id="idea">3 الفكرة</h2>
<p>يجب أن تكرر طريقة بوتستراب <strong>كيفية جمع البيانات</strong>. فإذا كانت الصفوف الدراسية هي التي عُوينت، فاسحب صفوفًا مع الإرجاع بعددها نفسه، وخذ جميع طلاب كل صف مسحوب. والصف الذي سُحب مرتين يُحسب مرتين.</p>
<p>وعندما تتساوى أحجام الصفوف يكون متوسط متوسطاتها هو المتوسط العام. ولذلك لكل من الخطأين المعياريين قيمة دقيقة: <span dir="ltr" style="white-space:nowrap">√(Σ(x − x̄)²)/n</span> على الطلاب، والصيغة نفسها على متوسطات الصفوف.</p>
<p>وللاحتفاظ بالصفوف المكررة اجمع أولًا أرقام أسطر كل صف، ثم ضم قوائم الصفوف المسحوبة.</p>

<h2 id="task">4 مهمتك</h2>
<div class="clab-box clab-box--task">
  <p class="clab-box-title">قارن بين طريقتين</p>
  <p>في البيانات 12 صفًا دراسيًا في كل منها 4 طلاب. اكتب الدالة <code dir="ltr">boot_rows()</code> التي تسحب 48 طالبًا، والدالة <code dir="ltr">boot_classes()</code> التي تسحب 12 صفًا. احسب الخطأين المعياريين للمتوسط من 5000 عيّنة لكل منهما، وقارنهما بالقيمتين الدقيقتين.</p>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R — شيفرة البداية</p>
<pre class="r"><code>centre &lt;- c(52, 55, 57, 60, 61, 63, 65, 66, 68, 71, 73, 77)
d &lt;- data.frame(class = rep(1:12, each = 4), score = rep(centre, each = 4) + c(-6, -2, 2, 6))
# Your code: boot_rows &lt;- function(d) { ... }
# Your code: boot_classes &lt;- function(d) { ... }</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python — شيفرة البداية</p>
<pre class="python"><code>centre = np.array([52, 55, 57, 60, 61, 63, 65, 66, 68, 71, 73, 77])
d = pd.DataFrame({"class": np.repeat(np.arange(1, 13), 4),
                  "score": np.repeat(centre, 4) + np.tile([-6, -2, 2, 6], 12)})
# Your code: def boot_rows(d, rng): ...
# Your code: def boot_classes(d, rng): ...</code></pre>
    </div>
  </div>
</div>

<h2 id="hints">5 تلميحات</h2>
<details class="clab-hint">
  <summary>التلميح 1</summary>
  <p>في R: تعطي <code dir="ltr">split(seq_len(nrow(d)), d$class)</code> أرقام أسطر كل صف. وفي Python: مرّ على <code dir="ltr">d.groupby("class")</code>.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 2</summary>
  <p>يمكن فهرسة القائمة بمواضع مكررة: ففي <code dir="ltr">rows[c(1, 1, 3)]</code> ثلاثة أجزاء.</p>
</details>
<details class="clab-hint">
  <summary>التلميح 3</summary>
  <p>تحقق من الحجم: يجب أن تضم كل عيّنة من الصفوف هنا 48 قيمة.</p>
</details>

<h2 id="solution">6 الحل</h2>
<details class="clab-solution">
  <summary>أظهر الحل</summary>
  <div class="clab-tabs" data-label="لغة البرمجة">
    <div class="clab-panel" data-lang="r" data-title="R">
      <p class="clab-panel-label">R</p>
<pre class="r"><code>centre &lt;- c(52, 55, 57, 60, 61, 63, 65, 66, 68, 71, 73, 77)
d &lt;- data.frame(class = rep(1:12, each = 4), score = rep(centre, each = 4) + c(-6, -2, 2, 6))

boot_rows &lt;- function(d) mean(d$score[sample(nrow(d), replace = TRUE)])
boot_classes &lt;- function(d) {
  rows &lt;- split(seq_len(nrow(d)), d$class)
  picked &lt;- sample(length(rows), replace = TRUE)
  mean(d$score[unlist(rows[picked])])
}

set.seed(11)
se_rows &lt;- sd(replicate(5000, boot_rows(d)))
se_classes &lt;- sd(replicate(5000, boot_classes(d)))
root &lt;- function(x) sqrt(sum((x - mean(x))^2)) / length(x)
round(c(se_rows, root(d$score)), 2)
round(c(se_classes, root(centre)), 2)
round(root(centre) / root(d$score), 2)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>[1] 1.20 1.22
[1] 2.09 2.07
[1] 1.7</code></pre>
    </div>
    <div class="clab-panel" data-lang="py" data-title="Python">
      <p class="clab-panel-label">Python</p>
<pre class="python"><code>import numpy as np
import pandas as pd

centre = np.array([52, 55, 57, 60, 61, 63, 65, 66, 68, 71, 73, 77])
d = pd.DataFrame({"class": np.repeat(np.arange(1, 13), 4),
                  "score": np.repeat(centre, 4) + np.tile([-6, -2, 2, 6], 12)})

def boot_rows(d, rng):
    return d["score"].to_numpy()[rng.integers(len(d), size=len(d))].mean()

def boot_classes(d, rng):
    groups = [g.to_numpy() for _, g in d.groupby("class")["score"]]
    picked = rng.integers(len(groups), size=len(groups))
    return np.concatenate([groups[k] for k in picked]).mean()

rng = np.random.default_rng(11)
se_rows = np.std([boot_rows(d, rng) for _ in range(5000)], ddof=1)
se_classes = np.std([boot_classes(d, rng) for _ in range(5000)], ddof=1)
root = lambda x: float(np.sqrt(((x - x.mean()) ** 2).sum()) / len(x))
print(round(float(se_rows), 2), round(root(d["score"]), 2))
print(round(float(se_classes), 2), round(root(centre), 2))
print(round(root(centre) / root(d["score"]), 2))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output"><code>1.23 1.22
2.07 2.07
1.7</code></pre>
    </div>
  </div>
  <p>يعطي سحب الطلاب خطأ معياريًا نحو 1.2، ويعطي سحب الصفوف نحو 2.1، أي ما يعادل 1.7 مرة. فالطلاب هم أنفسهم، لكن الدرجات الـ 48 تحمل معلومات أقل من 48 درجة مستقلة. ومع المرشّح الوارد في سؤال التوقع يعطي بوتستراب الصفوف نحو 1.6 بدلًا من 2.1، وهي نتيجة تبدو أفضل لكنها خاطئة.</p>
</details>

<h2 id="check">7 تحقق بنفسك</h2>
<div class="clab-box clab-box--check">
  <p class="clab-box-title">إجابتك صحيحة إذا</p>
  <ul>
  <li>كانت القيمتان الدقيقتان 1.22 (الطلاب) و2.07 (الصفوف)؛</li>
  <li>لم تبتعد قيمتا بوتستراب عندك عنهما أكثر من 0.1؛</li>
  <li>كان في كل عيّنة من الصفوف 48 درجة.</li>
  </ul>
</div>

<h2 id="why">8 لماذا يهمّ ذلك؟</h2>
<div class="clab-box clab-box--ai">
  <p class="clab-box-title">اسحب الوحدات التي عُوينت</p>
  <p>القياسات المتكررة لمريض، وتلاميذ مدرسة، والزيارات إلى متجر، كلها عناقيد. وسحب أسطر مفردة يجعل عدم اليقين أصغر مما ينبغي. ويبقى قلة العناقيد مشكلة: فمع 12 صفًا يكون بوتستراب الصفوف نفسه أصغر من اللازم بنحو 4%، لأنه يقسم على 12 لا على 11، وتكون الفترات المبنية عليه أقصر قليلًا مما ينبغي.</p>
</div>

<h2 id="further">9 للتوسع</h2>
<ul>
  <li><strong>كلتاهما:</strong> اجعل أحجام الصفوف مختلفة. لماذا يتغير الآن عدد الأسطر من عيّنة إلى أخرى؟</li>
  <li><strong>كلتاهما:</strong> اجعل مراكز الصفوف كلها 64. أي الطريقتين تعطي الآن قيمة أكبر، ولماذا؟</li>
  <li><strong>كلتاهما:</strong> يشرح درس <a href="/ar/inference/assumptions-robustness/independence-and-dependence/">الاستقلال والاعتماد</a> لماذا تحتاج البيانات العنقودية إلى تحليل آخر.</li>
</ul>

<h2 id="references">10 المراجع</h2>
<ul>
  <li lang="en" dir="ltr">Cameron AC, Gelbach JB, Miller DL (2008). Bootstrap-based improvements for inference with clustered errors. <em>The Review of Economics and Statistics</em> 90(3), 414–427.</li>
  <li lang="en" dir="ltr">Efron B, Tibshirani RJ (1993). <em>An Introduction to the Bootstrap</em>. Chapman &amp; Hall. Chapter 8.</li>
</ul>

{% endraw %}
  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/code-lab/advanced/resampling/permutation-test/">→ السابق: التمرين 11.2، القيمة الاحتمالية ليست صفرًا أبدًا</a>
    <a class="btn" href="/ar/code-lab/advanced/reproducibility/one-clean-run/">التالي: التمرين 12.1، من البيانات الخام إلى النتيجة في تشغيل واحد ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
