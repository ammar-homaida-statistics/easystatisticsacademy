---
layout: default
title: "الدليل 3: متغيران فئويان في R وPython"
description: "تحليل جدول 2 × 2 في R وPython: النسب المئوية وفرق النسبتين ونسبتهما مع فترات الثقة، واختبار مربع كاي واختبار فيشر، وجملة للتقرير."
permalink: /ar/software/two-categorical-variables/
lang: ar
sidebar: false
learning_resource: true
translation_pair: software-two-categorical-variables
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">البرمجيات</span>
      <span class="badge">الدليل 3</span>
      <span class="badge">R وPython</span>
    </div>
    <h1>متغيران فئويان في R وPython</h1>
    <p><a href="/software/two-categorical-variables/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">ابدأ بصف واحد لكل طالب وانتهِ بجملة واحدة للتقرير. تتبع اللغتان الخطوات الخمس نفسها وتعطيان الأعداد نفسها.</p>
    <p class="muted-mini">البيانات مبتكرة: 124 طالبًا، مع البرنامج (mentoring: مع إرشاد، أو regular: البرنامج العادي)، وهل نجح الطالب في المقرر.</p>
    <noscript><p class="muted-mini">من دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/software/" hreflang="en" lang="en" dir="ltr">Software overview (English)</a>
      <a class="btn btn-outline" href="/ar/software/compare-two-groups/">الدليل 2: مقارنة مجموعتين</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="في هذه الصفحة"><details><summary>في هذه الصفحة</summary><ol>
  <li><a href="#start">قبل أن تبدأ</a></li>
  <li><a href="#load">الخطوة 1: التحميل والعدّ</a></li>
  <li><a href="#table">الخطوة 2: الجدول والنسب المئوية</a></li>
  <li><a href="#difference">الخطوة 3: الفرق والنسبة مع فترتي الثقة</a></li>
  <li><a href="#test">الخطوة 4: الاختبار</a></li>
  <li><a href="#report">الخطوة 5: التقرير</a></li>
  <li><a href="#differences">أين قد تفاجئك البرامج</a></li>
  <li><a href="#practice">اختبر نفسك</a></li>
  <li><a href="#references">المراجع</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="start">قبل أن تبدأ</h2>
<p>السؤال: هل يختلف معدل النجاح بين طلاب برنامج الإرشاد وطلاب البرنامج العادي؟ كلا المتغيرين فئوي، ولذلك لا تصلح هنا المتوسطات ولا اختبارات t. نحن نقارن نسبتين مئويتين.</p>
<p>يظهر كل طالب مرة واحدة وينتمي إلى مجموعة واحدة. أما إذا قيس الأشخاص أنفسهم قبل البرنامج وبعده فاستخدم <a href="/ar/inference/classical-tests/mcnemar-test/">اختبار ماكنمار</a>.</p>
<p>تحتاج إلى <span dir="ltr" style="white-space:nowrap">R 4.0</span> أو أحدث، أو إلى <span dir="ltr" style="white-space:nowrap">Python 3</span> مع pandas و<span dir="ltr" style="white-space:nowrap">SciPy 1.11</span> أو أحدث. المخرجات أدناه من <span dir="ltr" style="white-space:nowrap">R 4.3.3</span> و<span dir="ltr" style="white-space:nowrap">pandas 3.0.5</span> و<span dir="ltr" style="white-space:nowrap">SciPy 1.18.1</span>.</p>
<ul>
  <li><a href="/software/two-categorical-variables/mentoring.csv" download>البيانات: mentoring.csv</a></li>
  <li><a href="/software/two-categorical-variables/two-categorical-variables.R" download>نص R: two-categorical-variables.R</a></li>
  <li><a href="/software/two-categorical-variables/two-categorical-variables.py" download>نص Python: two-categorical-variables.py</a></li>
</ul>

<h2 id="load">الخطوة 1: التحميل والعدّ</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>url &lt;- "https://easystatisticsacademy.com/software/two-categorical-variables/mentoring.csv"
d &lt;- read.csv(url, na.strings = "")
table(d$program, d$passed, useNA = "ifany")
d &lt;- d[!is.na(d$passed), ]</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>
            no yes &lt;NA&gt;
  mentoring  9  41    1
  regular   26  44    3</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import pandas as pd
from scipy import stats

url = "https://easystatisticsacademy.com/software/two-categorical-variables/mentoring.csv"
d = pd.read_csv(url)
print(pd.crosstab(d["program"], d["passed"].fillna("missing")))
d = d.dropna(subset=["passed"])</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>passed     missing  no  yes
program
mentoring        1   9   41
regular          3  26   44</code></pre>
  </div>
</div>
<p>لا توجد نتيجة لأربعة طلاب: واحد في برنامج الإرشاد وثلاثة في البرنامج العادي. فيبقى 50 طالبًا و70 طالبًا. ابدأ بعدّ القيم المفقودة، لأن اللغتين تستبعدانها من الجدول من دون أي رسالة. تظهر في R باستخدام <code dir="ltr">useNA</code>، وفي pandas باستخدام <code dir="ltr">fillna</code>.</p>

<h2 id="table">الخطوة 2: الجدول والنسب المئوية</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>d$passed &lt;- factor(d$passed, levels = c("yes", "no"))
tab &lt;- table(d$program, d$passed)
tab
round(100 * prop.table(tab, margin = 1), 1)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>
            yes no
  mentoring  41  9
  regular    44 26

             yes   no
  mentoring 82.0 18.0
  regular   62.9 37.1</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>tab = pd.crosstab(d["program"], d["passed"])[["yes", "no"]]
print(tab)
print((100 * tab.div(tab.sum(axis=1), axis=0)).round(1))</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>passed     yes  no
program
mentoring   41   9
regular     44  26
passed      yes    no
program
mentoring  82.0  18.0
regular    62.9  37.1</code></pre>
  </div>
</div>
<svg viewBox="0 0 340 170" role="img" aria-labelledby="tc-t tc-d" direction="ltr" style="display:block;width:100%;max-width:480px;height:auto;margin:1rem auto" font-size="13" fill="#102a43"><title id="tc-t">نسبة الناجحين بحسب البرنامج</title><desc id="tc-d">مخطط أعمدة أفقي يبدأ من الصفر. مع إرشاد (mentoring): نجح 41 من 50 أي 82.0%. من دون إرشاد (regular): نجح 44 من 70 أي 62.9%.</desc><line x1="20" x2="20" y1="10" y2="140" stroke="#dce7ec"/><text x="20" y="158" text-anchor="middle">0%</text><line x1="95" x2="95" y1="10" y2="140" stroke="#dce7ec"/><text x="95" y="158" text-anchor="middle">25%</text><line x1="170" x2="170" y1="10" y2="140" stroke="#dce7ec"/><text x="170" y="158" text-anchor="middle">50%</text><line x1="245" x2="245" y1="10" y2="140" stroke="#dce7ec"/><text x="245" y="158" text-anchor="middle">75%</text><line x1="320" x2="320" y1="10" y2="140" stroke="#dce7ec"/><text x="320" y="158" text-anchor="middle">100%</text><text x="20" y="26">mentoring: 41 / 50</text><rect x="20" y="32" width="246.0" height="26" fill="#0f766e"/><text x="260.0" y="50" fill="#fff" text-anchor="end">82.0%</text><text x="20" y="88">regular: 44 / 70</text><rect x="20" y="94" width="188.6" height="26" fill="#9a3412"/><text x="202.6" y="112" fill="#fff" text-anchor="end">62.9%</text></svg>
<p>حجما المجموعتين مختلفان، فقارن النسب المئوية لا التكرارات. ويجب أن يكون مجموع النسب 100 <strong>داخل كل برنامج</strong>، لأن البرنامج هو المجموعة التي نقارنها. نجح هنا 82.0% من طلاب الإرشاد و62.9% من طلاب البرنامج العادي.</p>
<p>أما النسب داخل الأعمدة فتجيب عن سؤال آخر: ما نسبة طلاب الإرشاد بين الناجحين؟ إنها 41 من 85، أي 48.2%، وهي تعتمد على عدد الطلاب الذين انضموا إلى كل برنامج.</p>

<h2 id="difference">الخطوة 3: الفرق والنسبة مع فترتي الثقة</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>x &lt;- unname(tab[, "yes"])
n &lt;- unname(rowSums(tab))
p &lt;- x / n
w1 &lt;- prop.test(x[1], n[1], correct = FALSE)$conf.int   # Wilson interval, mentoring
w2 &lt;- prop.test(x[2], n[2], correct = FALSE)$conf.int   # Wilson interval, regular
rd &lt;- p[1] - p[2]
rd_ci &lt;- rd + c(-sqrt((p[1] - w1[1])^2 + (w2[2] - p[2])^2),
                sqrt((w1[2] - p[1])^2 + (p[2] - w2[1])^2))
round(100 * c(difference = rd, low = rd_ci[1], high = rd_ci[2]), 1)

rr &lt;- p[1] / p[2]
se &lt;- sqrt(sum(1 / x - 1 / n))
rr_ci &lt;- exp(log(rr) + c(-1, 1) * qnorm(0.975) * se)
round(c(ratio = rr, low = rr_ci[1], high = rr_ci[2]), 2)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>difference        low       high
      19.1        2.7       33.5
ratio   low  high
 1.30  1.04  1.63</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>x1, x2 = (int(v) for v in tab["yes"])
n1, n2 = (int(v) for v in tab.sum(axis=1))
p1, p2 = x1 / n1, x2 / n2
w1 = stats.binomtest(x1, n1).proportion_ci(method="wilson")
w2 = stats.binomtest(x2, n2).proportion_ci(method="wilson")
rd = p1 - p2
low = rd - ((p1 - w1.low) ** 2 + (w2.high - p2) ** 2) ** 0.5
high = rd + ((w1.high - p1) ** 2 + (p2 - w2.low) ** 2) ** 0.5
print(f"difference {100 * rd:.1f}, 95% CI {100 * low:.1f} to {100 * high:.1f}")

rr = stats.contingency.relative_risk(x1, n1, x2, n2)
ci = rr.confidence_interval()
print(f"ratio {rr.relative_risk:.2f}, 95% CI {ci.low:.2f} to {ci.high:.2f}")</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>difference 19.1, 95% CI 2.7 to 33.5
ratio 1.30, 95% CI 1.04 to 1.63</code></pre>
  </div>
</div>
<p>الفرق 19.1 نقطة مئوية، وفترة الثقة 95% من 2.7 إلى 33.5. وهي مبنية من فترتي ويلسون للمجموعتين (Newcombe, 1998). أما الفترة البسيطة التي يعطيها <code dir="ltr">prop.test()</code> من دون تصحيح فهي من 3.6 إلى 34.7. ويقارن <a href="/ar/inference/confidence-intervals/ci-for-difference-of-proportions/">درس الفرق بين نسبتين</a> بين الطريقتين.</p>
<p>النسبة بين المعدلين 1.30: أي إن معدل النجاح مع الإرشاد يساوي 1.30 مرة المعدل من دونه. وتُحسب فترتها، من 1.04 إلى 1.63، على المقياس اللوغاريتمي (Katz et al., 1978). اذكر النسبتين المئويتين مع أي من العددين. فالنسبة وحدها لا تبيّن هل نقارن 82% مع 63% أم 8.2% مع 6.3%.</p>

<h2 id="test">الخطوة 4: الاختبار</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>test &lt;- chisq.test(tab, correct = FALSE)
test$expected
test
fisher.test(tab)$p.value</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>
                 yes       no
  mentoring 35.41667 14.58333
  regular   49.58333 20.41667

	Pearson's Chi-squared test

data:  tab
X-squared = 5.1734, df = 1, p-value = 0.02294

[1] 0.02612561</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>test = stats.chi2_contingency(tab, correction=False)
print(test.expected_freq.round(2))
print(f"chi-square = {test.statistic:.4f}, df = {test.dof}, p = {test.pvalue:.5f}")
print(f"Fisher p = {stats.fisher_exact(tab).pvalue:.5f}")</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>[[35.42 14.58]
 [49.58 20.42]]
chi-square = 5.1734, df = 1, p = 0.02294
Fisher p = 0.02613</code></pre>
  </div>
</div>
<p>التكرارات المتوقعة هي ما نتوقعه، بمعرفة مجاميع الصفوف والأعمدة، لو كان البرنامج والنتيجة مستقلين. وأصغرها 14.58. وتطلب قاعدة شائعة ألا يقل التكرار عن 5 في كل خلية، ولذلك فإن <a href="/ar/inference/classical-tests/chi-square-independence-test/">اختبار مربع كاي</a> مناسب. ومع التكرارات المتوقعة الصغيرة استخدم <a href="/ar/inference/classical-tests/fisher-exact-vs-chi-square/">اختبار فيشر الدقيق</a>. ويؤدي الاختباران هنا إلى الاستنتاج نفسه: <span dir="ltr" style="white-space:nowrap">p = 0.023</span> و<span dir="ltr" style="white-space:nowrap">p = 0.026</span>.</p>
<p>تعني القيمة الاحتمالية أن تساوي معدلي النجاح لا يلائم البيانات جيدًا. وهي لا تقيس قوة الارتباط. لمعرفة ذلك اقرأ الفترة من الخطوة 3.</p>

<h2 id="report">الخطوة 5: التقرير</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>sprintf("difference %.1f points, 95%% CI %.1f to %.1f, chi-square(%d) = %.2f, p = %.3f",
        100 * rd, 100 * rd_ci[1], 100 * rd_ci[2],
        as.integer(test$parameter), test$statistic, test$p.value)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>[1] "difference 19.1 points, 95% CI 2.7 to 33.5, chi-square(1) = 5.17, p = 0.023"</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>print(f"difference {100 * rd:.1f} points, 95% CI {100 * low:.1f} to {100 * high:.1f}, "
      f"chi-square({test.dof}) = {test.statistic:.2f}, p = {test.pvalue:.3f}")</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>difference 19.1 points, 95% CI 2.7 to 33.5, chi-square(1) = 5.17, p = 0.023</code></pre>
  </div>
</div>
<div class="concept-box"><strong>فقرة للتقرير:</strong><p>توفرت النتائج لـ 50 طالبًا في برنامج الإرشاد و70 طالبًا في البرنامج العادي (وكانت 4 نتائج مفقودة). بلغ معدل النجاح 82.0% (41 من 50) و62.9% (44 من 70)، أي بفرق 19.1 نقطة مئوية (فترة الثقة 95% من 2.7 إلى 33.5؛ اختبار مربع كاي، <span dir="ltr" style="white-space:nowrap">χ²(1) = 5.17</span>، <span dir="ltr" style="white-space:nowrap">p = 0.023</span>). اختار الطلاب البرنامج بأنفسهم، ولذلك قد تكون للفرق أسباب أخرى.</p></div>

<h2 id="differences">أين قد تفاجئك البرامج</h2>
<div style="max-width:100%;overflow-x:auto">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>إعدادات افتراضية وتعريفات تغيّر النتيجة</caption>
<thead><tr><th scope="col">الموضوع</th><th scope="col">R</th><th scope="col">Python</th></tr></thead>
<tbody>
<tr><th scope="row">تصحيح ييتس في جدول <span dir="ltr" style="white-space:nowrap">2 × 2</span></th><td>مفعّل افتراضيًا في <code dir="ltr">chisq.test()</code></td><td>مفعّل افتراضيًا في <code dir="ltr">chi2_contingency()</code></td></tr>
<tr><th scope="row">كيفية إيقافه</th><td><code dir="ltr">correct = FALSE</code></td><td><code dir="ltr">correction=False</code></td></tr>
<tr><th scope="row">القيم المفقودة في الجدول</th><td>تُستبعد، ويظهرها <code dir="ltr">useNA = "ifany"</code></td><td>يستبعدها <code dir="ltr">crosstab()</code></td></tr>
<tr><th scope="row">نسبة الأرجحية من اختبار فيشر</th><td>2.67، تقدير شرطي</td><td>2.69، من الجدول</td></tr>
<tr><th scope="row">نسبة الخطر</th><td>غير موجودة في R الأساسية</td><td><code dir="ltr">relative_risk()</code></td></tr>
</tbody>
</table>
</div>
<p>الصف الأول هو الأهم. فبالإعداد الافتراضي تعطي اللغتان <span dir="ltr" style="white-space:nowrap">χ² = 4.29</span> و<span dir="ltr" style="white-space:nowrap">p = 0.038</span> بدلًا من 5.17 و0.023. يجعل التصحيح الاختبار أكثر تحفظًا. اختر إحدى الصيغتين قبل رؤية النتيجة، واذكرها في التقرير.</p>

<h2 id="practice">اختبر نفسك</h2>
<details class="clab-answer">
  <summary>1. يقول تقرير: «يجعل الإرشاد احتمال النجاح 2.69 مرة احتماله من دونه». ما الخطأ؟</summary>
  <p>العدد 2.69 هو نسبة الأرجحية، <span dir="ltr" style="white-space:nowrap">(41/9) / (44/26)</span>. أما معدل النجاح فيعادل 1.30 مرة المعدل الآخر. والنجاح شائع هنا، ولذلك تتباعد النسبتان. وعبارة «يجعل الإرشاد» مشكلة ثانية، لأن الطلاب لم يوزَّعوا عشوائيًا.</p>
</details>
<details class="clab-answer">
  <summary>2. حلّلت الرسوب بدلًا من النجاح. أي النتائج تتغير؟</summary>
  <p>يصبح المعدلان 18.0% و37.1%. والفرق <span dir="ltr" style="white-space:nowrap">−19.1</span> نقطة، أي بالمقدار نفسه وبإشارة معاكسة، ولا يتغير الاختبار. أما النسبة فتتغير: <span dir="ltr" style="white-space:nowrap">18.0/37.1 = 0.48</span>. فعبارة «1.30 مرة معدل النجاح» وعبارة «نحو نصف معدل الرسوب» تصفان الجدول نفسه. وهذا سبب آخر لذكر النسبتين المئويتين.</p>
</details>
<details class="clab-answer">
  <summary>3. هل يمكن أن تغيّر النتائج الأربع المفقودة الاستنتاج؟</summary>
  <p>نعم. لنفترض أن الطالب المفقود من برنامج الإرشاد رسب وأن الثلاثة الآخرين نجحوا. عندئذ يصبح المعدلان <span dir="ltr" style="white-space:nowrap">41/51 = 80.4%</span> و<span dir="ltr" style="white-space:nowrap">47/73 = 64.4%</span>، والفرق 16.0 نقطة، ويعطي الاختبار <span dir="ltr" style="white-space:nowrap">p = 0.053</span>. هذه أسوأ حالة وليست الأرجح. وهي تبيّن أن بضع قيم مفقودة قد تكون مؤثرة.</p>
</details>

<h2 id="references">المراجع</h2>
<ul>
  <li><span dir="ltr">Newcombe, R. G. (1998). Interval estimation for the difference between independent proportions: comparison of eleven methods. <em>Statistics in Medicine</em>, 17(8), 873–890.</span></li>
  <li><span dir="ltr">Katz, D., Baptista, J., Azen, S. P., &amp; Pike, M. C. (1978). Obtaining confidence intervals for the risk ratio in cohort studies. <em>Biometrics</em>, 34(3), 469–474.</span></li>
  <li>وثائق R: ‏<code dir="ltr">?chisq.test</code> و<code dir="ltr">?prop.test</code> و<code dir="ltr">?fisher.test</code>.</li>
  <li>وثائق SciPy: ‏<code dir="ltr">chi2_contingency</code> و<code dir="ltr">fisher_exact</code> و<code dir="ltr">relative_risk</code>.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/software/compare-two-groups/">→ الدليل 2: مقارنة مجموعتين</a>
    <a class="btn" href="/ar/applied-statistics/effect-sizes/">التالي: أحجام الأثر والتفسير ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
