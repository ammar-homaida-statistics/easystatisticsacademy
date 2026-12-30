---
layout: default
title: "الدليل 5: مقارنة عدة مجموعات في R وPython"
description: "تحليل التباين الأحادي في R وPython: الرسم واختبار F ونسخة ويلش ومقارنات توكي مع فتراتها وحجم الأثر، ثم فقرة للتقرير."
permalink: /ar/software/compare-several-groups/
lang: ar
sidebar: false
learning_resource: true
translation_pair: software-compare-several-groups
---
{% include code-lab-styles.html %}

<section class="hero hero-section">
  <div class="hero-card">
    <div class="badge-row">
      <span class="badge">البرمجيات</span>
      <span class="badge">الدليل 5</span>
      <span class="badge">R وPython</span>
    </div>
    <h1>مقارنة عدة مجموعات في R وPython</h1>
    <p><a href="/software/compare-several-groups/" lang="en" dir="ltr">English version</a></p>
    <p class="lead">ابدأ بثلاث مجموعات ومتغير نتيجة عددي واحد، وانتهِ بفقرة للتقرير. تتبع اللغتان الخطوات الخمس نفسها وتعطيان الأعداد نفسها.</p>
    <p class="muted-mini">البيانات مبتكرة: 60 طالبًا وُزّعوا عشوائيًا على ثلاث طرائق للدراسة، مع درجاتهم في اختبار.</p>
    <noscript><p class="muted-mini">من دون JavaScript تظهر نسختا R وPython إحداهما تحت الأخرى.</p></noscript>
    <div class="hero-actions">
      <a class="btn btn-outline" href="/ar/software/">نظرة عامة على البرمجيات</a>
      <a class="btn btn-outline" href="/ar/software/compare-two-groups/">الدليل 2: مقارنة مجموعتين</a>
    </div>
  </div>
</section>

<nav class="esa-lesson-toc" aria-label="في هذه الصفحة"><details><summary>في هذه الصفحة</summary><ol>
  <li><a href="#start">قبل أن تبدأ</a></li>
  <li><a href="#load">الخطوة 1: التحميل والنظر إلى البيانات</a></li>
  <li><a href="#anova">الخطوة 2: تحليل التباين الأحادي</a></li>
  <li><a href="#check">الخطوة 3: الفحص، ونسخة ويلش</a></li>
  <li><a href="#which">الخطوة 4: أي المجموعات تختلف؟</a></li>
  <li><a href="#report">الخطوة 5: التقرير</a></li>
  <li><a href="#differences">أين قد تفاجئك البرامج</a></li>
  <li><a href="#practice">اختبر نفسك</a></li>
  <li><a href="#references">المراجع</a></li>
</ol></details></nav>

<section>
<div class="content-narrow clab">

<h2 id="start">قبل أن تبدأ</h2>
<p>السؤال: هل تختلف متوسطات الدرجات بين الطرائق الثلاث، وإن اختلفت فبين أيها؟ المجموعات هي <code dir="ltr">reread</code> (إعادة قراءة النص) و<code dir="ltr">notes</code> (كتابة الملاحظات) و<code dir="ltr">quiz</code> (حل أسئلة تدريبية).</p>
<p>يفترض تحليل التباين الأحادي أن المشاهدات مستقلة، وأن الأخطاء تتبع التوزيع الطبيعي، وأن تباين الأخطاء واحد في كل المجموعات. ومع مجموعتين يعطي القيمة الاحتمالية نفسها التي يعطيها اختبار t بتباين مشترك. ويشرح درس <a href="/ar/inference/classical-tests/one-way-anova-f-test/">تحليل التباين الأحادي</a> إحصاءة F.</p>
<p>تحتاج إلى <span dir="ltr" style="white-space:nowrap">R 4.0</span> أو أحدث، أو إلى <span dir="ltr" style="white-space:nowrap">Python 3</span> مع pandas وMatplotlib و<span dir="ltr" style="white-space:nowrap">SciPy 1.16</span> أو أحدث، لأن نسخة ويلش في <code dir="ltr">f_oneway()</code> أُضيفت في 1.16. المخرجات أدناه من <span dir="ltr" style="white-space:nowrap">R 4.3.3</span> و<span dir="ltr" style="white-space:nowrap">pandas 3.0.5</span> و<span dir="ltr" style="white-space:nowrap">SciPy 1.18.1</span>.</p>
<ul>
  <li><a href="/software/compare-several-groups/study-methods.csv" download>البيانات: study-methods.csv</a></li>
  <li><a href="/software/compare-several-groups/compare-several-groups.R" download>نص R: compare-several-groups.R</a></li>
  <li><a href="/software/compare-several-groups/compare-several-groups.py" download>نص Python: compare-several-groups.py</a></li>
</ul>

<h2 id="load">الخطوة 1: التحميل والنظر إلى البيانات</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>url &lt;- "https://easystatisticsacademy.com/software/compare-several-groups/study-methods.csv"
d &lt;- read.csv(url)
d$method &lt;- factor(d$method, levels = c("reread", "notes", "quiz"))
d &lt;- d[!is.na(d$score), ]
s &lt;- split(d$score, d$method)
round(rbind(n = lengths(s), mean = sapply(s, mean), sd = sapply(s, sd)), 2)
boxplot(score ~ method, data = d)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>     reread notes  quiz
n     19.00 20.00 19.00
mean  66.84 72.35 76.47
sd     9.42  7.39  8.66</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats

url = "https://easystatisticsacademy.com/software/compare-several-groups/study-methods.csv"
d = pd.read_csv(url).dropna(subset=["score"])
order = ["reread", "notes", "quiz"]
groups = [d.loc[d["method"] == m, "score"] for m in order]
table = d.groupby("method")["score"].agg(["count", "mean", "std"])
print(table.loc[order].round(2))
plt.boxplot(groups)
plt.xticks([1, 2, 3], order)
plt.show()</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>        count   mean   std
method
reread     19  66.84  9.42
notes      20  72.35  7.39
quiz       19  76.47  8.66</code></pre>
  </div>
</div>
<p>لا توجد درجة لطالبين، فيبقى 58 طالبًا: 19 و20 و19. وترتفع المتوسطات من 66.84 إلى 76.47، والانحرافات المعيارية هي 9.42 و7.39 و8.66.</p>
<svg viewBox="0 0 340 230" role="img" aria-labelledby="csg-fig-t csg-fig-d" direction="ltr" style="display:block;width:100%;max-width:520px;height:auto;margin:1rem auto" font-size="13" fill="#102a43"><title id="csg-fig-t">درجات المجموعات الثلاث</title><desc id="csg-fig-d">كل درجة نقطة، مع خط عند متوسط المجموعة: 66.84 لمجموعة reread و72.35 لمجموعة notes و76.47 لمجموعة quiz. وتتداخل المجموعات كثيرًا.</desc><line x1="40" x2="328" y1="190.0" y2="190.0" stroke="#dce7ec"/><text x="34" y="194" text-anchor="end">50</text><line x1="40" x2="328" y1="145.5" y2="145.5" stroke="#dce7ec"/><text x="34" y="150" text-anchor="end">60</text><line x1="40" x2="328" y1="101.0" y2="101.0" stroke="#dce7ec"/><text x="34" y="105" text-anchor="end">70</text><line x1="40" x2="328" y1="56.5" y2="56.5" stroke="#dce7ec"/><text x="34" y="60" text-anchor="end">80</text><line x1="40" x2="328" y1="12.0" y2="12.0" stroke="#dce7ec"/><text x="34" y="16" text-anchor="end">90</text><text x="90" y="209" text-anchor="middle">reread</text><circle cx="90" cy="176.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="172.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="167.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="154.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="145.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="141.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="136.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="127.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="118.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="109.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="81" cy="109.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="105.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="81" cy="105.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="101.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="81" cy="101.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="92.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="43.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="90" cy="38.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="81" cy="38.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><line x1="60" x2="120" y1="115.1" y2="115.1" stroke="#9a3412" stroke-width="2.5"/><text x="184" y="209" text-anchor="middle">notes</text><circle cx="184" cy="154.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="136.6" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="123.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="114.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="175" cy="114.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="109.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="175" cy="109.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="101.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="175" cy="101.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="96.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="175" cy="96.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="92.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="83.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="78.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="69.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="56.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="175" cy="56.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="43.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="175" cy="43.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="184" cy="29.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><line x1="154" x2="214" y1="90.5" y2="90.5" stroke="#9a3412" stroke-width="2.5"/><text x="278" y="209" text-anchor="middle">quiz</text><circle cx="278" cy="145.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="127.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="118.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="269" cy="118.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="96.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="269" cy="96.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="92.1" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="83.2" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="78.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="60.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="269" cy="60.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="56.5" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="52.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="269" cy="52.0" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="38.7" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="29.8" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="25.3" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="20.9" r="3.2" fill="#0f766e" fill-opacity=".75"/><circle cx="278" cy="16.4" r="3.2" fill="#0f766e" fill-opacity=".75"/><line x1="248" x2="308" y1="72.2" y2="72.2" stroke="#9a3412" stroke-width="2.5"/><text x="184" y="226" text-anchor="middle">الطريقة؛ رأسيًا: الدرجة</text></svg>
<p>انظر إلى الرسم قبل الاختبار. تتداخل المجموعات كثيرًا، ولا توجد قيمة متطرفة، والتشتت متقارب. والفروق بين المتوسطات أصغر من المدى داخل كل مجموعة.</p>

<h2 id="anova">الخطوة 2: تحليل التباين الأحادي</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>fit &lt;- aov(score ~ method, data = d)
summary(fit)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>            Df Sum Sq Mean Sq F value  Pr(&gt;F)
method       2    888   443.8   6.127 0.00396 **
Residuals   55   3984    72.4</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>n, k = len(d), len(groups)
ss_between = sum(len(g) * (g.mean() - d["score"].mean()) ** 2 for g in groups)
ss_within = sum(((g - g.mean()) ** 2).sum() for g in groups)
ms_within = ss_within / (n - k)
print(f"between: SS {ss_between:.1f}, df {k - 1}, MS {ss_between / (k - 1):.1f}")
print(f"within:  SS {ss_within:.1f}, df {n - k}, MS {ms_within:.1f}")
res = stats.f_oneway(*groups)
print(f"F = {res.statistic:.3f}, p = {res.pvalue:.4f}")</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>between: SS 887.6, df 2, MS 443.8
within:  SS 3983.8, df 55, MS 72.4
F = 6.127, p = 0.0040</code></pre>
  </div>
</div>
<p>تقارن إحصاءة F تقديرين للتباين: 443.8 بين المجموعات و72.4 داخلها. ونسبتهما 6.13، والقيمة الاحتمالية <span dir="ltr" style="white-space:nowrap">p = 0.0040</span>. فلو كانت متوسطات المجتمعات الثلاثة متساوية لظهرت قيمة F بهذا الحجم أو أكبر في نحو 4 من كل 1,000 دراسة.</p>
<p>يقول الاختبار إن المتوسطات ليست كلها متساوية. ولا يقول أيها يختلف ولا بكم. وتجيب الخطوتان 4 و5 عن ذلك.</p>

<h2 id="check">الخطوة 3: الفحص، ونسخة ويلش</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>plot(fitted(fit), resid(fit)); abline(h = 0)
qqnorm(resid(fit)); qqline(resid(fit))
round(range(rstandard(fit)), 2)
w &lt;- oneway.test(score ~ method, data = d)
sprintf("Welch: F = %.2f, df = %.0f and %.1f, p = %.4f",
        w$statistic, w$parameter[1], w$parameter[2], w$p.value)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>[1] -1.99  2.07
[1] "Welch: F = 5.30, df = 2 and 36.0, p = 0.0096"</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>fitted = d.groupby("method")["score"].transform("mean")
resid = d["score"] - fitted
size = d.groupby("method")["score"].transform("count")
plt.scatter(fitted, resid)
plt.axhline(0)
plt.show()
stats.probplot(resid, plot=plt)
plt.show()
standardized = resid / (ms_within * (1 - 1 / size)) ** 0.5
print(round(standardized.min(), 2), round(standardized.max(), 2))
w = stats.f_oneway(*groups, equal_var=False)
print(f"Welch: F = {w.statistic:.2f}, p = {w.pvalue:.4f}")</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>-1.99 2.07
Welch: F = 5.30, p = 0.0096</code></pre>
  </div>
</div>
<ul>
  <li><strong>التشتت:</strong> أكبر انحراف معياري يساوي 1.3 من أصغرها (9.42 و7.39). ولا يدعو ذلك إلى القلق حين تكون أحجام المجموعات متقاربة.</li>
  <li><strong>الأخطاء:</strong> تمتد البواقي المعيارية من <span dir="ltr" style="white-space:nowrap">−1.99</span> إلى 2.07، وتقع نقاط مخطط <span dir="ltr" style="white-space:nowrap">Q–Q</span> قريبة من الخط.</li>
  <li><strong>الاستقلال:</strong> لا يستطيع أي رسم إظهاره. فهو يأتي من التصميم: وُزّع كل طالب على حدة وله درجة واحدة.</li>
</ul>
<p>لا تفترض نسخة ويلش تساوي التباينات. وهي تعطي هنا <span dir="ltr" style="white-space:nowrap">F = 5.30</span> و<span dir="ltr" style="white-space:nowrap">p = 0.0096</span>، والاستنتاج واحد. وحين يختلف التشتت وتختلف أحجام المجموعات معًا قد يخطئ الاختبار التقليدي خطأً واضحًا، وتكون نسخة ويلش الاختيار الأسلم. اخترها قبل أن ترى النتائج، لا بعد اختبار لتساوي التباينات.</p>

<h2 id="which">الخطوة 4: أي المجموعات تختلف؟</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>round(TukeyHSD(fit)$method, 3)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>              diff    lwr    upr p adj
notes-reread 5.508 -1.060 12.075 0.117
quiz-reread  9.632  2.980 16.283 0.003
quiz-notes   4.124 -2.444 10.691 0.293</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>tukey = stats.tukey_hsd(*groups)
ci = tukey.confidence_interval()
for i, j in [(1, 0), (2, 0), (2, 1)]:
    print(f"{order[i]}-{order[j]}: {tukey.statistic[i, j]:.3f} "
          f"({ci.low[i, j]:.3f} to {ci.high[i, j]:.3f}), p = {tukey.pvalue[i, j]:.3f}")</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>notes-reread: 5.508 (-1.060 to 12.075), p = 0.117
quiz-reread: 9.632 (2.980 to 16.283), p = 0.003
quiz-notes: 4.124 (-2.444 to 10.691), p = 0.293</code></pre>
  </div>
</div>
<p>تقارن طريقة توكي كل زوج من المجموعات، وتُبقي احتمال ظهور فرق كاذب واحد على الأقل عند 5% للعائلة كلها إذا تحققت الافتراضات. وتُظهر الفترات أكثر مما تُظهره القيم الاحتمالية:</p>
<ul>
  <li><strong><span dir="ltr" style="white-space:nowrap">quiz − reread</span>:</strong> 9.6 نقطة، والفترة 95% من 3.0 إلى 16.3. تدعم البيانات وجود فرق.</li>
  <li><strong><span dir="ltr" style="white-space:nowrap">notes − reread</span>:</strong> 5.5 نقطة، والفترة من <span dir="ltr" style="white-space:nowrap">−1.1</span> إلى 12.1. تسمح البيانات بعدم وجود فرق، وتسمح أيضًا بفرق كبير.</li>
  <li><strong><span dir="ltr" style="white-space:nowrap">quiz − notes</span>:</strong> 4.1 نقطة، والفترة من <span dir="ltr" style="white-space:nowrap">−2.4</span> إلى 10.7. لا حسم هنا أيضًا.</li>
</ul>
<p>الفترة التي تحوي 0 لا تُثبت أن الطريقتين متساويتان. ويقارن درس <a href="/ar/inference/classical-tests/post-hoc-tests-and-multiple-comparisons-preview/">المقارنات البعدية</a> طريقة توكي بطرائق أخرى.</p>

<h2 id="report">الخطوة 5: التقرير</h2>
<div class="clab-tabs" data-label="لغة البرمجة">
  <div class="clab-panel" data-lang="r" data-title="R">
    <p class="clab-panel-label">R</p>
<pre class="r" tabindex="0"><code>a &lt;- summary(fit)[[1]]
ss &lt;- a[["Sum Sq"]]
eta2 &lt;- ss[1] / sum(ss)
omega2 &lt;- (ss[1] - a$Df[1] * a[["Mean Sq"]][2]) / (sum(ss) + a[["Mean Sq"]][2])
sprintf("F(%d, %d) = %.2f, p = %.4f, eta squared %.2f, omega squared %.2f",
        a$Df[1], a$Df[2], a[["F value"]][1], a[["Pr(&gt;F)"]][1], eta2, omega2)</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>[1] "F(2, 55) = 6.13, p = 0.0040, eta squared 0.18, omega squared 0.15"</code></pre>
  </div>
  <div class="clab-panel" data-lang="py" data-title="Python">
    <p class="clab-panel-label">Python</p>
<pre class="python" tabindex="0"><code>ss_total = ss_between + ss_within
eta2 = ss_between / ss_total
omega2 = (ss_between - (k - 1) * ms_within) / (ss_total + ms_within)
print(f"F({k - 1}, {n - k}) = {res.statistic:.2f}, p = {res.pvalue:.4f}, "
      f"eta squared {eta2:.2f}, omega squared {omega2:.2f}")</code></pre>
<p class="clab-output-label">المخرجات</p>
<pre class="clab-output" tabindex="0"><code>F(2, 55) = 6.13, p = 0.0040, eta squared 0.18, omega squared 0.15</code></pre>
  </div>
</div>
<p>مربع إيتا هو حصة التباين الواقعة بين المجموعات في هذه البيانات: 888 من 4,871، أي 18%. وهو في المتوسط أكبر مما ينبغي بوصفه تقديرًا للمجتمع. ويصحح مربع أوميغا معظم ذلك ويعطي 15%.</p>
<div class="concept-box"><strong>فقرة للتقرير:</strong><p>وُزّع ستون طالبًا عشوائيًا على ثلاث طرائق للدراسة، وأتم الاختبار 58 منهم. كان متوسط الدرجات 66.8 (الانحراف المعياري 9.4) لإعادة القراءة، و72.4 (الانحراف المعياري 7.4) للملاحظات، و76.5 (الانحراف المعياري 8.7) للأسئلة التدريبية. واختلفت المتوسطات (تحليل التباين الأحادي، <span dir="ltr" style="white-space:nowrap">F(2, 55) = 6.13</span>، <span dir="ltr" style="white-space:nowrap">p = 0.004</span>، <span dir="ltr" style="white-space:nowrap">ω² = 0.15</span>). وفي مقارنات توكي زاد متوسط الأسئلة التدريبية على إعادة القراءة 9.6 نقطة (فترة الثقة 95% من 3.0 إلى 16.3). وكان الفرقان الآخران غير محسومين: 5.5 نقطة (من <span dir="ltr" style="white-space:nowrap">−1.1</span> إلى 12.1) للملاحظات مقابل إعادة القراءة، و4.1 نقطة (من <span dir="ltr" style="white-space:nowrap">−2.4</span> إلى 10.7) للأسئلة التدريبية مقابل الملاحظات.</p></div>

<h2 id="differences">أين قد تفاجئك البرامج</h2>
<div style="max-width:100%;overflow-x:auto">
<table style="display:table;min-width:0;white-space:normal;overflow-wrap:normal">
<caption>الفروق والفخاخ في اللغتين</caption>
<thead><tr><th scope="col">الموضوع</th><th scope="col">R</th><th scope="col">Python</th></tr></thead>
<tbody>
<tr><th scope="row">ترتيب المجموعات</th><td>أبجدي ما لم تحدد <code dir="ltr">levels</code></td><td>بحسب ترتيب تمرير المجموعات</td></tr>
<tr><th scope="row">مجموعات مرمّزة 1 و2 و3</th><td>تلائم <code dir="ltr">aov()</code> خطًا ما لم تستعمل <code dir="ltr">factor()</code></td><td>لا أثر لذلك: فالمجموعات وسائط منفصلة</td></tr>
<tr><th scope="row">القيم المفقودة</th><td>تحذف <code dir="ltr">aov()</code> الصفوف من دون رسالة</td><td>تعيد <code dir="ltr">f_oneway()</code> القيمة <code dir="ltr">nan</code></td></tr>
<tr><th scope="row">الاختبار الافتراضي</th><td><code dir="ltr">aov()</code>: تباينات متساوية؛ <code dir="ltr">oneway.test()</code>: ويلش</td><td><code dir="ltr">f_oneway()</code>: تباينات متساوية</td></tr>
<tr><th scope="row">أزواج بتباينات غير متساوية</th><td>غير متاحة في <code dir="ltr">TukeyHSD()</code></td><td><code dir="ltr">tukey_hsd(equal_var=False)</code></td></tr>
</tbody>
</table>
</div>
<p>الصف الثاني أغلاها ثمنًا. فمع الرموز 1 و2 و3 للمجموعات notes وquiz وreread تختبر R خطًا مستقيمًا عبر الرموز: <span dir="ltr" style="white-space:nowrap">F = 3.46</span> بدرجة حرية واحدة و<span dir="ltr" style="white-space:nowrap">p = 0.068</span>. انظر إلى درجات الحرية: تحتاج ثلاث مجموعات إلى 2.</p>

<h2 id="practice">اختبر نفسك</h2>
<details class="clab-answer">
  <summary>1. قارن زميل المجموعتين notes وreread باختبار t واحد فوجد <span dir="ltr" style="white-space:nowrap">p = 0.049</span>. وتعطي طريقة توكي 0.117. من المصيب؟</summary>
  <p>الحسابان صحيحان، لكنهما يجيبان عن سؤالين مختلفين. يضبط اختبار t الخطأ في مقارنة واحدة مخطط لها مسبقًا. وهنا ثلاث مقارنات. فإذا كانت المتوسطات كلها متساوية واختُبر كل زوج عند 5% بالتباين المشترك ظهر فرق كاذب واحد على الأقل في نحو 12% من الدراسات.</p>
</details>
<details class="clab-answer">
  <summary>2. هل يجب أن يكون اختبار F دالًا قبل استعمال طريقة توكي؟</summary>
  <p>لا. فطريقة توكي تضبط الخطأ بنفسها. وإذا كان سؤالك عن الأزواج منذ البداية أمكنك الانتقال مباشرة إلى الخطوة 4.</p>
</details>
<details class="clab-answer">
  <summary>3. لا توجد درجة لطالبين. هل يمكن أن يغيّر ذلك الاستنتاج؟</summary>
  <p>ممكن، إذا كان الغياب بسبب الطريقة نفسها، كأن تكون إعادة القراءة مملة فينسحب طالب ضعيف. ومع غياب اثنين من 60 يكون الأثر محدودًا. اذكر العدد في كل مجموعة (واحد في reread وواحد في quiz) والسبب إن عرفته.</p>
</details>

<h2 id="references">المراجع</h2>
<ul>
  <li lang="en" dir="ltr">R documentation: <code dir="ltr">?aov</code>, <code dir="ltr">?oneway.test</code>, <code dir="ltr">?TukeyHSD</code>.</li>
  <li lang="en" dir="ltr">SciPy documentation: <code dir="ltr">scipy.stats.f_oneway</code>, <code dir="ltr">scipy.stats.tukey_hsd</code>.</li>
  <li>الدروس التي يستند إليها هذا الدليل: <a href="/ar/inference/classical-tests/one-way-anova-f-test/">تحليل التباين الأحادي</a>، و<a href="/ar/inference/classical-tests/post-hoc-tests-and-multiple-comparisons-preview/">المقارنات البعدية</a>، و<a href="/ar/inference/interpretation-reporting/multiple-testing-and-false-positives/">الاختبارات المتعددة</a>.</li>
</ul>

  <div class="lesson-nav">
    <a class="btn btn-outline" href="/ar/software/simple-linear-regression/">→ الدليل 4: الانحدار الخطي البسيط</a>
    <a class="btn btn-outline" href="/ar/inference/classical-tests/one-way-anova-f-test/">درس تحليل التباين الأحادي</a>
    <a class="btn" href="/ar/software/multiple-linear-regression/">الدليل 6: الانحدار الخطي المتعدد ←</a>
  </div>
</div>
</section>

<script src="/js/code-lab.js" defer></script>
